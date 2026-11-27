#!/usr/bin/env python3
"""Assemble Day 01 1080p Main Video & 9:16 Short with exact scene-by-scene audio-video sync.

Requires `ffmpeg` and `ffprobe` in PATH (and `rsvg-convert` or macOS `qlmanage` for SVG->PNG).
Reads scene voiceovers from `09-Generated-Assets/Day-01/Audio/VO-Scene-XX.wav`,
measures each track's exact duration, builds a duration-matched 1920x1080 visual segment,
mixes ducked BGM, and exports final MP4s to `13-Published-Videos/Day-01/`.
"""

import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS = BASE_DIR / "09-Generated-Assets" / "Day-01"
IMG_DIR = ASSETS / "Images"
DIAG_DIR = ASSETS / "Diagrams"
VID_DIR = ASSETS / "Videos"
AUD_DIR = ASSETS / "Audio"
OUT_DIR = BASE_DIR / "13-Published-Videos" / "Day-01"
WORK_DIR = ASSETS / "_build"


def find_ffmpeg() -> str:
    """Locate ffmpeg executable via PATH or imageio_ffmpeg."""
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return ""


FFMPEG_BIN = find_ffmpeg()


def run(cmd: list[str]) -> str:
    """Run subprocess command and raise clear error if it fails."""
    if cmd and cmd[0] == "ffmpeg" and FFMPEG_BIN:
        cmd = [FFMPEG_BIN, *cmd[1:]]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\n{res.stderr}")
    return res.stdout.strip()


def probe_duration(path: Path) -> float:
    """Return exact media duration in seconds using ffprobe or ffmpeg stderr fallback."""
    if shutil.which("ffprobe"):
        out = run([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "json", str(path),
        ])
        data = json.loads(out)
        return float(data["format"]["duration"])
    res = subprocess.run([FFMPEG_BIN, "-i", str(path)], capture_output=True, text=True)
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", res.stderr)
    if not match:
        raise RuntimeError(f"Could not determine duration for {path}:\n{res.stderr}")
    h, m, s = int(match.group(1)), int(match.group(2)), float(match.group(3))
    return h * 3600 + m * 60 + s


def render_svg_to_png(svg_path: Path, png_path: Path) -> Path:
    """Render SVG diagram to 1920x1080 PNG using rsvg-convert, Swift AppKit, or qlmanage."""
    if shutil.which("rsvg-convert"):
        run(["rsvg-convert", "-w", "1920", "-h", "1080", str(svg_path), "-o", str(png_path)])
        return png_path
    if shutil.which("swift"):
        cache_dir = WORK_DIR / "clang-cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        swift_code = (
            "import AppKit\n"
            f'let url = URL(fileURLWithPath: "{svg_path}")\n'
            'guard let img = NSImage(contentsOf: url) else { exit(1) }\n'
            "let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 1920, pixelsHigh: 1080, "
            "bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, "
            "colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!\n"
            "NSGraphicsContext.saveGraphicsState()\n"
            "NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)\n"
            "img.draw(in: NSRect(x: 0, y: 0, width: 1920, height: 1080))\n"
            "NSGraphicsContext.restoreGraphicsState()\n"
            "let data = rep.representation(using: .png, properties: [:])!\n"
            f'try! data.write(to: URL(fileURLWithPath: "{png_path}"))\n'
        )
        run(["swift", "-module-cache-path", str(cache_dir), "-e", swift_code])
        if png_path.exists():
            return png_path
    if shutil.which("qlmanage"):
        run(["qlmanage", "-t", "-s", "1920", "-o", str(png_path.parent), str(svg_path)])
        generated = png_path.parent / f"{svg_path.name}.png"
        if generated.exists():
            generated.replace(png_path)
            return png_path
    raise RuntimeError(f"Cannot convert SVG {svg_path.name}.")


def make_visual_clip_from_image(img_path: Path, duration: float, out_mp4: Path, zoom: bool = True) -> None:
    """Render a 1920x1080 30fps silent visual clip from a still image or PNG diagram."""
    frames = max(1, int(math.ceil(duration * 30)))
    fade_out_start = max(0.0, duration - 0.35)
    fade_filter = f"fade=t=in:st=0:d=0.35,fade=t=out:st={fade_out_start:.3f}:d=0.35"
    if zoom:
        vf = (
            f"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
            f"zoompan=z='min(zoom+0.00025,1.08)':d={frames}:x='iw/2-(iw/zoom/2)':"
            f"y='ih/2-(ih/zoom/2)':s=1920x1080:fps=30,{fade_filter},format=yuv420p"
        )
    else:
        vf = (
            f"scale=1920:1080:force_original_aspect_ratio=decrease,"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=#050814,{fade_filter},format=yuv420p"
        )

    run([
        "ffmpeg", "-y", "-loop", "1", "-i", str(img_path),
        "-t", f"{duration:.3f}", "-vf", vf,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", "30", "-an",
        str(out_mp4),
    ])


