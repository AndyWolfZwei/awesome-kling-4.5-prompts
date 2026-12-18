---
name: kling-4-5-prompt-director
description: >-
  Writes, upgrades, reverse-engineers, and audits production-grade video prompts for
  Kling 4.5 / Kling 4.5 Preview (3–45s single-pass generation, 2D anime sakuga fights,
  dark 3D CG short dramas, continuous single-take choreography, 1:1 lip-synced dialogue,
  and native singing/foley). Activate whenever the user asks for Kling 4.5 prompts,
  anime/manju storyboard video scripts, start/end keyframe motion scripts, or troubleshooting
  Kling lip-sync drift, burned-in subtitles, or content-policy false positives.
---

# Kling 4.5 Prompt Director Skill

Produces verified, zero-subtitle, frame-accurate **Kling 4.5 Preview** prompts (supporting 3–45s single takes, up to 22,000 CJK / 52,000 English characters, and native 44.1 kHz stereo dialogue/foley).

## Core Workflow

### Step 1: Diagnose Input Mode & Keyframe Setup
Before writing motion text, confirm the input mode with the rules in [policy_and_keyframe_safety.md](./references/policy_and_keyframe_safety.md):
1. **Single First Frame (I2V)**: Default choice for 15–45s continuous fights, micro-acting, or heavy VFX transformations where a static end-frame might trigger image moderation. For multi-segment continuity, extract the previous clip's final frame and upscale via Real-ESRGAN as the next clip's first frame.
2. **Start + End Keyframes**: Use when fast travel (parkour, window-crash fall, transformation) requires an exact landing composition.
3. **Keyframe sanity rules**:
   - All fighters in a multi-person brawl (e.g., 6-person inn fight) **must already be visible in Frame 0**.
   - Leave ground space and repeating spatial rulers (floor yellow line, taut iron chains, pillars, tiles) to anchor speed.
   - Enforce strict 180° left- vs. right-facing faction alignment (including background gates/structures).
   - Remove real brand logos or sign text from Frame 0 before I2V.
   - **Token economy**: When Frame 0 is uploaded, focus on motion vectors, camera verbs, micro-acting, and audio—do not waste tokens re-describing static background props.

### Step 2: Architect Camera & Action Beats
Select the structural pattern matching the scene goal (details in [sakuga_and_camera_rules.md](./references/sakuga_and_camera_rules.md)):
- **Fast 2D/3D Combat (5–15s or segmented 45s)**: Apply the **4-Beat Physical Formula** (`Wind-up compression` → `Centerline dash & clash` → `Explicit impact/smear frames & counter` → `Sliding recovery`). Pin fighters to `screen-left` / `screen-right`. Explicitly state the timestamp and contact point for `black-and-white impact frames (0.25s)` and `fluid motion smears`.
- **Unbroken Single Take (15–45s)**: Declare `One Continuous Shot / 真·一镜到底，严禁切镜或跳切` upfront. Feed **one concrete physical landmark every 2.5–4 seconds** connected by one explicit camera verb per beat.
- **Colossal Scale / God-Tier Reveal**: Pair an **intimate face/eye extreme close-up** (ambient audio stripped) with an immediate **hard cut on the final syllable into a 6-second unbroken wide two-shot** showing both tiny protagonist and towering colossus in the same frame.
- **High-Density Dramatic Short Drama (30–45s CJK)**: Target the **9,000–13,500 Chinese character** sweet spot when full micro-acting (throat swallows, knuckle tension, pupil focus shifts, breathing cadence, acoustic decay) is required; or use structured JSON (`meta` / `visual_style` / `pacing` / `timeline` / `audio`) for stylized 2D experimental pieces.
- Need a battle-tested reference? Query the bundled catalog:
  ```bash
  python3 ~/.gemini/config/skills/kling-4-5-prompt-director/scripts/search_prompt_library.py "<keyword>"
  ```

