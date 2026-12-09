# Lab 12 — LLM Agent Integration (OpenClaw)

How a large language model agent can turn typed requests like "sit" into robot actions, and how to keep that safe.

## Problem

Natural language makes robots easier to command, but an LLM's output is a guess. The robot needs a structure where the model suggests and the controller decides.

## Approach

Following the instructor's direction, I reviewed SunFounder lesson 21, *Using OpenClaw to Control PiDog*:

**Person** (goal in words) → **LLM agent** (selects a tool) → **PiDog control extension** (validates and runs a supported action)

- The controller treats the LLM's choice as a request to validate: supported action names only, limited repetitions, and a manual stop.
- Cloud models (GPT-4o, Gemini, Grok) need network access and a provider key; Ollama runs a local model but needs suitable hardware.
- Because our speaker is faulty, typed requests can still test movement and lights, but spoken conversation cannot be demonstrated.

## Results

This lab is a technical review and test plan. No OpenClaw installation or robot-control test is claimed. Planned tests: compare each request with the observed action, record response delay, try an unsupported request, and verify manual stopping.

## How to run

Prerequisites: PiDog V2 on a Raspberry Pi 4/5 with the official libraries, OpenClaw installed and onboarded.

```bash
bash code/setup_pidog_control.sh
# In the chat interface, try: "sit" or "turn your lights purple"
# Direct command equivalent:
python3 ~/.openclaw/workspace/skills/pidog-control/scripts/pidog_ctl.py action sit
```

Keep API credentials private; never commit them.

## Data

No datasets. Requests are typed by the user.

## What I learned / next steps

- Separating perception, decision and control (Module 12) keeps an LLM from directly driving motors.
- Choosing a model should be based on measured task success and delay, not reputation.
- Next: install, run the safe test, and record the planned measurements.

## Files

- [`code/setup_pidog_control.sh`](code/setup_pidog_control.sh)
- [`docs/Lab12_LLM_Agent_Integration_Esther_Odaibo.pdf`](docs/Lab12_LLM_Agent_Integration_Esther_Odaibo.pdf)

Reference: [SunFounder lesson 21](https://docs.sunfounder.com/projects/pidog/en/latest/openclaw.html)