def make_visual_clip_from_video(vid_path: Path, duration: float, out_mp4: Path) -> None:
    """Loop/trim an AI video clip cleanly to exact target duration at 1920x1080 30fps."""
    run([
        "ffmpeg", "-y", "-stream_loop", "-1", "-i", str(vid_path),
        "-t", f"{duration:.3f}",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-an",
        str(out_mp4),
    ])


def build_scene_segment(
    visuals: list[Path],
    audio_wav: Path,
    out_mp4: Path,
    pad_tail: float = 0.65,
) -> float:
    """Match 1 or 2 visuals equally across the exact audio duration + subtle tail pause."""
    aud_dur = probe_duration(audio_wav)
    total_dur = aud_dur + pad_tail
    per_vis = total_dur / len(visuals)

    vis_parts: list[Path] = []
    for idx, vis in enumerate(visuals):
        part_mp4 = WORK_DIR / f"{out_mp4.stem}_v{idx}.mp4"
        if vis.suffix.lower() in {".mp4", ".mov"} and vis.exists():
            make_visual_clip_from_video(vis, per_vis, part_mp4)
        else:
            is_diagram = "DIAG-" in vis.name
            make_visual_clip_from_image(vis, per_vis, part_mp4, zoom=not is_diagram)
        vis_parts.append(part_mp4)

    merged_vis = WORK_DIR / f"{out_mp4.stem}_vis.mp4"
    if len(vis_parts) == 1:
        merged_vis = vis_parts[0]
    else:
        list_txt = WORK_DIR / f"{out_mp4.stem}_concat.txt"
        list_txt.write_text("\n".join(f"file '{p}'" for p in vis_parts), encoding="utf-8")
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_txt), "-c", "copy", str(merged_vis)])

    # Pad audio with silence to match total_dur and mux cleanly
    run([
        "ffmpeg", "-y", "-i", str(merged_vis), "-i", str(audio_wav),
        "-af", f"aresample=48000,apad=pad_dur={pad_tail:.3f}",
        "-t", f"{total_dur:.3f}",
        "-c:v", "copy", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2",
        str(out_mp4),
    ])
    return total_dur


