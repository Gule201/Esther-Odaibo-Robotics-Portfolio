#!/bin/bash
# Lab 12 - LLM Agent Integration: OpenClaw control of PiDog
# Esther Odaibo | ITAI 2374
#
# Documented setup from SunFounder lesson 21, "Using OpenClaw to Control PiDog".
# Prerequisites: PiDog V2 on a Raspberry Pi 4/5 with the official libraries,
# and OpenClaw installed and onboarded with a model provider (keep API keys private).

set -e

# Install the PiDog control extension as an OpenClaw skill
mkdir -p ~/.openclaw/workspace/skills/
cp -r ~/pidog/pidog-control ~/.openclaw/workspace/skills/pidog-control/

# Check status and run the safe test BEFORE any movement requests
cd ~/.openclaw/workspace/skills/pidog-control/scripts
python3 pidog_ctl.py status
python3 pidog_ctl.py safe-test

# Open the chat interface (try: "sit", or "turn your lights purple")
openclaw tui
