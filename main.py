import os

ENTRY = """LOCK LOOK: one original animated character + one voice, each scene/shot.
1 SHEET: front/3/4/side/back, full body, neutral+6 expressions; pick 1 hero, no redesign.
2 ANCHORS (verbatim): face/eyes, hair color+style, outfit, palette hex x3, proportions (5 heads), key prop. Vary action/expression.
3 CONTINUITY: fixed seed+1/shot, log prompt; hero reference weight .8, denoise .35, or LoRA/adapter on sheet; freeze wardrobe/prop/background; match-cut pose+light.
4 TEMPLATE: [anchors]+[action]+[camera size/angle/move]+[lighting]+[style]. Negative: new face, hair/outfit/color change, extra fingers, morph, flicker.
5 VOICE: one TTS/clone (pitch/pace/accent fixed), same EQ; dialogue ~2.5 words/sec; lip-sync to final audio; cue ambience/music/SFX to action.
6 FINISH/QC: upscale 2x, interpolate 24/30fps, fix flicker/drift/hands, H.264 1080p. Check face/hair/outfit/palette/voice/shot; redo drift.
FIX: drift>raise ref/less motion; swap>repeat anchors; lip-sync>shorten line; flicker>lower CFG."""


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(len(ENTRY))
    print(ENTRY)


if __name__ == "__main__":
    main()
