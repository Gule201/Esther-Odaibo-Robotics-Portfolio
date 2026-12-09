# PiDog Greeter — Final Project

**Group 7:** Esther Odaibo, Yahmeania Powell · ITAI 2374

PiDog decides for itself how to react to people: it greets a person it can see, reacts to a pat on the head, and turns away when someone gets too close.

## Problem

The SunFounder examples each show one sensor or one move on its own, and the keyboard example needs a person to press every key. We wanted a robot that combines several sensors into its own decisions, behaves safely around people, and still gives clear feedback even though our speaker board is faulty.

## Approach

A **state machine** runs a Sense → Plan → Act loop every 0.5 seconds. Three checks run in a fixed priority order; the first one that matches decides the state.

![PiDog Greeter decision order](results/state_machine.png)

| State | Trigger | Action | LED |
| --- | --- | --- | --- |
| TOO_CLOSE | Distance under 20 cm | Turn left and right | Red |
| PATTED | Head touch sensor | Fast head shake | Pink |
| GREET | Under 60 cm **and** a face seen | Slow head shake, once per arrival | Green |
| IDLE | Nothing else matches | Stand and wait | White |

Design decisions:

- **Safety first:** the too-close check runs before everything else, so a pat or a face can never override it.
- **Vision instead of voice:** requiring a face stops PiDog greeting walls and chairs, and replaces speech after the speaker failed.
- **Median filter:** the middle of three ultrasonic readings ignores single bad readings.
- **Greeting cooldown:** PiDog greets a person once when they arrive, not every loop.
- **Timestamped log** of every state change, used as the test record.

## Results

The code is complete and passes a Python syntax check. Hardware testing and the demonstration video are in progress; the test plan below defines what the video must show.

| Test | Expected behaviour |
| --- | --- |
| Person walks up and faces the camera | Slow head shake, green light |
| Chair or wall within 60 cm, no face | Stays idle |
| Person stays in front | Greets once, not repeatedly |
| Pat on the head | Fast head shake, pink light |
| Hand closer than 20 cm | Turns left and right, red light |
| Hand close while patting | Safety response wins |
| Ctrl+C | Stops and shuts down cleanly |

Demonstration video: *link to be added*

## How to run

```bash
# On the PiDog (libraries installed, servos calibrated)
sudo python3 code/pidog_greeter.py
# Optional camera view in a browser: http://<PiDog IP>:9000/mjpg
# Press Ctrl+C to stop
```

Tunable settings (distances, speeds, cooldown) are constants at the top of the file.

## Data

Live sensor and camera input only. The camera counts faces; it does not record, save or identify anyone.

## What I learned / next steps

- Ordering the checks is the design: putting safety first made the behaviour predictable and easy to explain.
- Hardware faults change designs — the broken speaker pushed us toward vision, which made the robot smarter.
- Next: tune distances from test logs, add sound once the Robot HAT audio is repaired, and turn toward the person using the face's position in the image.

## Files

- [`code/pidog_greeter.py`](code/pidog_greeter.py) — the program
- [`results/state_machine.png`](results/state_machine.png) — decision diagram
- [`docs/Final_Project_Summary_Group7.pdf`](docs/Final_Project_Summary_Group7.pdf) — written summary, including seeded examples used and AI-assistance disclosure

Built on SunFounder examples: Face Track, Read Distance, Pat the PiDog's Head, Do Preset Action, RGB Strip.
