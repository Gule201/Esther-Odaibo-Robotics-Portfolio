#!/usr/bin/env python3
"""
Lab 3 - Foundational Motion and Action Control: custom action sequence
Esther Odaibo | ITAI 2374 Robot Operating Systems & Platforms

Modification of SunFounder's basic example 6_do_preset_actions.py:
the push-up count is reduced from 10 to 3 (speed unchanged), and the
actions are combined into a new sequence: half_sit -> 3 push-ups -> sit.
It uses only named presets, so no new joint angles are invented.

Expected behavior: PiDog half-sits, does three push-ups, then sits.

Run on the PiDog:
    sudo python3 custom_sequence.py
"""

from pidog import Pidog

my_dog = Pidog()

try:
    my_dog.do_action("half_sit", speed=60)
    my_dog.wait_all_done()

    # Original example: step_count=10. Modified: step_count=3.
    my_dog.do_action("push_up", step_count=3, speed=60)
    my_dog.wait_all_done()

    my_dog.do_action("sit", speed=60)
    my_dog.wait_all_done()

except KeyboardInterrupt:
    pass
finally:
    # Cleanup runs even after an interruption or an error
    my_dog.close()
