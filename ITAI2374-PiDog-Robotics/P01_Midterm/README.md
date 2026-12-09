# Midterm — Assembly and Calibration through Sensor-Driven Behavior and Remote Control

**Group 7:** Esther Odaibo, Yahmeania Powell · ITAI 2374

## Problem

Bring the PiDog from assembly to operation: control it remotely, perform a custom action, and demonstrate a response to a sensor.

## Approach

- **Remote control:** an SSH session from a laptop to the Raspberry Pi to run robot programs.
- **Custom action:** walking backwards.
- **Sensor behaviour:** the dual touch sensor.
- Key idea for Q&A: SSH sends remote instructions, the program selects actions, and the Robot HAT drives the servos.

## Results

Three classroom recordings show the assembled robot standing on its legs, moving them, and changing body orientation and head posture:

| Recording | Length | Shows |
| --- | --- | --- |
| IMG_2484 | 1 min 08 s | Posture and head/body movement |
| IMG_2486 | 9 s | Short demonstration, laptop operator visible |
| IMG_2487 | 2 min 16 s | Longer robot-motion demonstration |

Calibration values and a command-by-command test log were not retained. We found that PiDog produced no audible voice output and suspected the Robot HAT — a fault followed up in [Lab 11](../L11_Voice_Interaction/).

## How to run

```bash
ssh <user>@<PiDog IP address>
cd ~/pidog/examples
sudo python3 <example>.py
```

## Data

None.

## What I learned / next steps

- Keep a dated test log and the original vs modified code, so a demonstration can be documented, not just shown.
- The touch-triggered backward walk became the starting point for the Lab 13 safety layer.

## Files

- [`docs/Midterm_PiDog_Group7.pdf`](docs/Midterm_PiDog_Group7.pdf)
