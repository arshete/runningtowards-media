"""Transforme un carrousel (slide1..5.jpg, format 9:16) en Reel vidéo vertical.

Usage : python3 tools/reel.py posts/AAAA-MM-JJ-<créneau> [musique.wav|.m4a]
Sortie : dossier_du_post/reel.mp4 (1080x1920, 30 i/s, H.264)
Durées : couverture 3 s, faits 5,5 s (le temps de lire), slide finale 3,5 s, fondus de 0,5 s.
Si une musique est donnée, elle est coupée à la durée de la vidéo avec un fondu de sortie.
"""
import json
import os

import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

DUR = [3.0, 5.5, 5.5, 5.5, 3.5]
FADE = 0.5


def main(folder, music=None):
    # Slides refaites pour la vidéo : dans un Reel on ne « glisse » pas, l'accroche de couverture change
    data = json.load(open(os.path.join(folder, "contenu.json"), encoding="utf-8"))
    data["slides"][0]["hook"] = "Reste jusqu'au bout →"
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "contenu.json")
    json.dump(data, open(src, "w", encoding="utf-8"), ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(HERE, "carousel.py"), src, tmp], check=True, stdout=subprocess.DEVNULL)
    slides = [os.path.join(tmp, f"slide{i}.jpg") for i in range(1, 6)]
    for s in slides:
        if not os.path.exists(s):
            sys.exit(f"Slide manquante : {s}")
    total = sum(DUR) - FADE * (len(DUR) - 1)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for s, d in zip(slides, DUR):
        cmd += ["-loop", "1", "-t", f"{d}", "-framerate", "30", "-i", s]
    # Piste audio : la musique fournie, sinon un silence (Instagram ajoute la musique sous licence)
    if music:
        cmd += ["-i", music]
    else:
        cmd += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
    # Enchaînement en fondus
    parts = [f"[{i}:v]scale=1080:1920,setsar=1,format=yuv420p[v{i}]" for i in range(5)]
    last, offset = "v0", 0.0
    for i in range(1, 5):
        offset += DUR[i - 1] - FADE
        out = f"x{i}"
        parts.append(f"[{last}][v{i}]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[{out}]")
        last = out
    if music:
        parts.append(f"[5:a]atrim=0:{total:.2f},afade=t=in:d=0.5,afade=t=out:st={total - 2:.2f}:d=2[a]")
    cmd += ["-filter_complex", ";".join(parts), "-map", f"[{last}]"]
    if music:
        cmd += ["-map", "[a]", "-c:a", "aac", "-b:a", "160k"]
    else:
        cmd += ["-map", "5:a", "-c:a", "aac", "-b:a", "128k"]
    out = os.path.join(folder, "reel.mp4")
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-r", "30", "-t", f"{total:.2f}", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(out, f"{total:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
