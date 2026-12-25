"""Gives every sound effect of one world the same length, tone, room and loudness.

    pip install numpy scipy soundfile
    python sound_finish.py world.json raw_sounds/ finished_sounds/

world.json holds the numbers from part 3 of your Sound Book, for example:
    {"seconds": 1.5, "low_hz": 600, "high_hz": 2500, "room_seconds": 0.1, "room_amount": 0.05}

Reads WAV or FLAC, writes mono WAV. Idea: Josh Rutz (joshrutz.com). Script: Claude. MIT licence.
"""
import json
import pathlib
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, fftconvolve, sosfiltfilt

PEAK, LEAD = 0.7, 0.05  # loudest point of every sound; seconds kept before the sound starts


def loudest(x, size, lead):
    """Where to start cutting so that the kept part holds the most energy."""
    total = np.concatenate([[0], np.cumsum(x ** 2)])
    ends = np.minimum(np.arange(len(x)) + size, len(x))
    held = total[ends] - total[:-1]
    return max(0, int(np.flatnonzero(held >= held.max() * 0.999)[-1]) - lead)


def finish(x, sr, seconds, low_hz, high_hz, room_seconds, room_amount):
    size = int(seconds * sr)
    x = x[loudest(x, size, int(LEAD * sr)):][:size]
    # tone: a gentle filter that starts an octave below the low limit and half as high again above the high one
    x = sosfiltfilt(butter(2, [low_hz / 2, min(high_hz * 1.5, sr * 0.45)], "band", fs=sr, output="sos"), x)
    x = np.pad(x, (0, size - len(x)))
    # room: the same made-up echo for every sound of the world
    t = np.arange(int(room_seconds * sr)) / sr
    room = np.random.default_rng(16).standard_normal(len(t)) * 10 ** (-3 * t / room_seconds)
    x = (1 - room_amount) * x + room_amount * fftconvolve(x, room / np.sqrt((room ** 2).sum()))[:size]
    fade = int(0.02 * sr)
    x[-fade:] *= np.linspace(1, 0, fade)
    return x * PEAK / np.abs(x).max()


def main(world, source, target):
    world, target = json.loads(pathlib.Path(world).read_text()), pathlib.Path(target)
    target.mkdir(parents=True, exist_ok=True)
    for f in sorted(p for p in pathlib.Path(source).iterdir() if p.is_file()):
        if f.suffix.lower() not in (".wav", ".flac"):
            print("skipped, not WAV or FLAC:", f.name)
            continue
        x, sr = sf.read(f, always_2d=True)
        x = x.mean(1)
        if len(x) < sr * 0.05 or np.abs(x).max() < 0.001:
            print("skipped, almost silent (make it again):", f.name)
            continue
        sf.write(target / (f.stem + ".wav"), finish(x, sr, **world), sr)
        print("finished:", f.name)


if __name__ == "__main__":
    main(*sys.argv[1:4]) if len(sys.argv) == 4 else print(__doc__)
