#!/bin/bash
# Lab 1 - PiDog software installation (Raspberry Pi OS 64-bit)
# Esther Odaibo | ITAI 2374
#
# Installs the three SunFounder libraries in the required order:
#   1. Robot HAT (hardware interface)  2. Vilib (camera/vision)  3. PiDog
# Then runs the first demonstration (PiDog wakes up, sits, wags its tail).
#
# Usage on the Raspberry Pi:   bash install.sh
# Calibrate the servos (SunFounder "Calibrating PiDog") before normal movement.

set -e

# Robot HAT
cd ~
git clone -b 2.5.x https://github.com/sunfounder/robot-hat.git --depth 1
cd robot-hat && sudo python3 install.py

# Vilib
cd ~
git clone https://github.com/sunfounder/vilib.git
cd vilib && sudo python3 install.py

# PiDog
cd ~
git clone https://github.com/sunfounder/pidog.git --depth 1
cd pidog && sudo pip3 install . --break

# First demonstration
cd ~/pidog/examples
sudo python3 1_wake_up.py
