# Lab 11 — Voice Interaction and Speech Processing

A structured diagnosis for a robot that should talk but stays silent.

## Problem

Our PiDog produced no audible voice output, and our group suspected the Robot HAT board. Without a speaker, text-to-speech (TTS) can't be heard — but that alone doesn't prove the microphone or speech-to-text (STT) has failed.

## Approach

I wrote a troubleshooting sequence that tests one layer at a time, from safest to most involved:

1. **Inspect safely** — power off before checking the speaker connection and Robot HAT seating.
2. **Enable output and test simple speech** — `robot_hat enable_speaker`, check volume in `alsamixer`, then `espeak "PiDog audio test"`.
3. **Check audio configuration** — run SunFounder's I2S setup script (`sudo bash i2samp.sh`) and restart.
4. **Retest TTS in Python** — `test_tts_espeak.py` isolates the software path from the hardware.

If command-line speech works but Python fails, the problem is the installation. If both stay silent, the fault is in the speaker, amplifier, board or audio routing.

## Results

The fault was identified and documented as a *suspected* board fault, not a confirmed diagnosis. No successful TTS playback, wake word or spoken command is claimed. This limitation shaped later work: the final project uses LED colours instead of speech.

## How to run

```bash
cd ~/pidog/examples
sudo python3 test_tts_espeak.py
```

## Data

None. After audio is restored, microphone input will be tested separately with `arecord -l` and the official Vosk example.

## What I learned / next steps

- Diagnose by isolating layers: hardware, configuration, then software.
- Record what was attempted and what was observed, and don't claim a fix that hasn't been verified.
- Next: test a known-working speaker or board, then a wake phrase and a small command set (sit, stand, wag tail).

## Files

- [`code/test_tts_espeak.py`](code/test_tts_espeak.py)
- [`docs/Lab11_Voice_Interaction_Esther_Odaibo.pdf`](docs/Lab11_Voice_Interaction_Esther_Odaibo.pdf)
