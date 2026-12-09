# Lab 13 — Behavior Design and Safety Layer

A touch-triggered retreat wrapped in a safety layer, so sensor input never directly commands unlimited motion.

## Problem

In our midterm, a touch triggered a backward walk. On its own that is risky: repeated touches can stack commands in the servo buffer, and the ultrasonic sensor faces forward, so PiDog cannot see what is behind it while backing up.

## Approach

Sensor input passes through a safety layer before any behaviour runs:

**Sensor input** (touch, ultrasonic, Ctrl+C) → **Safety layer** (validate, limit) → **Behavior** (one-step retreat, cooldown) → **Actuation** (leg servos)

| Priority | Condition | Safety response |
| --- | --- | --- |
| 1 | Ctrl+C or program error | Stop all actions, lie down, close PiDog threads |
| 2 | Invalid reading or repeated trigger | Ignore and stay stopped |
| 3 | Touch, or object closer than 15 cm | Stop current motion, retreat exactly one step at speed 35 |
| 4 | Retreat completed | Wait 1 second before accepting another trigger |

The forward-only sensor is treated as a stated limitation: testing requires a clear floor, a human spotter, low speed and the one-step limit.

## Results

The design and code are complete, with acceptance criteria defined. Hardware test results have not yet been recorded.

| Test | Pass criterion |
| --- | --- |
| Normal idle | No uncommanded leg motion for 10 seconds |
| Touch input | Exactly one controlled retreat |
| Object under 15 cm | Stops current behaviour before retreating |
| Repeated touch | At least 1 second between retreats |
| Ctrl+C or exception | No servo motion remains after shutdown |

## How to run

```bash
cd ~/pidog/examples
sudo python3 safe_retreat.py
```

Test on the floor with the area behind PiDog cleared and a person ready to press Ctrl+C.

## Data

Live touch and ultrasonic readings only.

## What I learned / next steps

- A safety layer turns a simple reaction into a bounded, interruptible behaviour by limiting speed, step count and command rate.
- Being explicit about a sensor's blind spot is part of safe design, not a weakness to hide.
- This priority approach became the backbone of the final project's state machine.
- Next: run the acceptance tests and record results.

## Files

- [`code/safe_retreat.py`](code/safe_retreat.py)
- [`docs/Lab13_Behavior_Design_Safety_Layer_Esther_Odaibo.pdf`](docs/Lab13_Behavior_Design_Safety_Layer_Esther_Odaibo.pdf)
