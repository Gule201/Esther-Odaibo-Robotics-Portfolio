# Lab 10 — Autonomous Navigation and Multi-Sensor Fusion

How PiDog's sensors turn into physical behaviour: obstacles, touch, sound and faces.

## Problem

A robot needs several kinds of sensing to act safely around people and objects. This lab examines how each sensor drives a behaviour, and what it would take to combine them.

## Approach

I ran and analysed three official SunFounder examples:

| Example | Sensors | Behaviour |
| --- | --- | --- |
| `3_patrol.py` | Ultrasonic | Compares distance with a 15 cm threshold; stops and barks when too close, waits for clearance |
| `4_response.py` | Ultrasonic + dual touch | A close object triggers backing away; a touch or stroke triggers head movement and tail wagging |
| `7_face_track.py` | Sound direction + camera | Turns its head toward a sound, then follows a detected face |

## Results

The behaviours were recorded on video and submitted with the lab. No accuracy measurements are claimed. Running the examples separately does not make one integrated navigation system: a combined controller would need to coordinate inputs and **put safe stopping ahead of greeting or tracking** — the idea I later built into the final project.

## How to run

```bash
bash code/run_examples.sh     # runs each example; Ctrl+C moves to the next
```

Use a clear, level floor and a solid obstacle, away from stairs.

## Data

Live sensor input only.

## What I learned / next steps

- Patrol is obstacle detection and stopping, not route planning.
- If behaviour is inconsistent, check lighting, camera view, sensor connections, battery charge and distance readings.
- Next: one controller that fuses all sensors with safety as the top priority (done in the final project).

## Files

- [`code/run_examples.sh`](code/run_examples.sh)
- [`docs/Lab10_Autonomous_Navigation_Esther_Odaibo.pdf`](docs/Lab10_Autonomous_Navigation_Esther_Odaibo.pdf)
