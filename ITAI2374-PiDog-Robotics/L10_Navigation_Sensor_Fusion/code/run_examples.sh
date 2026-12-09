#!/bin/bash
# Lab 10 - Autonomous Navigation and Multi-Sensor Fusion
# Esther Odaibo | ITAI 2374
#
# Runs the three official SunFounder examples one at a time.
# Press Ctrl+C to stop each example; the next one then starts.
# Use a clear, level floor, away from stairs.

cd ~/pidog/examples

echo "1/3 Patrol: ultrasonic obstacle response (stops and barks under 15 cm)"
sudo python3 3_patrol.py

echo "2/3 Response: ultrasonic + dual touch"
sudo python3 4_response.py

echo "3/3 Face Track: sound direction + camera face detection"
sudo python3 7_face_track.py
