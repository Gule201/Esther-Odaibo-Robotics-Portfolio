# Lab 3 — Foundational Motion and Action Control

PiDog's preset actions, and a custom sequence built by modifying an official example.

## Problem

Before writing behaviours, I needed to understand how PiDog's motion is organised: which servos move together, how named actions work, and how to clean up safely.

## Approach

- PiDog is initialised with `Pidog()`. Servos are grouped: 8 leg, 3 head, 1 tail.
- `do_action()` runs named presets defined in `actions_dictionary.py`; background daemon threads let motion, lights and the IMU run together, and `wait_all_done()` keeps steps in order.
- `close()` goes in a `finally` block so cleanup runs even after an error.
- **Modification** of `basic_examples/6_do_preset_actions.py`: push-ups reduced from 10 to 3 at the same speed, combined into a new sequence: half-sit → 3 push-ups → sit.

## Results

The class session covered assembly steps 17–35. The modification is designed and coded but has not yet been run and recorded on the robot. Expected behaviour: three push-ups instead of ten.

## How to run

```bash
sudo python3 code/custom_sequence.py
```

## Data

None.

## What I learned / next steps

- Servo orientation and port mapping must be right before any code runs.
- Change one thing at a time and record what actually happens.
- Next: run the sequence on the calibrated robot and record the result.

## Files

- [`code/custom_sequence.py`](code/custom_sequence.py)
- [`docs/Lab03_Motion_Action_Control.pdf`](docs/Lab03_Motion_Action_Control.pdf)
