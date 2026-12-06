#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

ENTRY = """LOCKED-3 FORMULA \u2014 same character, sound and look in every scene.
CHARACTER: sheet, pasted every scene: Milo, orange tabby, big green eyes, blue scarf. Ref milo_ref.png. Seed 424242.
TEMPLATE: "[STYLE] [SHEET] \u2014 [ONE ACTION] in [PLACE], camera [SHOT]. Negative: extra limbs, morphing, text."
FLOW: beat sheet \u2192 lock sheet+seed \u2192 approve stills \u2192 animate 5s \u2192 voice+SFX \u2192 music \u2192 grade. Tools: Midjourney \u2192 Pika/Kling \u2192 ElevenLabs \u2192 CapCut.
SOUND: one voice per character \u2014 Milo warm ElevenLabs, stability 0.55, same ID. Rain -18dB. Piano 72 BPM, one track, duck -6dB.
QUALITY: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft light, motion 3/10, 1 camera move max.
SCENES (seed 424242): S1 Milo walks alone in rain, lantern unlit, wide. S2 Lantern glows gold, rain turns to sparkles, close-up. S3 Milo shares light with friends under one umbrella, wide.
CARRY-OVER: last frame = next scene's first frame, same seed/sheet/voice/music. Drift? Regenerate from the approved still, never a drifted frame."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s: %d chars, %d bytes" % (path, len(ENTRY), len(ENTRY.encode("utf-8"))))

if __name__ == "__main__":
    main()
