#!/usr/bin/env python3
"""THE LAST MERIDIAN EP01 offline FFmpeg assembly helper.

Requires ffmpeg and ffprobe on PATH.
Manifest columns: shot_id,duration_sec,image_path,approved
No audio, music or subtitles are synthesized.
"""
import argparse, csv, json, shutil, subprocess, tempfile
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--manifest", required=True)
p.add_argument("--output", required=True)
p.add_argument("--fps", type=int, default=24)
p.add_argument("--width", type=int, default=1920)
p.add_argument("--height", type=int, default=1080)
p.add_argument("--preview-unapproved", action="store_true",
               help="Review-only render; does not grant approval")
a = p.parse_args()

ffmpeg = shutil.which("ffmpeg")
ffprobe = shutil.which("ffprobe")
if not ffmpeg or not ffprobe:
    raise SystemExit("ffmpeg and ffprobe are required")

with open(a.manifest, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
if not rows:
    raise SystemExit("manifest is empty")

for row in rows:
    image = Path(row["image_path"])
    if not image.is_file():
        raise SystemExit(f'missing image for {row["shot_id"]}: {image}')
    if row["approved"].strip().lower() != "yes" and not a.preview_unapproved:
        raise SystemExit(f'{row["shot_id"]} is not approved; review-only override required')
    if float(row["duration_sec"]) <= 0:
        raise SystemExit(f'invalid duration for {row["shot_id"]}')

with tempfile.TemporaryDirectory(prefix="tlm_ep01_") as tmp:
    tmp = Path(tmp)
    parts = []
    for i, row in enumerate(rows):
        image = str(Path(row["image_path"]).resolve())
        duration = float(row["duration_sec"])
        frames = max(1, round(duration * a.fps))
        segment = tmp / f"{i:03d}.mp4"
        vf = (
            f"scale={a.width}:{a.height}:force_original_aspect_ratio=increase,"
            f"crop={a.width}:{a.height},"
            f"zoompan=z='min(zoom+0.00025,1.04)':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s={a.width}x{a.height}:fps={a.fps},"
            "setsar=1,format=yuv420p"
        )
        subprocess.run([
            ffmpeg, "-y", "-loop", "1", "-i", image, "-t", str(duration),
            "-vf", vf, "-an", "-c:v", "libx264", "-preset", "medium",
            "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(a.fps), str(segment)
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        parts.append(segment)

    concat = tmp / "concat.txt"
    concat.write_text("".join(f"file '{part.as_posix()}'\n" for part in parts), encoding="utf-8")
    subprocess.run([
        ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
        "-c", "copy", "-movflags", "+faststart", a.output
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    subprocess.run([ffmpeg, "-v", "error", "-i", a.output, "-f", "null", "-"],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print(json.dumps({
        "output": a.output,
        "shot_count": len(rows),
        "duration_sec": sum(float(row["duration_sec"]) for row in rows),
        "full_decode": "PASS",
        "status": "REVIEW ONLY unless every asset and approval gate is cleared"
    }, ensure_ascii=False))
