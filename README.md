# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/tryaomembe-source/lock-character-akun2/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/tryaomembe-source/lock-character-akun2/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI-video formula (992 characters) that keeps one original animated
character recognizable in every scene, shot, expression, and pose, with one
consistent voice.

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` (falling back to `./output/entry.txt`
when `/output` is not writable) and prints it with its exact character count.

## Formula summary

1. **Reference sheet** — front/3/4/side/back, full body, neutral + 6 expressions; pick one hero image and never redesign it.
2. **Identity anchors** — face/eyes, hair, outfit, 3-hex palette, proportions, and key prop, pasted verbatim into every prompt; only action/expression vary.
3. **Continuity lock** — fixed seed (+1 per shot, prompt logged), hero reference at weight 0.8 / denoise 0.35 or a LoRA/adapter trained on the sheet; wardrobe, prop, and background frozen; match-cut on pose and light.
4. **Shot template** — `[anchors]+[action]+[camera size/angle/move]+[lighting]+[style]` plus a negative prompt against face/hair/outfit/color changes, extra fingers, morphing, and flicker.
5. **Voice lock** — one TTS/clone profile with fixed pitch/pace/accent and EQ; dialogue timed at ~2.5 words/sec, lip-synced to the final audio, with ambience/music/SFX cued to action.
6. **Finish/QC** — 2x upscale, 24/30fps interpolation, flicker/drift/hand fixes, H.264 1080p export, and a per-shot check of face/hair/outfit/palette/voice; drifted shots are redone.
7. **Troubleshooting** — drift, outfit swaps, lip-sync, and flicker each map to one concrete fix (raise reference weight, repeat anchors, shorten the line, lower CFG).
