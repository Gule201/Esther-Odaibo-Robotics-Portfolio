# Lab 1 — Robotics Hardware and Software Introduction

The PiDog's hardware, how it talks to the Raspberry Pi, and how to install its software.

## Problem

Understand how a Python program on a Raspberry Pi becomes physical motion, and set up the software correctly before touching the hardware.

## Approach

- **Hardware:** the Raspberry Pi runs programs; the Robot HAT connects it to 12 metal-gear servos (8 legs, 3 head, 1 tail) and the sensors; the battery must supply stable current because servos draw a lot.
- **I2C** lets the Pi exchange data with several devices over shared clock and data lines. **PWM** sets each servo's angle by varying a signal's timing.
- **Install order matters:** Robot HAT → Vilib → PiDog, then calibrate before normal movement.

## Results

The setup procedure is documented. At the time of this lab I did not yet have hardware access, so the first demonstration was not run; the robot was assembled and operated in later labs.

## How to run

On Raspberry Pi OS 64-bit with internet access:

```bash
bash code/install.sh
```

Expected result: PiDog wakes up, sits and wags its tail.

## Data

None.

## What I learned / next steps

- A robot depends on software and hardware communicating correctly.
- Setup order and servo calibration are safety requirements, not optional steps.

## Files

- [`code/install.sh`](code/install.sh)
- [`docs/Lab01_Hardware_Software_Introduction_Esther_Odaibo.pdf`](docs/Lab01_Hardware_Software_Introduction_Esther_Odaibo.pdf)
