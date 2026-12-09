#!/usr/bin/env python3
"""
PiDog Greeter - Final Project
Group 7: Esther Odaibo, Yahmeania Powell

What it does
------------
PiDog stands and waits. When a person comes within 60 cm AND the camera
sees a face, it greets them with a head shake. A pat on the head makes it
shake its head. If anyone gets closer than 20 cm, it turns left and right
(safety rule). The LED strip shows which state it is in, because our
speaker board is faulty and PiDog cannot talk.

Design: a state machine with four states, checked in priority order:
    1. TOO_CLOSE  (distance < 20 cm)              -> turn left and right
    2. PATTED     (head touch sensor touched)     -> head shake
    3. GREET      (distance < 60 cm and a face)   -> greeting head shake
    4. IDLE       (nothing happening)             -> stand and wait

Safety is checked first so it always wins. Ctrl+C is the manual override:
it stops the loop and the robot shuts down cleanly.

Built on SunFounder PiDog examples:
    - Easy Coding: Read Distance, Pat the PiDog's Head, Do Preset Action,
      PiDog RGB Strip
    - Fun Project 7: Face Track (camera + Vilib face detection)

Run on the PiDog with:   sudo python3 pidog_greeter.py
Camera view (optional):  http://<PiDog IP>:9000/mjpg
"""

from pidog import Pidog
from vilib import Vilib
import time

# ---------------- Settings (tune these in the lab) ----------------
GREET_DISTANCE_CM = 60     # greet people closer than this
TOO_CLOSE_CM = 20          # safety distance: closer than this = turn away
LOOP_DELAY_S = 0.5         # how often PiDog checks its sensors
GREET_COOLDOWN_S = 5       # wait this long before greeting again

# The four states of our state machine
IDLE = "IDLE"
GREET = "GREET"
PATTED = "PATTED"
TOO_CLOSE = "TOO_CLOSE"


# ---------------- SENSE: read the sensors ----------------

def read_distance(dog):
    """Take three ultrasonic readings and return the middle one (in cm).

    The ultrasonic sensor sometimes gives a bad reading, so using the
    middle (median) value of three filters out a single wrong value.
    Returns None if no reading was valid.
    """
    readings = []
    for _ in range(3):
        d = dog.ultrasonic.read_distance()
        if d is not None and d > 0:       # ignore error values
            readings.append(d)
        time.sleep(0.01)
    if not readings:
        return None
    readings.sort()
    return readings[len(readings) // 2]


def count_faces():
    """Return how many faces the camera currently sees."""
    return Vilib.detect_obj_parameter.get('human_n', 0)


# ---------------- PLAN: decide which state we are in ----------------

def choose_state(distance, touch, faces):
    """Decide the next state from the sensor readings.

    The order of the checks is the priority: safety first, then a pat,
    then a greeting. If nothing applies, PiDog is idle.
    """
    if distance is not None and distance < TOO_CLOSE_CM:
        return TOO_CLOSE
    if touch != "N":                      # "N" means not touched
        return PATTED
    if distance is not None and distance < GREET_DISTANCE_CM and faces > 0:
        return GREET
    return IDLE


# ---------------- ACT: what PiDog does in each state ----------------

def set_lights(dog, style, color, bps=1):
    """Change the LED strip. Used instead of speech (speaker is faulty)."""
    try:
        dog.rgb_strip.set_mode(style, color, bps=bps)
    except Exception as e:
        print(f"(lights not available: {e})")


def go_idle(dog):
    """Stand still and wait. Soft white breathing light."""
    set_lights(dog, "breath", "white", bps=0.5)
    dog.do_action("stand", speed=60)
    dog.wait_all_done()


def greet(dog):
    """Greeting: a slow, friendly head shake with a green light."""
    set_lights(dog, "breath", "green", bps=1)
    dog.do_action("shake_head", step_count=2, speed=60)
    dog.wait_all_done()


def react_to_pat(dog):
    """Reaction to a head pat: a fast head shake with a pink light.

    It is faster than the greeting so the two look different on video.
    """
    set_lights(dog, "boom", "pink", bps=3)
    dog.do_action("shake_head", step_count=3, speed=90)
    dog.wait_all_done()


def too_close(dog):
    """Safety reaction: turn left and right with a red light."""
    set_lights(dog, "boom", "red", bps=3)
    dog.do_action("turn_left", step_count=1, speed=80)
    dog.wait_all_done()
    dog.do_action("turn_right", step_count=1, speed=80)
    dog.wait_all_done()


def log(state, distance, touch, faces):
    """Print each state change with the sensor values (our test log)."""
    d = "none" if distance is None else f"{distance:.1f} cm"
    print(f"[{time.strftime('%H:%M:%S')}] {state:<9}  "
          f"distance={d}  touch={touch}  faces={faces}")


# ---------------- Main loop: Sense -> Plan -> Act ----------------

def main():
    dog = Pidog()
    state = None
    last_greet_time = 0

    try:
        # Start the camera and turn on face detection
        Vilib.camera_start(vflip=False, hflip=False)
        Vilib.display(local=False, web=True)
        Vilib.human_detect_switch(True)
        time.sleep(1)                     # give the camera time to start

        go_idle(dog)
        state = IDLE
        print("PiDog Greeter running. Press Ctrl+C to stop.")

        while True:
            # SENSE
            distance = read_distance(dog)
            touch = dog.dual_touch.read()
            faces = count_faces()

            # PLAN
            new_state = choose_state(distance, touch, faces)
            if new_state != state:
                log(new_state, distance, touch, faces)

            # ACT
            if new_state == TOO_CLOSE:
                too_close(dog)            # repeats while someone is too close
            elif new_state == PATTED:
                react_to_pat(dog)         # every pat gets a reaction
            elif new_state == GREET:
                # Greet once when a person arrives, not on every loop
                now = time.time()
                if state != GREET and now - last_greet_time > GREET_COOLDOWN_S:
                    greet(dog)
                    last_greet_time = now
            else:
                if state != IDLE:         # only stand up again on a change
                    go_idle(dog)

            state = new_state
            time.sleep(LOOP_DELAY_S)

    except KeyboardInterrupt:
        print("\nManual stop (Ctrl+C).")
    finally:
        # Always shut down cleanly, even after an error
        print("Closing ...")
        try:
            Vilib.camera_close()
        except Exception:
            pass
        dog.close()


if __name__ == "__main__":
    main()
