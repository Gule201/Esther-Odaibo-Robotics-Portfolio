# Esther Odaibo — Applied AI & Robotics Portfolio

I build robot behaviours that connect sensing, decision making and safe motion. This portfolio collects my work from **ITAI 2374 Robot Operating Systems & Platforms**, where I assembled, calibrated and programmed a SunFounder PiDog quadruped robot on a Raspberry Pi.

My work is documented honestly: each project states what was run on the robot, what was designed or planned, and what is still to be tested.

## Skills and technologies

| Area | What I used |
| --- | --- |
| Programming | Python 3, Bash, Linux terminal, SSH remote control |
| Robotics hardware | Raspberry Pi 5, Robot HAT V5, 12 servos (PWM), I2C, assembly and servo calibration |
| Sensors | Ultrasonic distance, dual touch, 6-DOF IMU, sound direction, camera |
| Perception and AI | Camera face detection (Vilib), text-to-speech, LLM agent control (OpenClaw) |
| Robot software design | State machines, Sense → Plan → Act loops, safety layers and priority rules |
| Documentation | Technical reports, test plans, troubleshooting guides, presentations |

## Featured projects

| Project | What it shows |
| --- | --- |
| [**PiDog Greeter (Final Project)**](ITAI2374-PiDog-Robotics/P99_Final_PiDog_Greeter/) | A four-state machine that combines distance, touch and camera face detection, with a safety rule that always wins |
| [**Behavior Design and Safety Layer (Lab 13)**](ITAI2374-PiDog-Robotics/L13_Behavior_Safety_Layer/) | A touch-triggered retreat bounded by speed limits, a one-step limit, a cooldown and safe shutdown |
| [**Voice Interaction Troubleshooting (Lab 11)**](ITAI2374-PiDog-Robotics/L11_Voice_Interaction/) | A step-by-step diagnosis plan for a silent speaker, separating software from hardware faults |
| [**Midterm: Assembly through Remote Control**](ITAI2374-PiDog-Robotics/P01_Midterm/) | Assembled robot operated over SSH, with a touch-sensor demonstration |

All projects: [ITAI 2374 course folder](ITAI2374-PiDog-Robotics/)

## Repository structure

```
Esther-Odaibo-Robotics-Portfolio/
├── README.md                       # This page
└── ITAI2374-PiDog-Robotics/        # Course folder: overview, requirements, all labs
    ├── P99_Final_PiDog_Greeter/    # Final project (flagship)
    ├── L13_Behavior_Safety_Layer/
    ├── L12_LLM_Agent_OpenClaw/
    ├── L11_Voice_Interaction/
    ├── L10_Navigation_Sensor_Fusion/
    ├── L09_Face_Tracking/
    ├── P01_Midterm/
    ├── L03_Preset_Actions/
    ├── L02-L08_Assembly_Calibration/
    ├── L01_Setup/
    └── Assignments/
```

Each project folder has a `README.md` (problem → approach → results → how to run → what I learned), a `code/` folder where there is code, and a `docs/` folder with the original submitted report.

## Contact

- GitHub: [Gule201](https://github.com/Gule201)
- Email: [gule729@aol.com](mailto:gule729@aol.com)
