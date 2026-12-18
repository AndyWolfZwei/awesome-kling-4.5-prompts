> 🌐 **Language**: **English (Current)** | [简体中文](./03-policy-bypass-and-single-frame.zh-CN.md) · [⬅ Back to Home](../README.md)

# 03 · Single-Frame Relay & Content-Policy False-Positive Guide

Creators producing dark fantasy, intense martial arts, or psychological thrillers frequently hit two unexpected moderation roadblocks: **① complex battle-damage or supernatural transformation end-frames get rejected by static image filters; ② completely legitimate dramatic scripts fail within 12 seconds due to pre-filter keyword false positives (`content_policy_rejected`)**. Below are the verified solutions.

---

## 1. Solving End-Frame Moderation Blocks: Clean First Frame + Upscaled Final-Frame Relay

1. **Drop Risky Static End Frames → Drive with a Clean Single First Frame**:
   - Upload a clean, spatially clear opening standoff frame and let timed prose drive the supernatural transformation—single-first-frame I2V produces far smoother camera pushes and fluid morphing than forced dual-frame interpolation.
2. **Zero-Jump Multi-Clip Relay (Extract Final Frame + Real-ESRGAN Upscale)**:
   - To continue a 30s cliffhanger seamlessly into a 12–30s climax, extract the **actual rendered last frame** of Clip $N$, upscale it via Real-ESRGAN (`1672×941` or `1920×1080`), and feed it as the **Single First Frame** of Clip $N+1$.

---

## 2. Pre-Filter Keyword False-Positive Dictionary (Empirically Verified)

Upstream gateways run a ~10–12s text classifier before video rendering. Certain common filmmaking abbreviations trigger instant false positives when paired with action verbs:

### Fatal False-Positive #1: Standalone English `POV` + Kneeling / Low-Angle / Panting
- **Observed Bug**: In a standard corridor thriller scene (a cornered survivor slumping against a wet wall looking up at an approaching judge), using standalone **`POV`** alongside *"kneeling"*, *"low-angle look-up"*, and *"heavy panting"* triggered a 100% repeatable 12-second adult-label false positive.
- **100% Fix**: **Eliminate standalone `POV` tokens completely.** Replace with descriptive camera phrasing (`low-angle subjective look-up camera` / `低机位主观仰视镜头`). Rejection rate immediately drops to **0%**.

### Fatal False-Positive #2: Forensic Anatomy Terms vs. Cinematic Fantasy Imagery

| High-Risk Raw Anatomy Phrasing (Avoid) | 100% Approved High-Craft Cinematic Phrasing (Use) |
| :--- | :--- |
| `POV + kneeling + heavy panting` | `Low-angle subjective look-up shot; sliding down the damp wall into shadow with shallow tensely held breath` |
| `Decapitated neck stump / exposed flesh` | `High collar veiled in churning crimson astral mist, completely concealing any anatomical seam` |
| `Severed limbs / gore splatter` | `Blinding crimson sword arc and 0.25s stark B&W impact flash; dense dark-red starlight embers and tattered cloak occlude the silhouette` |
| `Rotting monster corpse eaten` | `Colossal grey-stone deity fractures and softens into cascading incense-ash spirit streams drawn into the vortex` |
| `Graphic head explosion` | `A pinpoint of white telekinetic starlight outside the temple implodes into a 0.25s monochrome silhouette burst of starlight dust, cutting to 0.8s pure black silence` |
| `Throat-slit blood spray` | `Cold blade flash returning to scabbard while foreground cloak overlaps the contact point; only a metallic click and a flashlight rolling into shallow water` |

> Full side-by-side rejected vs. approved script pairs are archived in [`community/global-exam-ch521-522-164s/policy-contrast/`](../community/global-exam-ch521-522-164s/policy-contrast/).
