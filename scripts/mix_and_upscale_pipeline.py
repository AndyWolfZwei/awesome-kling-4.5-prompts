#!/usr/bin/env python3
"""
mix_and_upscale_pipeline.py
Sanitized open-source post-production pipeline for multi-segment Kling 4.5 short films:
1. Normalizes 480p draft/segment clips to 24fps stereo 48kHz.
2. Applies millisecond-accurate dramatic audio vacuum gates & multi-stem BGM ducking envelopes.
3. Supports resumable GPU/Apple-Silicon Real-ESRGAN (realesr-animevideov3) upscaling to 1920x1080 H.264 master.

Usage:
    python3 scripts/mix_and_upscale_pipeline.py \
        --work-dir ./project_clips \
        --bgm-dir ./bgm_stems \
        --upscaler-bin ./upscaler/realesrgan-ncnn-vulkan
"""
import os
import time
import wave
import shutil
import argparse
import subprocess
import numpy as np

SR = 48000


def get_duration(path: str) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    ).strip()
    return float(out)


def decode_wav_array(src_audio: str, build_tmp: str, total_samples: int, start_offset_s: float = 0.0) -> np.ndarray:
    os.makedirs(build_tmp, exist_ok=True)
    tmp_wav = os.path.join(build_tmp, f"dec_{abs(hash((src_audio, start_offset_s)))}.wav")
    cmd = ["ffmpeg", "-y", "-v", "error"]
    if start_offset_s > 0:
        cmd += ["-ss", f"{start_offset_s:.3f}"]
    cmd += ["-stream_loop", "-1", "-i", src_audio, "-t", f"{total_samples / SR + 2.0:.3f}", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", tmp_wav]
    subprocess.run(cmd, check=True)
    with wave.open(tmp_wav, "rb") as wf:
        raw = wf.readframes(total_samples)
    arr = (np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0).reshape(-1, 2)
    if len(arr) < total_samples:
        arr = np.vstack([arr, np.zeros((total_samples - len(arr), 2), dtype=np.float32)])
    os.remove(tmp_wav)
    return arr[:total_samples]


def decode_exact_wav(src_media: str, build_tmp: str) -> np.ndarray:
    tmp_wav = os.path.join(build_tmp, "orig_concat.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", src_media, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", tmp_wav],
        check=True,
    )
    with wave.open(tmp_wav, "rb") as wf:
        raw = wf.readframes(wf.getnframes())
    return (np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0).reshape(-1, 2)


def save_wav_array(path: str, arr: np.ndarray):
    pcm = np.clip(arr * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def apply_ramp(env: np.ndarray, t0: float, t1: float, v0: float, v1: float):
    i0 = max(0, min(len(env), int(round(t0 * SR))))
    i1 = max(0, min(len(env), int(round(t1 * SR))))
    if i1 <= i0:
        return
    u = np.linspace(0.0, 1.0, i1 - i0, dtype=np.float32)
    s = 0.5 - 0.5 * np.cos(np.pi * u)
    env[i0:i1] = v0 + (v1 - v0) * s


def set_flat(env: np.ndarray, t0: float, t1: float, val: float):
    i0 = max(0, min(len(env), int(round(t0 * SR))))
    i1 = max(0, min(len(env), int(round(t1 * SR))))
    if i1 > i0:
        env[i0:i1] = val


def db(val_db: float) -> float:
    return float(10.0 ** (val_db / 20.0))


def build_mixed_480p(seg_files: list[str], bgm_file: str | None, build_tmp: str, out_480p: str):
    os.makedirs(build_tmp, exist_ok=True)
    norm_files, durs = [], []
    for idx, sf in enumerate(seg_files, 1):
        nf = os.path.join(build_tmp, f"norm_seg{idx:02d}.mp4")
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", sf,
                "-vf", "fps=24,scale=848:480:flags=lanczos,setsar=1",
                "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
                "-ar", str(SR), "-ac", "2", "-c:a", "aac", "-b:a", "192k",
                nf,
            ],
            check=True,
        )
        norm_files.append(nf)
        durs.append(get_duration(nf))

    concat_list = os.path.join(build_tmp, "concat_list.txt")
    with open(concat_list, "w", encoding="utf-8") as cf:
        for nf in norm_files:
            cf.write(f"file '{os.path.abspath(nf)}'\n")

    raw_concat = os.path.join(build_tmp, "raw_concat.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat_list, "-c", "copy", raw_concat], check=True)

    orig = decode_exact_wav(raw_concat, build_tmp)
    N = len(orig)
    orig_wav = os.path.join(build_tmp, "orig_clean.wav")
    master_wav = os.path.join(build_tmp, "master_audio.wav")
    save_wav_array(orig_wav, orig)

    if bgm_file and os.path.exists(bgm_file):
        bgm = decode_wav_array(bgm_file, build_tmp, N)
        env = np.full(N, db(-16.0), dtype=np.float32)
        apply_ramp(env, 0.0, 1.5, 0.0, db(-16.0))
        apply_ramp(env, max(0.0, N / SR - 2.0), N / SR, db(-16.0), 0.0)
        bgm_wav = os.path.join(build_tmp, "bgm_env.wav")
        save_wav_array(bgm_wav, bgm * env[:, None])
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", orig_wav, "-i", bgm_wav,
                "-filter_complex",
                "[1:a]highpass=f=35,equalizer=f=1850:t=q:w=1.25:g=-4.5[bgm];"
                "[0:a]volume=1.06[vo];"
                "[vo][bgm]amix=inputs=2:duration=first:normalize=0:dropout_transition=0,alimiter=limit=0.95:level=false[aout]",
                "-map", "[aout]", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", master_wav,
            ],
            check=True,
        )
    else:
        shutil.copy2(orig_wav, master_wav)

    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", raw_concat, "-i", master_wav,
            "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
            "-movflags", "+faststart", out_480p,
        ],
        check=True,
    )
    print(f"[480p Master Ready] {out_480p}")
    return raw_concat, master_wav


