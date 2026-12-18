> 🌐 **Language**: **English (Current)** | [简体中文](./04-post-production-seamless-cutting.zh-CN.md) · [⬅ Back to Home](../README.md)

# 04 · Seamless Multi-Clip Cutting, J/L-Cuts & 1080p Mastering Pipeline

Even with 45s native clips, assembling a **90s–3min+** theatrical short via naive `ffmpeg concat` creates jarring seams: micro-freezes at cut points, exposure jumps, and abrupt audio walls. This guide documents our frame-quantified local finishing workflow (see [`scripts/`](../scripts/)).

---

## 1. Three Physical Causes of Jarring AI Video Seams

Frame-difference and luminance profiling across multi-segment Kling 4.5 outputs reveals:
1. **Startup Micro-Freeze (`3–11 frames` / `0.12–0.46s`)**: I2V clips spend their first few frames accelerating out of the static input keyframe. Leaving them intact makes every cut stutter.
2. **Tail Pose Hold (`0.3–1.0s`)**: When dialogue or primary motion finishes early, characters hold an awkward static pose at the end of the clip.
3. **Cross-Clip Exposure Drift & Hard Audio Walls**: Two clips generated in the same dark corridor can differ by `30%–50%` in base luminance, and stereo room tone snaps abruptly at raw joins.

---

## 2. Three Hollywood Seam-Polishing Recipes (Plan A)

### Recipe A: High-Impact Action → Exterior Reaction (`Impact Surge + L-Cut`)
- Trim the final `0.8–1.0s` static hold off Clip 1 and the first `0.3–0.46s` startup freeze off Clip 2.
- Apply a subtle `4-frame` brightness/warmth surge across the join, and let Clip 1's thunder/impact sub-bass spill **`1.0s` (L-Cut)** into Clip 2.

### Recipe B: Sudden Action Stop → Psychological Suspense (`0.38s Dip-to-Black + J-Cut`)
- Match initial gamma across the corridor clips, fade into a **`0.38s` theatrical eye-close Dip-to-Black**, and start Clip 2's trembling breath and cloth rustle **`0.17s` early inside the black frames (J-Cut)** while Clip 1's metallic blade ring decays out.

### Recipe C: Upscaled Final-Frame Relay (`4-Frame Micro-Dissolve`)
- Trim the first `3–4` startup frames of the relayed clip and join with a **`4-frame` micro-dissolve + `160ms` equal-power audio crossfade** for an invisible zero-jump continuation.

---

## 3. Millisecond BGM Keyframe Ducking & Cinema Loudness

- **Keyframe Envelope Ducking**: Push orchestral/action stems to `-6dB ~ -3dB` on pure combat beats, duck smoothly to `-14dB ~ -16dB` under shouted dialogue, and drop to `-28dB / mute` `0.3s` ahead of suspense vacuums or dry system death broadcasts.
- **Unwanted Native Music Removal**: If an AI clip contains unwanted generated background music alongside great voice acting, split the stereo track at 48 kHz into `speech` / `music` / `sfx` stems using **BandIt v2**, discard the `music` stem, and remix `speech + sfx` with your custom score.
- **Final Master Targets**: `-21 dB ~ -16 LUFS` integrated loudness, **`-1.0 dBTP` True Peak** ceiling.
