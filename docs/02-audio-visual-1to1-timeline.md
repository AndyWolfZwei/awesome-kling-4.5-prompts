> 🌐 **Language**: **English (Current)** | [简体中文](./02-audio-visual-1to1-timeline.zh-CN.md) · [⬅ Back to Home](../README.md)

# 02 · 1:1 Audio-Visual Timeline, Zero-Subtitles & Speech-Rate Engineering

When producing 15–45s narrative anime clips with multi-character dialogue and system broadcasts, three failures ruin otherwise great renders: **① rushed or spilled-over lip-sync across cuts; ② garbled white subtitles or UI boxes burned into the bottom of the frame; ③ sound-effect words spoken aloud by the voice actor**. Here are the exact quantitative fixes.

---

## 1. Script Length Sweet Spot for 30–45s Drama

- Under-specified prompts (`< 3,000` CJK / `< 6,000` English chars) leave micro-acting empty, resulting in stiff poses.
- Our tested high-fidelity sweet spot for 30–45s dramatic segments is **9,000–13,500 Chinese characters** (or **15,000–28,000 English characters**, well within Kling 4.5's 22k/52k limits), investing detail in **throat swallows, knuckle tension, pupil focus shifts, vocal resonance, and room decay**.

---

## 2. The 1:1 Single-Shot Dialogue Closure Rule

### Rule A: Zero Cross-Shot Spillover
**Every quoted spoken line must start and finish 100% inside its own single camera beat.**
- **Broken pattern**: Placing a 40-character speech inside a `01.25–01.75s` (`0.5s`) shot header and explaining reactions over the next four shots—the model either speed-raps at 4× speed or animates the wrong character's mouth after the cut.
- **Correct pattern**: Compute the required duration from the speech-rate table first (e.g., `3.6s`), then size that camera beat to `01.20–05.10s` with `0.2s` inhale lead-in and `0.25s` mouth-close hold.

### Rule B: Avoid the Cutaway Trap
During a face-locked spoken line, **do not describe hand operations or prop close-ups in the same beat** (e.g., *"pushes the twin glowing throttle levers with gloved hands while speaking"*), or Kling 4.5 will treat that sub-action as an insert cut away from the speaker's face. Keep face-locked dialogue beats strictly focused on facial expression and gaze.

---

## 3. Empirical Speech-Rate Redlines

$$\text{Min Window (s)} = \frac{\text{Spoken Units}}{\text{Target Rate}} + N_{\text{ellipsis}} \times 0.5\text{s} + 0.3\text{s (mouth lead/tail)}$$

| Emotional & Vocal State | Safe Max Rate (Mandarin CJK) | Safe Max Rate (English) | Pacing Notes |
| :--- | :---: | :---: | :--- |
| **Urgent shout / battle warning** | **`≤ 4.0 chars/s`** | `≤ 2.8 words/s` | Crisp plosives; >4.2 CJK chars/s smears syllables |
| **Calm dialogue / cold system voice** | **`3.2 – 3.8 chars/s`** | `2.2 – 2.6 words/s` | Instruct IDs to be read digit-by-digit; zero reverb |
| **Guilt monologue / trembling recall** | **`2.8 – 3.5 chars/s`** | `1.8 – 2.2 words/s` | Reserve **`0.4 – 0.6s`** real breath pause per `……` / `...` |
| **Mortal wound / breathless whisper** | **`1.3 – 1.8 chars/s`** | `0.9 – 1.3 words/s` | Keep to 2–6 words max; emphasize airflow |

> Run [`scripts/validate_prompt_timing.py`](../scripts/validate_prompt_timing.py) on any `.txt` prompt to audit dialogue rates automatically.

---

## 4. Strict Quote Hygiene & Dramatic Audio Vacuums

1. **NEVER Put Quotes Around Onomatopoeia or Silent Mouthing**:
   - Wrapping `"clang"`, `"boom"`, `"咔嚓"`, or a silently mouthed `"sorry"` inside quotation marks causes Kling 4.5's TTS synthesizer to read the word aloud as dialogue!
   - **Rule**: Only lines spoken aloud by a vocal cord belong inside quotes; write foley and silent lip movements in plain prose.
2. **Weaponize Audio Vacuums (`0.5–2.5s` Total Silence)**:
   - Command an explicit sub-bass drop or full-spectrum silence right before a fatal strike or shocking reveal, and end dialogue/foley clips with `Audio: ..., no background music`.

---

## 5. 100% Zero-Burned-Subtitle & Anti-UI Guard Block

Place this guard at the top of every narrative prompt (and reiterate on system-voice beats):

```text
Clean edge-to-edge theatrical widescreen frame: no titles, no burned-in white subtitles, no captions, no on-screen text, no HUD/UI windows, no watermarks, no end cards. Any character names, ID numbers, or scores mentioned must be spoken in audio only and never rendered visually on screen.
```