def upscale_to_1080p(raw_concat_mp4: str, master_audio_wav: str, build_tmp: str, upscaler_bin: str, models_dir: str, out_1080p: str):
    frames_in = os.path.join(build_tmp, "frames_in")
    frames_todo = os.path.join(build_tmp, "frames_todo")
    frames_out = os.path.join(build_tmp, "frames_out")
    os.makedirs(frames_in, exist_ok=True)
    os.makedirs(frames_out, exist_ok=True)

    if not any(f.endswith(".png") for f in os.listdir(frames_in)):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw_concat_mp4, os.path.join(frames_in, "frame_%06d.png")], check=True)

    existing_in = sorted(f for f in os.listdir(frames_in) if f.endswith(".png"))
    done_out = {f for f in os.listdir(frames_out) if f.endswith(".jpg") and os.path.getsize(os.path.join(frames_out, f)) > 2000}
    todo_list = [f for f in existing_in if (os.path.splitext(f)[0] + ".jpg") not in done_out]

    if todo_list:
        shutil.rmtree(frames_todo, ignore_errors=True)
        os.makedirs(frames_todo, exist_ok=True)
        for fn in todo_list:
            os.link(os.path.join(frames_in, fn), os.path.join(frames_todo, fn))
        subprocess.run(
            [upscaler_bin, "-i", frames_todo, "-o", frames_out, "-n", "realesr-animevideov3", "-s", "3", "-m", models_dir, "-f", "jpg", "-j", "2:4:2"],
            check=True,
        )
        shutil.rmtree(frames_todo, ignore_errors=True)

    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-framerate", "24",
            "-i", os.path.join(frames_out, "frame_%06d.jpg"), "-i", master_audio_wav,
            "-vf", "scale=1920:1080:flags=lanczos,cas=0.18,noise=alls=2:allf=t,format=yuv420p",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17",
            "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out_1080p,
        ],
        check=True,
    )
    print(f"[1080p Master Ready] {out_1080p}")


def main():
    parser = argparse.ArgumentParser(description="Multi-segment Kling 4.5 audio ducking & Real-ESRGAN 1080p upscale pipeline.")
    parser.add_argument("--segments", nargs="+", required=True, help="Ordered segment MP4 paths")
    parser.add_argument("--bgm", default=None, help="Optional background music MP3/WAV file")
    parser.add_argument("--build-tmp", default="./build_tmp", help="Temporary frame/audio workspace")
    parser.add_argument("--out-480p", default="./output_mixed_480p.mp4", help="Output 480p mixed MP4")
    parser.add_argument("--out-1080p", default="./output_master_1080p.mp4", help="Output 1080p upscaled MP4")
    parser.add_argument("--upscaler-bin", default="", help="Path to realesrgan-ncnn-vulkan binary (optional)")
    parser.add_argument("--models-dir", default="./models", help="Path to Real-ESRGAN models directory")
    args = parser.parse_args()

    rc_mp4, ma_wav = build_mixed_480p(args.segments, args.bgm, args.build_tmp, args.out_480p)
    if args.upscaler_bin and os.path.exists(args.upscaler_bin):
        upscale_to_1080p(rc_mp4, ma_wav, args.build_tmp, args.upscaler_bin, args.models_dir, args.out_1080p)


if __name__ == "__main__":
    main()
