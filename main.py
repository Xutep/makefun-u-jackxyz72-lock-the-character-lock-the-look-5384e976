"""Write one reusable AI-video formula that locks a character's look and voice."""

import os

FORMULA = """LOCK THE LOOK: face,voice,finish
1 SHEET: turnaround F/3-4/side/back,6 expr,4 poses,hands/props,grey bg,palette hex. Anchor verbatim EVERY prompt: "[NAME] 9yo,round face,amber eyes,black bob+red clip,teal hoodie,mustard shorts,3.5-head body,thick outline"
2 SHOT: "[anchor]+[action/emotion]+[camera lens/angle/move]+[set/time]+[light]+[style]; NEG: extra fingers,morphing face,outfit/colour swap,text"
3 LOCK: same model+seed; ref image/LoRA/adapter w.7-.9 each shot; last frame N=first N+1; wardrobe/props/bg fixed; 1 var/retry; log seeds
4 VOICE: 1 profile (age/pitch/pace/accent=bright girl,150wpm) or clone,never recast; lines 2.5w/s fit shot; TTS first,viseme lip-sync,hold 6f plosives; ambience always,music -12dB vs speech,SFX on action frame
5 FINISH: 720p>denoise/deflicker>inpaint hands/face>interp 12>24fps>upscale 2x last; H.264 1080p24 CRF16,AAC320k,-14LUFS
FIX drift:ref w up,cut shorter; swap:anchor+NEG; flicker:lock seed,less motion; lip lag:audio +-2f; mush:less upscale+grain
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
