import os

TEXT = """LOCK CHARACTER: change only [brackets]; paste LOCK verbatim.
1 SHEET front/side/back/3-4, neutral/smile/surprise, full-body; best=REF. LoRA if supported, else attach REF.
2 LOCK: [NAME],[age],[face/eyes/nose],[skin],[hair+hex],[mark],[proportions], wearing [outfit+hex],[prop], flat 2D [style].
3 SHOT: LOCK+[action/expression]+[wide/med/close,angle,move]+[place,≤3 props]+[light]. Negative: new face/hair/outfit, age shift, extra fingers, morph, flicker, text.
4 CONTINUITY: same REF/seed/model/aspect/wardrobe/palette/prop-side; end N=start/ref N+1; cut on action, match eyeline.
5 VOICE: one clone [timbre/accent/pitch/pace/catchphrase]; lines ≤12 words; TTS first, mouth to audio, 0.3s pauses; never regen.
6 SOUND: room tone; music −18dB under voice, duck 6dB; SFX only visible steps/hits/doors.
7 FINISH: deflicker, inpaint hands/eyes, upscale 2x, 24fps if smooth; 1080x1920 H.264, −14 LUFS.
FIX drift→REF↑motion↓; outfit→LOCK+hex first; lips→shorter/frontal; flicker→seed/static camera.
"""

def main():
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("cannot write entry.txt")

if __name__ == "__main__":
    main()
