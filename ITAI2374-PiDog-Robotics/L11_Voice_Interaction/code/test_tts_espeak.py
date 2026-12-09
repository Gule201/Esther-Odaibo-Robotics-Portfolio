#!/usr/bin/env python3
"""
Lab 11 - Voice Interaction: text-to-speech output test
Esther Odaibo | ITAI 2374 Robot Operating Systems & Platforms

Adapted from SunFounder's "TTS with Espeak and Pico2Wave" lesson.
This isolates the software speech path so a silent speaker can be
diagnosed: if this runs without errors but nothing is heard, the fault
is in the audio hardware or routing, not the Python code.

Run on the PiDog:
    cd ~/pidog/examples
    sudo python3 test_tts_espeak.py
"""

from pidog.tts import Espeak

tts = Espeak()
tts.say("Hello. This is the PiDog voice test.")
