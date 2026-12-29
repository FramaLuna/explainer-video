"""Narrate every sentence with Piper while loading the model once.

Usage: python3 piper_batch.py model.onnx jobs.jsonl
Needs Python 3 with the piper-tts package.
"""
import json
import sys
import wave

from piper import PiperVoice

voice = PiperVoice.load(sys.argv[1])
with open(sys.argv[2], encoding="utf-8") as jobs:
    for line in jobs:
        job = json.loads(line)
        with wave.open(job["output"], "wb") as wav:
            voice.synthesize_wav(job["text"], wav)
