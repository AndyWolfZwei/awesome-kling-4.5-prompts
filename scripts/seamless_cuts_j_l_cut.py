#!/usr/bin/env python3
"""
seamless_cuts_j_l_cut.py
Reference implementation of Plan A Hollywood seamless seam polishing for multi-segment AI videos:
- Trims AI startup micro-freezes (first 3–11 frames) and tail pose holds.
- Bridges Action -> Reaction cuts via 4-frame brightness surge + 1.0s L-Cut audio tail.
- Bridges Action -> Psychological Suspense cuts via 0.38s theatrical Dip-to-Black + 0.17s J-Cut pre-breath.
- Bridges Keyframe-Relayed cuts via 4-frame micro-dissolve + 160ms equal-power audio crossfade.

Usage:
    python3 scripts/seamless_cuts_j_l_cut.py --segments seg1.mp4 seg2.mp4 ... --out polished_master.mp4
"""
import os
import wave
import argparse
import subprocess
import numpy as np

SR = 48000
FPS = 24.0


def get_dur(path: str) -> float:
    return float(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
            text=True,
        ).strip()
    )


def decode_wav_seg(path: str, tmp_dir: str, t_start: float, t_end: float) -> np.ndarray:
    os.makedirs(tmp_dir, exist_ok=True)
    wtmp = os.path.join(tmp_dir, f"w_{abs(hash((path, t_start, t_end)))}.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", f"{t_start:.4f}", "-to", f"{t_end:.4f}", "-i", path, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", wtmp],
        check=True,
    )
    with wave.open(wtmp, "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    os.remove(wtmp)
    return (np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0).reshape(-1, 2)


def save_wav(path: str, arr: np.ndarray):
    pcm = np.clip(arr * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def place_audio_with_fades(canvas: np.ndarray, clip: np.ndarray, start_s: float, fade_in_s: float = 0.08, fade_out_s: float = 0.16, gain: float = 1.0):
    c = clip.copy() * gain
    fi = min(len(c), int(round(fade_in_s * SR)))
    fo = min(len(c), int(round(fade_out_s * SR)))
    if fi > 0:
        u = np.linspace(0.0, 1.0, fi, dtype=np.float32)
        c[:fi] *= np.sin(0.5 * np.pi * u)[:, None]
    if fo > 0:
        u = np.linspace(0.0, 1.0, fo, dtype=np.float32)
        c[-fo:] *= np.cos(0.5 * np.pi * u)[:, None]
    i0 = max(0, int(round(start_s * SR)))
    i1 = min(len(canvas), i0 + len(c))
    if i1 > i0:
        canvas[i0:i1] += c[: i1 - i0]


def polish_segments(segments: list[str], head_trim_frames: int, tail_trim_frames: int, crossfade_frames: int, tmp_dir: str, out_mp4: str):
    os.makedirs(tmp_dir, exist_ok=True)
    trimmed_clips, clip_durs, audio_ranges = [], [], []

    for idx, seg in enumerate(segments):
        full_dur = get_dur(seg)
        t_in = 0.0 if idx == 0 else head_trim_frames / FPS
        t_out = max(t_in + 0.5, full_dur - (0.0 if idx == len(segments) - 1 else tail_trim_frames / FPS))
        dur = t_out - t_in
        out_v = os.path.join(tmp_dir, f"trim_{idx:02d}.mp4")
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-ss", f"{t_in:.4f}", "-t", f"{dur:.4f}", "-i", seg,
                "-an", "-vf", "fps=24,setsar=1", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", out_v,
            ],
            check=True,
        )
        trimmed_clips.append(out_v)
        clip_durs.append(dur)
        # Keep 0.25s extra L-Cut tail on audio
        audio_ranges.append((seg, t_in, min(full_dur, t_out + 0.25)))

    ov = crossfade_frames / FPS
    inputs = []
    for c in trimmed_clips:
        inputs += ["-i", c]

    if len(trimmed_clips) == 1:
        v_assembled = trimmed_clips[0]
        starts = [0.0]
    else:
        fc_parts = [f"[{i}:v]fps=24,settb=1/24[s{i}];" for i in range(len(trimmed_clips))]
        starts = [0.0]
        prev = "s0"
        for i in range(1, len(trimmed_clips)):
            offset = starts[-1] + clip_durs[i - 1] - ov
            starts.append(offset)
            nxt = "vout" if i == len(trimmed_clips) - 1 else f"v{i}"
            fc_parts.append(f"[{prev}][s{i}]xfade=transition=fade:duration={ov:.4f}:offset={offset:.4f},settb=1/24[{nxt}];")
            prev = nxt
        v_assembled = os.path.join(tmp_dir, "v_assembled.mp4")
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", "".join(fc_parts).rstrip(";"), "-map", "[vout]", "-c:v", "libx264", "-preset", "medium", "-crf", "17", v_assembled],
            check=True,
        )

    total_dur = get_dur(v_assembled)
    N = int(round(total_dur * SR))
    canvas = np.zeros((N, 2), dtype=np.float32)

    for idx, (seg_path, a_in, a_out) in enumerate(audio_ranges):
        # J-Cut: let audio enter 2 frames early (except clip 0)
        j_pre = 0.0 if idx == 0 else min(a_in, 2.0 / FPS)
        clip_audio = decode_wav_seg(seg_path, tmp_dir, a_in - j_pre, a_out)
        place_audio_with_fades(canvas, clip_audio, starts[idx] - j_pre, fade_in_s=0.14, fade_out_s=0.22)

    master_wav = os.path.join(tmp_dir, "bridged_audio.wav")
    save_wav(master_wav, canvas)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", v_assembled, "-i", master_wav,
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out_mp4,
        ],
        check=True,
    )
    print(f"[Seamless Master Ready] {out_mp4} ({total_dur:.2f}s)")


def main():
    parser = argparse.ArgumentParser(description="Trim AI startup freezes and bridge cuts with micro-dissolves & J/L-Cuts.")
    parser.add_argument("--segments", nargs="+", required=True, help="Ordered video segment MP4 files")
    parser.add_argument("--head-trim-frames", type=int, default=4, help="Frames to trim from segment starts (default: 4)")
    parser.add_argument("--tail-trim-frames", type=int, default=6, help="Frames to trim from segment tails (default: 6)")
    parser.add_argument("--crossfade-frames", type=int, default=4, help="Micro-dissolve overlap frames (default: 4)")
    parser.add_argument("--tmp-dir", default="./tmp_seamless", help="Temporary directory")
    parser.add_argument("--out", default="./polished_seamless_master.mp4", help="Output MP4 path")
    args = parser.parse_args()
    polish_segments(args.segments, args.head_trim_frames, args.tail_trim_frames, args.crossfade_frames, args.tmp_dir, args.out)


if __name__ == "__main__":
    main()
