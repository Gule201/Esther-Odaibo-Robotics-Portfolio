#!/usr/bin/env python3
"""
Lab 13 - Behavior Design and Safety Layer: touch-triggered safe retreat
Esther Odaibo | ITAI 2374 Robot Operating Systems & Platforms

A touch on the head, or an object closer than 15 cm, requests ONE
controlled backward step. The safety layer limits the step count and
speed, adds a cooldown so commands cannot stack in the servo buffer,
and always shuts the robot down safely on Ctrl+C or an error.

Safety priorities (highest first):
    1. Ctrl+C or program error -> stop, lie down, close PiDog threads
    2. Touch or object < 15 cm -> stop current motion, retreat one step
    3. Retreat completed       -> wait 1 s before accepting another trigger

Limitation: the ultrasonic sensor faces forward and cannot see behind
the robot. Test only on a clear floor with a person ready to press Ctrl+C.

Run on the PiDog:
    cd ~/pidog/examples
    sudo python3 safe_retreat.py
"""

from time import sleep
from pidog import Pidog

TOO_CLOSE = 15          # centimeters
RETREAT_SPEED = 35      # reduced movement speed
COOLDOWN_S = 1.0        # prevents action stacking

dog = Pidog()

try:
    dog.do_action("stand", speed=40)
    dog.wait_all_done()

    while True:
        touch = dog.dual_touch.read()
        distance = dog.ultrasonic.read_distance()

        # Safety layer: either touch or a very close object
        # requests one controlled retreat.
        if touch != "N" or (0 < distance < TOO_CLOSE):
            dog.body_stop()
            dog.do_action("backward", step_count=1, speed=RETREAT_SPEED)
            dog.wait_all_done()
            sleep(COOLDOWN_S)   # cooldown prevents action stacking

        sleep(0.1)

except KeyboardInterrupt:
    pass
finally:
    dog.stop_and_lie()
    dog.close()
