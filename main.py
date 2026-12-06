"""Best AI Video Formula for Animation.

Writes the LOCKED-3 formula entry to entry.txt.
"""

import os

LINE_TITLE = "LOCKED-3 FORMULA — same character, sound and look in every scene."
LINE_CHARACTER = "CHARACTER: sheet, pasted every scene: Milo, orange tabby, big green eyes, blue scarf. Ref milo_ref.png. Seed 424242."
LINE_TEMPLATE = 'TEMPLATE: "[STYLE] [SHEET] — [ONE ACTION] in [PLACE], camera [SHOT]. Negative: extra limbs, morphing, text."'
LINE_FLOW = "FLOW: beat sheet → lock sheet+seed → approve stills → animate 5s → voice+SFX → music → grade. Tools: Midjourney → Pika/Kling → ElevenLabs → CapCut."
LINE_SOUND = "SOUND: one voice per character — Milo warm ElevenLabs, stability 0.55, same ID. Rain -18dB. Piano 72 BPM, one track, duck -6dB."
LINE_QUALITY = "QUALITY: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft light, motion 3/10, 1 camera move max."
LINE_SCENES = "SCENES (seed 424242): S1 Milo walks alone in rain, lantern unlit, wide. S2 Lantern glows gold, rain turns to sparkles, close-up. S3 Milo shares light with friends under one umbrella, wide."
LINE_CARRY = "CARRY-OVER: last frame = next scene's first frame, same seed/sheet/voice/music. Drift? Regenerate from the approved still, never a drifted frame."

ENTRY = "\n".join([
    LINE_TITLE,
    LINE_CHARACTER,
    LINE_TEMPLATE,
    LINE_FLOW,
    LINE_SOUND,
    LINE_QUALITY,
    LINE_SCENES,
    LINE_CARRY,
])

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
