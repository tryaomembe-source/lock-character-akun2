import os

ENTRY = """1 SHEET: original [NAME] front/3-4/profile/full-body,6 expressions,mouths,outfit/prop closeups;lock 1 hero ref,never redesign.
2 ANCHORS verbatim:[proportions,silhouette,face,eyes/brows/nose,hair+HEX,skin HEX,outfit+HEX,prop];vary only [ACTION][EXPRESSION].
3 SHOT:'[ANCHORS] [ACTION] [CAMERA] [BG] [LIGHT] [STYLE],same char/outfit'+char-ID/ref wt.8,fixed seed,LoRA/adapter. Neg:new face/hair/outfit/colors,extra limbs/fingers,morph,text.
4 CONTINUITY:same seed/ref/wardrobe/prop;img2video from prev last frame,match eyeline/direction;4-6s shots,cut on action.
5 SOUND:1 voice-ID/clone,lock pitch/tempo/accent;TTS/record [DIALOGUE] first(<=12 words/shot),trim silence,lip-sync phonemes,check closeups;ambience -24dB,music -18dB ducked,SFX on action.
6 QC/FINISH:check each shot vs sheet(face/hair/HEX/outfit/prop/voice),reject drift;deflicker,upscale 2x,interpolate 24/30fps,1080p H.264,-14 LUFS.
FIX:drift=raise ref wt,lower motion/denoise,shorten/regen;lips=shorten+resync;flicker=lower motion."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
