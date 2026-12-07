#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the repeatable animation formula to /output/entry.txt.
Deterministic: no input, no network, no randomness, no time.
"""
import os

FORMULA = """LOCKED ANIMATION FORMULA (rerun daily, same result)
CHAR: sheet=Milo: small orange tabby, big green eyes, blue knitted scarf. Seed=42 fixed. Same ref image every scene. Check face/fur/scarf vs sheet; rebuild drift, never carry it on.
LOOK: 9:16, 720x1280, 24fps, Pixar-style 3D, soft warm light, one style. Master background reused. Still camera; slow motion.
SOUND: one voice per character (Milo: warm meow, same voice). Soft rain + gentle piano. Video silent; VO separate per line, matched to face.
TOOLS: image-gen (ref+seed) > video-gen (9:16 24fps) > TTS VO per line > editor (concat + silence check).
FLOW: sheet > seed > ref > scene prompt > render > check > fix > next scene; carry sheet+seed+ref forward.
TEMPLATE: "[STYLE] [CHAR seed=42] [ACTION] [SETTING] [LIGHT] [MOTION], 9:16 24fps"
S1: Milo walks alone in gentle rain, lantern unlit, cool grey light.
S2: lantern glows warm gold, rain turns to sparkles.
S3: Milo shares light with friends under one big umbrella, warm glow."""

OUT = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
