# ITAI 2374 — Robot Operating Systems & Platforms (SunFounder PiDog)

Esther Odaibo · Fall 2026

This course took a SunFounder PiDog V2 quadruped from a box of parts to an interactive robot. I assembled and calibrated the hardware, controlled it over SSH, worked with its sensors and camera, and designed behaviours with safety rules. Group work was done with my partner **Yahmeania Powell** (Group 7) and is marked below.

## Hardware and software

- **Robot:** SunFounder PiDog V2 — 12 servos (8 legs, 3 head, 1 tail), camera, ultrasonic sensor, dual touch sensor, 6-DOF IMU, sound direction sensor, RGB light strip
- **Computer:** Raspberry Pi 5 with Robot HAT V5, Raspberry Pi OS 64-bit
- **Libraries:** SunFounder `robot-hat`, `vilib`, `pidog` (see [requirements.txt](requirements.txt))

## Setup

1. Install Raspberry Pi OS 64-bit and enable SSH.
2. Install the libraries with [`L01_Setup/code/install.sh`](L01_Setup/code/install.sh).
3. Calibrate the servos (SunFounder: [Calibrating PiDog](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html)).
4. Copy a project's `code/` file to the PiDog and run it with `sudo python3 <file>.py`. Press Ctrl+C to stop.

## Projects

| Folder | Topic | Code | Status |
| --- | --- | --- | --- |
| [P99_Final_PiDog_Greeter](P99_Final_PiDog_Greeter/) | Final project: sensor + vision state machine (Group 7) | `pidog_greeter.py` | Code complete; hardware testing and video in progress |
| [L13_Behavior_Safety_Layer](L13_Behavior_Safety_Layer/) | Safety layer around a touch-triggered retreat | `safe_retreat.py` | Designed with test plan |
| [L12_LLM_Agent_OpenClaw](L12_LLM_Agent_OpenClaw/) | Natural-language control with an LLM agent | `setup_pidog_control.sh` | Technical review and test plan |
| [L11_Voice_Interaction](L11_Voice_Interaction/) | Speech output and audio fault diagnosis | `test_tts_espeak.py` | Speaker fault found; troubleshooting plan |
| [L10_Navigation_Sensor_Fusion](L10_Navigation_Sensor_Fusion/) | Obstacle, touch and face responses | `run_examples.sh` | Official examples recorded on video |
| [L09_Face_Tracking](L09_Face_Tracking/) | Camera face detection driving head movement | Official example | Recorded on video |
| [P01_Midterm](P01_Midterm/) | Assembly, calibration, SSH control, touch (Group 7) | — | Demonstrated in class |
| [L03_Preset_Actions](L03_Preset_Actions/) | Preset actions and a custom sequence | `custom_sequence.py` | Modification designed; to be run |
| [L02-L08_Assembly_Calibration](L02-L08_Assembly_Calibration/) | Building and calibrating the robot | — | Completed in class |
| [L01_Setup](L01_Setup/) | Software installation and first demo | `install.sh` | Procedure documented |
| [Assignments](Assignments/) | Sensors one-pager, Robot HAT and Raspberry Pi presentations | — | Submitted |

## Data

These projects use live sensor and camera input on the robot; there are no datasets to download. The camera only counts faces — no images are recorded or stored.

## Known limitation

Our PiDog has produced no audible voice output since the midterm; our group suspects the Robot HAT audio. Projects that would use speech use the LED strip or typed input instead. See [Lab 11](L11_Voice_Interaction/).
