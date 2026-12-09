# Labs 2–8 — Assembling and Calibrating the PiDog

Building the robot by hand, from the electronics stack to the sensor-equipped head.

## Problem

Reliable robot behaviour starts with hardware: a servo that isn't centred, or a cable plugged in backwards, breaks the motion no matter how good the code is.

## Approach

Over Labs 2–8 I assembled the SunFounder PiDog V2 following the official assembly diagram:

| Lab | Hardware work |
| --- | --- |
| 2 | Sound direction sensor, Raspberry Pi and Robot HAT stack, battery; servo zeroing (P11 + ZERO button); start of the legs (steps 1–17) |
| 4 | Powered the leg servos and set them to neutral positions (servo zeroing) |
| 5 | RGB board, 6-DOF IMU, lower support plate, acrylic stand, head servo arm |
| 6 | Front assembly, IMU wiring, support stand, head servo zeroed on P5 |
| 7 | Head and neck assembly: servo mounting, spring vs metal washers, copper standoffs |
| 8 | Head servos and brackets, ultrasonic sensor and touch switch mounted and wired |

(Lab 3's assembly work, steps 17–35, is with [L03_Preset_Actions](../L03_Preset_Actions/).)

## Results

The robot was fully assembled and later stood, moved and responded to touch in the midterm demonstration. Class videos were submitted with Labs 2–4.

## How to run

No code. Calibrate the servos before running any program: [SunFounder calibration guide](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html).

## Data

None.

## What I learned / next steps

- Zero each servo before attaching its arm; a wrong starting angle can make a joint bind or strain a motor.
- Match screw sizes and connector direction carefully, and keep cables clear of moving joints.
- The acrylic stand protects the robot while servos are configured.
- Intelligent behaviour depends on accurate assembly and reliable connections as much as on code.

## Files

`docs/` — Lab 2, 4, 5, 6, 7 and 8 reports (PDF)