def main() -> None:
    if not FFMPEG_BIN:
        sys.exit("ERROR: `ffmpeg` not found in PATH or imageio_ffmpeg.")

    WORK_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Convert all 4 SVG diagrams to crisp 1080p PNGs
    diag_pngs = {}
    for svg_name in (
        "DIAG-01-60-Day-Roadmap.svg",
        "DIAG-02-Exponential-2N-Graph.svg",
        "DIAG-03-CPU-GPU-QPU-Architecture.svg",
        "DIAG-04-Quantum-AI-Two-Directions.svg",
    ):
        svg_path = DIAG_DIR / svg_name
        png_path = WORK_DIR / svg_name.replace(".svg", ".png")
        diag_pngs[svg_name] = render_svg_to_png(svg_path, png_path)

    def pick(vid_name: str, img_fallback: str) -> Path:
        v = VID_DIR / vid_name
        return v if v.exists() else (IMG_DIR / img_fallback)

    # 2. Scene-by-scene exact audio -> visual mapping
    scenes = [
        ("01", [pick("VID-01-Hook-Server-Molecule.mp4", "IMG-01-Supercomputer-Molecule.jpg")], AUD_DIR / "VO-Scene-01.wav"),
        ("02", [pick("VID-02-Lab-Reveal.mp4", "IMG-02-Quantum-Lab-Fridge.jpg")], AUD_DIR / "VO-Scene-02.wav"),
        ("03", [diag_pngs["DIAG-01-60-Day-Roadmap.svg"]], AUD_DIR / "VO-Scene-03.wav"),
        ("04", [pick("VID-03-Chalkboard-Atmosphere.mp4", "IMG-03-Feynman-Chalkboard.jpg"), diag_pngs["DIAG-02-Exponential-2N-Graph.svg"]], AUD_DIR / "VO-Scene-04.wav"),
        ("05", [pick("VID-04-Transistor-Pulse.mp4", "IMG-04-CPU-Transistor-Macro.jpg"), pick("VID-05-Quantum-Chip-Orbit.mp4", "IMG-05-Superconducting-Chip.jpg")], AUD_DIR / "VO-Scene-05.wav"),
        ("06", [pick("VID-06-Wave-Interference.mp4", "IMG-06-Wave-Interference.jpg")], AUD_DIR / "VO-Scene-06.wav"),
        ("07", [diag_pngs["DIAG-03-CPU-GPU-QPU-Architecture.svg"]], AUD_DIR / "VO-Scene-07.wav"),
        ("08", [pick("VID-07-Cryo-Decoherence.mp4", "IMG-07-Dilution-Refrigerator.jpg")], AUD_DIR / "VO-Scene-08.wav"),
        ("09", [IMG_DIR / "IMG-08-Quantum-AI-Bridge.jpg", diag_pngs["DIAG-04-Quantum-AI-Two-Directions.svg"]], AUD_DIR / "VO-Scene-09.wav"),
        ("10", [pick("VID-08-Ambient-Grid-Loop.mp4", "IMG-02-Quantum-Lab-Fridge.jpg")], AUD_DIR / "VO-Scene-10.wav"),
    ]

    segment_files: list[Path] = []
    timecode = 0.0
    print("=== Building Perfectly Matched Scene Segments ===")
    for sid, visuals, wav in scenes:
        if not wav.exists():
            sys.exit(f"ERROR: Missing voiceover audio {wav}. Run ./scripts/generate_day01_gemini_media.sh first.")
        seg_out = WORK_DIR / f"seg_{sid}.mp4"
        dur = build_scene_segment(visuals, wav, seg_out)
        print(f"  Scene {sid}: {timecode:06.2f}s -> {timecode + dur:06.2f}s ({dur:.2f}s)")
        timecode += dur
        segment_files.append(seg_out)

    # 3. Concatenate all matched segments
    concat_txt = WORK_DIR / "all_scenes.txt"
    concat_txt.write_text("\n".join(f"file '{p}'" for p in segment_files), encoding="utf-8")
    raw_master = WORK_DIR / "Day-01-Raw-Concat.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(raw_master)])

    # Extract clean concatenated VO Master WAV
    vo_master = AUD_DIR / "Day-01-VO-Master.wav"
    run(["ffmpeg", "-y", "-i", str(raw_master), "-vn", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(vo_master)])

    # 4. Mix ducked BGM if present + normalize to -14 LUFS
    final_main = OUT_DIR / "Day-01-What-Is-Quantum-Computing-1080p.mp4"
    bgm_wav = AUD_DIR / "Day-01-BGM-Main.wav"
    if bgm_wav.exists():
        run([
            "ffmpeg", "-y", "-i", str(raw_master), "-stream_loop", "-1", "-i", str(bgm_wav),
            "-filter_complex",
            "[1:a]aresample=48000,volume=0.14[bgm];[0:a][bgm]amix=inputs=2:duration=first:normalize=0:dropout_transition=2,loudnorm=I=-14:TP=-1.0:LRA=11[aout]",
            "-map", "0:v", "-map", "[aout]",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(final_main),
        ])
    else:
        run([
            "ffmpeg", "-y", "-i", str(raw_master),
            "-af", "loudnorm=I=-14:TP=-1.0:LRA=11",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(final_main),
        ])
    print(f"MAIN VIDEO READY: {final_main} ({timecode:.2f}s)")

    # 5. Build 9:16 Companion Short if VO-Short-01.wav exists
    short_wav = AUD_DIR / "VO-Short-01.wav"
    if short_wav.exists():
        short_dur = probe_duration(short_wav) + 0.6
        short_src = pick("VID-06-Wave-Interference.mp4", "IMG-06-Wave-Interference.jpg")
        short_out = OUT_DIR / "Day-01-Short-Quantum-Myth-Buster-9x16.mp4"
        if short_src.suffix.lower() == ".mp4":
            in_args = ["-stream_loop", "-1", "-i", str(short_src)]
        else:
            in_args = ["-loop", "1", "-i", str(short_src)]
        run([
            "ffmpeg", "-y", *in_args, "-i", str(short_wav),
            "-t", f"{short_dur:.3f}",
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p",
            "-af", "aresample=48000,apad=pad_dur=0.6,loudnorm=I=-14:TP=-1.0:LRA=11",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(short_out),
        ])
        print(f"SHORT VIDEO READY: {short_out} ({short_dur:.2f}s)")


if __name__ == "__main__":
    main()