### Step 3: Enforce 1:1 Audio-Visual Timeline & Quote Hygiene
Apply every rule in [dialogue_and_audio_sync.md](./references/dialogue_and_audio_sync.md):
1. **100% Single-Shot Dialogue Closure**: Every quoted spoken line (`「...」` or `“...”`) **must finish completely inside the single time window where it starts**. Never let a line spill across subsequent storyboard windows.
2. **Avoid the Cutaway Trap**: During a face-locked spoken line, **omit hand/prop sub-actions** (e.g., pushing levers or drawing items), or Kling 4.5 will cut away from the speaker's mouth to an insert shot.
3. **Mandatory Chinese Speech-Rate Caps**:
   $$\text{Min Window (s)} = \frac{\text{Spoken Chars}}{\text{Rate Cap}} + N_{\text{ellipsis}} \times 0.5\text{s} + 0.3\text{s}$$
   - Urgent shout / warning: **`≤ 4.0 chars/sec`**
   - Calm narration / system female broadcast: **`3.2 – 3.8 chars/sec`** (specify reading ID digits one by one)
   - Choked monologue / trembling recall: **`2.8 – 3.5 chars/sec`** (reserve `0.4–0.6s` per `……`)
   - Dying / breathless whisper: **`1.3 – 1.8 chars/sec`**
4. **Strict Quote Ban on SFX & Silent Lips**: **NEVER** put quotation marks around onomatopoeia (`咔嚓`, `轰隆`, `砰`) or mouthed silent words, or the TTS engine will speak them aloud.
5. **Dramatic Audio Vacuum**: Explicitly command `0.5–2.5s` low-frequency drop or total silence right before fatal impacts or horror reveals; end dialogue/foley-only clips with an explicit `Audio: ..., no background music` directive.

### Step 4: Zero-Subtitle Guards & Pre-Filter Policy Safety
1. **Zero Burned-In Text**: Always include the anti-subtitle/anti-UI block at the top of the prompt:
   `画面全域 100% 纯净无任何文字、无中英文字幕、无底部白色烧录字幕、无系统UI面板、无水印、无标题、无片尾卡。提到任何姓名、编号或数值仅由声音播报，严禁在画面生成字样。`
2. **Ban Standalone English `POV`**: Never write standalone `POV` (especially near kneeling, low-angle look-up, or heavy breathing—it causes 12-second pre-filter false-positive rejections). Always write `低机位主观仰视镜头` or `贴地越肩仰拍机位`.
3. **Cinematic Aesthetics over Raw Anatomy**: Replace forensic gore terms with high-craft cinematic imagery (crimson astral mist veiling high collars, 0.25s B&W impact silhouettes, stone-ash spirit cascades, foreground cloak occlusion).

### Step 5: Mandatory Automated Validation & Cost-Optimal Delivery
1. Save or pipe the generated prompt and run the validator script before delivering to the user:
   ```bash
   python3 ~/.gemini/config/skills/kling-4-5-prompt-director/scripts/validate_prompt_timing.py <prompt_file.txt>
   ```
2. Fix any `[SPEED OVERFLOW]`, `[QUOTE TRAP]`, `[HIGH-RISK]`, or `[WARN]` items until the check outputs `[PASS]`.
3. Remind the user of the optimal production workflow: **Roll 480p drafts first to lock choreography and lip-sync, then 1-click deterministically upgrade the winning take to 1080p** (saves ~40%–60% credits while preserving exact frames and audio).

## References & Examples
- [sakuga_and_camera_rules.md](./references/sakuga_and_camera_rules.md) — 4-Beat fight template, impact/smear triggers, long-take landmarks.
- [dialogue_and_audio_sync.md](./references/dialogue_and_audio_sync.md) — Speech-rate math, cutaway trap fix, audio vacuum design.
- [policy_and_keyframe_safety.md](./references/policy_and_keyframe_safety.md) — Pre-filter false-positive dictionary & single-frame relay workflow.
- [01_sakuga_4beat_and_json.md](./examples/01_sakuga_4beat_and_json.md) — Short 4-Beat sakuga & 45s JSON prompt examples.
- [02_dark_3d_cinematic_10k.md](./examples/02_dark_3d_cinematic_10k.md) — Master-grade 3D Chinese anime cinematic prompt structure.
