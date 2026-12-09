# Lab 9 — Vision-Guided Behavior: Face Tracking

Connecting camera face detection to head-servo movement and a greeting.

## Problem

How does a robot turn what it sees into motion? Face tracking is the clearest example: the face's position in the image must become head angles.

## Approach

I studied SunFounder's `7_face_track.py` and explained how it works:

```python
Vilib.camera_start(vflip=False, hflip=False)
Vilib.display(local=True, web=True)
Vilib.human_detect_switch(True)

ex = Vilib.detect_obj_parameter['human_x'] - 320   # horizontal error from centre
ey = Vilib.detect_obj_parameter['human_y'] - 240   # vertical error from centre
people = Vilib.detect_obj_parameter['human_n']     # number of faces

my_dog.head_move([[yaw, 0, pitch]], pitch_comp=-40, immediately=True, speed=100)
```

*(Excerpts from the official example, not a standalone program.)*

- The face-position **error** adjusts yaw and pitch; small dead zones reduce jitter.
- On first detection PiDog barks and wags; a **flag** prevents repeated greetings.
- Sound direction helps it turn toward a person first.

## Results

The behaviour was recorded on video and submitted with the lab. No accuracy or frame-rate figures are claimed. This is head tracking and greeting, not following a person or recognising who they are.

## How to run

```bash
cd ~/pidog/examples
sudo python3 7_face_track.py
# Camera view: http://<PiDog IP>:9000/mjpg
```

## Data

Live camera input only.

## What I learned / next steps

- Detection quality depends on lighting, facing the camera and background clutter.
- Change one setting at a time when tuning, and stop other camera programs before retesting.
- The face-count and greeting-flag ideas carried into the final project's GREET state.

## Files

- [`docs/Lab09_Face_Tracking_Esther_Odaibo.pdf`](docs/Lab09_Face_Tracking_Esther_Odaibo.pdf)

Reference: [SunFounder Face Track](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_7_face_track.html)
