<div align="center">

# Awesome Kling 4.5 Preview Prompts

**Structured Prompt Gallery · 4-Beat Sakuga & Long-Take Director Playbooks · Open-Source 1080p Anime Productions**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Model: Kling 4.5 Preview](https://img.shields.io/badge/Model-Kling%204.5%20Preview-00c853.svg)](https://klingai.com)
[![Curated Prompts](https://img.shields.io/badge/Verified%20Prompts-122%20Full%20Scripts-ff6f00.svg)](#matrix)
[![Community Catalog](https://img.shields.io/badge/Indexed%20Cases-760%20Videos-7c4dff.svg)](./index/community_cases_catalog.csv)

[![简体中文](https://img.shields.io/badge/🌐_语言-简体中文-2ea043?style=for-the-badge)](./README.md)
[![English](https://img.shields.io/badge/🌐_Language-English_(Current)-1f6feb?style=for-the-badge)](./README.en.md)


[![GitHub Stars](https://img.shields.io/github/stars/AndyWolfZwei/awesome-kling-4.5-prompts?style=for-the-badge&logo=github&label=%E2%AD%90%20Star%20Repo&color=f59e0b)](https://github.com/AndyWolfZwei/awesome-kling-4.5-prompts/stargazers)

### 🎬 Live Video Showcase (Click Any Preview to Jump to the Full 10k-Char Script)

| [🔥 45s 32-Cut 2D Sakuga Raid (`#A18`)](./prompts/01-action-combat/README.en.md#a18) | [⚔️ 45s Shrine Maiden vs Demon JSON (`#A05`)](./prompts/01-action-combat/README.en.md#a05) | [🌧️ 45s Rainy Corridor Single Take (`#C01`)](./prompts/02-camera-choreography/README.en.md#c01) |
| :---: | :---: | :---: |
| [![A18](./assets/cases/previews/a18_mosquito_32cuts.webp)](./prompts/01-action-combat/README.en.md#a18) | [![A05](./assets/cases/previews/a05_shrine_sakuga.webp)](./prompts/01-action-combat/README.en.md#a05) | [![C01](./assets/cases/previews/c01_tokyo_rain_onetake.webp)](./prompts/02-camera-choreography/README.en.md#c01) |
| [**🤖 45s Sci-Fi Exo-Armor Assembly (`#A20`)**](./prompts/01-action-combat/README.en.md#a20) | [**🎭 45s Seoul Penthouse Drama Single Take (`#D08`)**](./prompts/04-acting-dialogue-music/README.en.md#d08) | [**🎞️ 164s 1080p Dark 3D Anime Short (`Community`)**](./community/global-exam-ch521-522-164s/README.en.md) |
| [![A20](./assets/cases/previews/a20_scifi_exo_armor.webp)](./prompts/01-action-combat/README.en.md#a20) | [![D08](./assets/cases/previews/d08_seoul_couple_drama.webp)](./prompts/04-acting-dialogue-music/README.en.md#d08) | [![Ch521](./assets/community/ch521-522/preview_01_onetake_counterattack.webp)](./community/global-exam-ch521-522-164s/README.en.md) |

</div>

A structured, production-tested prompt gallery, director's engineering playbook, Agent Skill, and open-source showcase repository tailored for **Kling 4.5 Preview** (native **3–45s single-pass generation**, up to **52,000 English / 22,000 CJK character** scripts, **44.1 kHz stereo lip-sync, singing & foley**, and **deterministic 480p → 1080p upgrades**).

This repository solves one concrete question for creators and AI engineers:
> **"When I want a specific fight choreography, an unbroken single-take or smash-cut camera move, a distinct 2D/3D visual style, or frame-accurate lip-sync, what exact prompt template, keyframe setup, and verified full script should I copy?"**

---

## Table of Contents

- [1. 4-Dimensional Quick Lookup Matrix (Action · Camera · Style · Audio)](#matrix)
- [2. Five Curated Prompt Galleries (`prompts/`)](#categories)
- [3. Director's Engineering Playbooks (`docs/`)](#playbooks)
- [4. Community Open-Source Short Films & Showcases (`community/`)](#community)
- [5. AI Agent Skill, Post-Production Scripts & JSON Index (`skills/` · `scripts/` · `index/`)](#tooling)
- [6. Contributing & Credits](#contributing)

---

<a id="matrix"></a>
## 1. 4-Dimensional Quick Lookup Matrix

### A. Lookup by Action & Fight Choreography → [`prompts/01-action-combat/`](./prompts/01-action-combat/README.en.md)

| Target Action / Combat Scene | Core Control Technique | Verified Copy-Ready Templates & Cases |
| :--- | :--- | :--- |
| **1v1 Melee Weapon Clash (Swords / Spears)** | **4-Beat Anatomical Timeline** (Wind-up → Centerline clash → Sweep/evade → Sliding recovery) + `screen-left`/`right` anchors | [4-Beat Anime Fight Template](./prompts/01-action-combat/README.en.md#tpl-4beat) · [Rainy Stone-Bridge Wuxia Duel (`@zhouluobo`)](./prompts/01-action-combat/README.en.md#a03) · [30s Street Sword Form (`@aiIgnatius`)](./prompts/01-action-combat/README.en.md#a07) |
| **Multi-Fighter Brawl (Zero Missing/Extra People)** | **Draw all fighters in Frame 0** with explicit spatial zones; timestamp exact hit moments | [6-Fighter Wuxia Inn Brawl 45s (`AI追光`)](./prompts/01-action-combat/README.en.md#a01) |
| **2D Sakuga Impact Frames & Motion Smears** | Explicitly specify `0.25s stark black-and-white impact frames` (locked contact point) & `motion smears` | [Dark Washroom CQC (`@axultan`)](./prompts/01-action-combat/README.en.md#a06) · [Shrine Maiden vs Demon JSON (`@IamEmily2050`)](./prompts/01-action-combat/README.en.md#a05) · [Aerial X-Cross Impact Frames (`community/`)](./community/codex-action-experiments/README.en.md) |
| **High-Speed 18–32 Cut Sakuga & Genga Flashes** | Subdivide 45s into `1.5–2s` beats + 2-frame construction-pencil `genga` flashes | [Ultimate Mosquito Raid · 32 Cuts (`@nima2qisi2`)](./prompts/01-action-combat/README.en.md#a18) · [4-Act Canyon Ninja War (`@liyue_ai`)](./prompts/01-action-combat/README.en.md#a19) · [18-Cut Kunoichi (`@towya_aillust`)](./prompts/01-action-combat/README.en.md#a04) |
| **Hollywood Sci-Fi Exo-Armor & Heavy Mecha** | Dual-image character/insignia lock + hydraulic steam & heavy footstep foley | [45s Destroyed-City Exo-Armor (`@Goodmanprotocol`)](./prompts/01-action-combat/README.en.md#a20) · [Rainy Scrapyard Heavy Mecha](./prompts/01-action-combat/README.en.md#a22) |
| **Gunfight Escalation & Manga-to-Anime Smashes** | Start+End keyframes for exact crater landings; compare theatrical speed vs. `PACING: unhurried` TV anime timing | [Rust-Town Western Superpower Duel 45s](./prompts/01-action-combat/README.en.md#a02) · [9 Manga-to-Anime Dual-Pacing Experiments (`The Workflow Lab`)](./prompts/01-action-combat/README.en.md#a09-a17) · [Rooftop Dialogue-to-Superpower Clash (`@jerrod_lew`)](./prompts/01-action-combat/README.en.md#a08) |

| Vague Adjectives vs. 4-Beat Formula (Same First Frame) | Single First Frame Locking 6 Fighters (`45s`) | Manga Keyframe Pair → Theatrical Window Crash (`K05`) |
| :---: | :---: | :---: |
| ![4-Beat Compare](./assets/cases/blubiu_4beat_vs_vague.webp) | ![6 Fighters](./assets/cases/zhui_inn_6fighters.webp) | ![Manga Fight](./assets/cases/workflow_01_window_fall.webp) |

---

### B. Lookup by Camera & Long-Take Choreography → [`prompts/02-camera-choreography/`](./prompts/02-camera-choreography/README.en.md)

| Target Camera Movement / Pacing | Core Control Technique | Verified Copy-Ready Templates & Cases |
| :--- | :--- | :--- |
| **15–45s Unbroken Single Take** | Feed **1 concrete spatial landmark every `2.5–4s`** along a single camera trajectory; declare `no jump cuts` | [5–45s Continuous Long-Take Template](./prompts/02-camera-choreography/README.en.md#tpl-longtake) · [Tokyo Rainy Corridor 45s (`@IamEmily2050`)](./prompts/02-camera-choreography/README.en.md#c01) · [Exoskeleton Walk 45s (`@CurieuxExplorer`)](./prompts/02-camera-choreography/README.en.md#c02) |
| **Extreme Fisheye + Squash-and-Stretch** | Pair geometric grid backgrounds (pool tiles / corridors) with `extreme fisheye` & mid-motion `squash-and-stretch` | [Poolside Sketchy Ink Weapon Morph (`@IamEmily2050`)](./prompts/02-camera-choreography/README.en.md#c03) |
| **FPV Cliff Dive / Coastal Train / Parkour** | Continuous cliff-to-river FPV bank under bridge; Start+End landing locks | [12s Alpine FPV Drone Dive](./prompts/02-camera-choreography/README.en.md#c09) · [Coastal Train 1080p (`Blubiu`)](./prompts/02-camera-choreography/README.en.md#c08) · [Rooftop Parkour 45s](./prompts/02-camera-choreography/README.en.md#c04) · [45s Exo-Suit Gantry Suit-Up](./prompts/02-camera-choreography/README.en.md#c10) |
| **Shaky Smash Cuts & Cross-Medium Morphing** | Declare `Multishot, fast smash cuts` or bridge 4 distinct rendering styles across continuous subject motion | [Rodeo Multishot (`@gillesguerraz`)](./prompts/02-camera-choreography/README.en.md#c05) · [Blockbuster Trailers A & B (`AI追光`)](./prompts/02-camera-choreography/README.en.md#c06) |
| **Hitchcock Dolly-Zoom Pullback & 120° Bullet-Time Orbit** | Snap false-hope push-in into violent reverse dolly zoom; drain all color & music for a `120°` monochrome orbit | [Huangquan Road 2D Theatrical Seg03–04 (`community/`)](./community/global-exam-huangquan-98s/README.en.md) |

---

### C. Lookup by Visual Style & Medium → [`prompts/03-visual-styles/`](./prompts/03-visual-styles/README.en.md)

| Target Visual Aesthetic | Physical Texture & Lighting Tokens | Verified Copy-Ready Cases |
| :--- | :--- | :--- |
| **Traditional Chinese Ink-Wash (`Shuimo`)** | Absorbent xuan-paper bleed, dry-brush flying-white strokes, wide negative space between duelists | [Ink-Wash Sword Duel 45s (`AI追光`)](./prompts/03-visual-styles/README.en.md#s01) |
| **High-End 3D Chinese Anime / Xianxia CG** | Re-render 2D layouts into UE5-grade 3D stills (volumetric fog, metallic armor plates, zero 2D black outlines) | [3D Xianxia Spell Duel 45s](./prompts/03-visual-styles/README.en.md#s02) · [Dark 3D Short Films (`community/`)](./community/README.en.md) |
| **Exaggerated TV Anime Slapstick / Flat Ink** | Elastic facial expressions (clean brand logos off Frame 0 first!) or `100% flat solid color fills, zero gradients` | [Midnight Courier Comedy Chase 45s](./prompts/03-visual-styles/README.en.md#s03) · [Flat Sketchy Ink (`@IamEmily2050`)](./prompts/02-camera-choreography/README.en.md#c03) |
| **16mm Found Footage / Cosmic Sci-Fi / Poetic** | `Found footage, 16mm grain, gate weave` / colossal subterranean scale anchors | [16mm Salem Witch (`@techhalla`)](./prompts/03-visual-styles/README.en.md#s04) · [Subterranean Alien Astronaut (`@Alin_Reaper05`)](./prompts/03-visual-styles/README.en.md#s05) · [Child Pruning & Giant Shadow (`@umesh_ai`)](./prompts/03-visual-styles/README.en.md#s06) |
| **B&W Manga Strip → Full-Colour Anime Fight** | 3-panel B&W manga strip → colourise single panel into theatrical keyframe → animate in Kling 4.5 | [Mirror Dancer (`@madmadhere`)](./prompts/03-visual-styles/README.en.md#s07) · [Water vs Light Mage (`@axultan`)](./prompts/03-visual-styles/README.en.md#s08) · [11 Manga Keyframe Prompts](./prompts/05-keyframe-imagegen/README.en.md) |
| **Luxury Product Commercials & iPhone AI UGC Ads** | Dual-reference face+label lock; sweeping light reflection on stationary glass | [15s iPhone AI UGC Ad (`@heyitskevinai`)](./prompts/03-visual-styles/README.en.md#s09) · [360° Amber Perfume + Box Click + Lip-Sync](./prompts/03-visual-styles/README.en.md#s10) · [Skate Sneaker Ad](./prompts/03-visual-styles/README.en.md#s11) · [Frosted Serum Droplet](./prompts/03-visual-styles/README.en.md#s12) |

| Chinese `Shuimo` Ink-Wash Duel (`45s`) | TV Anime Slapstick Car Chase (`45s`) | 3×3 Storyboard Grid Pre-Production |
| :---: | :---: | :---: |
| ![Shuimo](./assets/cases/zhui_shuimo_ink.webp) | ![Gag](./assets/cases/zhui_gag_start.webp) | ![Storyboard](./assets/cases/zhui_grid_storyboard_2.webp) |

---

### D. Lookup by Lip-Sync Dialogue, Micro-Acting & Native Singing → [`prompts/04-acting-dialogue-music/`](./prompts/04-acting-dialogue-music/README.en.md)

| Audio & Performance Goal | Critical Pitfall Avoidance | Verified Copy-Ready Templates & Cases |
| :--- | :--- | :--- |
| **Face-Locked Speech (Zero Unwanted Cutaways)** | **Omit hand/prop sub-actions** during speech windows (prevents the Cutaway Trap); end with `Audio: ..., no background music` | [4s Face-Locked Anime Dialogue Template](./prompts/04-acting-dialogue-music/README.en.md#tpl-dialogue) |
| **45s Unbroken K-Drama Argument / Period Comedy** | Start+End frame lock + timed emotional escalation (restraint → outburst → sob-to-laugh → exit) | [Seoul Penthouse 45s K-Drama JSON (`@IamEmily2050`)](./prompts/04-acting-dialogue-music/README.en.md#d08) · [Auto-Shop Brothers 45s](./prompts/04-acting-dialogue-music/README.en.md#d01) · [1888 London Comedy 13k-Char Full JSON](./prompts/04-acting-dialogue-music/README.en.md#d02) · [Twilight Astronomer Lip-Sync MP4](./prompts/04-acting-dialogue-music/README.en.md#d09) |
| **Zero External Audio! Native Idol Singing & Beatbox** | Embed genre, BPM, and sectioned lyrics directly in the prompt—Kling 4.5 sings, raps, and dances natively | [Neon Idol Group Concert MV 45s](./prompts/04-acting-dialogue-music/README.en.md#d03) · [Subway Graffiti Beatbox Rap 45s (`@plasm0`)](./prompts/04-acting-dialogue-music/README.en.md#d04) |
| **1:1 Stopwatch Lip-Sync for Multi-Character Drama** | Urgent shout `≤4.0 CJK chars/s`, choked recall `2.8–3.5/s`, dying whisper `1.45/s`; **NEVER quote SFX** | [1:1 Audio-Visual Timeline Playbook](./docs/02-audio-visual-1to1-timeline.en.md) |

---

<a id="categories"></a>
## 2. Five Curated Prompt Galleries (`prompts/`)

1. **[`prompts/01-action-combat/`](./prompts/01-action-combat/README.en.md)**: 4-Beat fight formula + 17 verified melee, multi-fighter brawl, JSON sakuga, and manga-to-anime combat scripts.
2. **[`prompts/02-camera-choreography/`](./prompts/02-camera-choreography/README.en.md)**: 5–45s continuous long-take formula + 7 single-take, extreme fisheye, dual-keyframe parkour, and cross-style transition scripts.
3. **[`prompts/03-visual-styles/`](./prompts/03-visual-styles/README.en.md)**: 8 showcase scripts spanning Chinese ink-wash, 3D xianxia CG, slapstick anime comedy, 16mm found footage, cosmic sci-fi, and manga workflows.
4. **[`prompts/04-acting-dialogue-music/`](./prompts/04-acting-dialogue-music/README.en.md)**: Face-locked dialogue formula + 7 dramatic dialogue, Victorian comedy, native idol singing MV, and beatbox rap cases.
5. **[`prompts/05-keyframe-imagegen/`](./prompts/05-keyframe-imagegen/README.en.md)**: 28 companion keyframe, logo-removal, 3×3 storyboard grid, and B&W-manga-to-colour prompts (Nano Banana 3 & Seedream 5.5).

---

<a id="playbooks"></a>
## 3. Director's Engineering Playbooks (`docs/`)

- 📘 **[`01 · Sakuga Action & Long-Take Camera Grammar`](./docs/01-sakuga-and-camera-grammar.en.md)**: Five keyframe design rules, spatial speed rulers, explicit impact/smear triggers, and **480p draft → deterministic 1080p upgrade math (~60% credit savings)**.
- 📘 **[`02 · 1:1 Audio-Visual Timeline, Zero-Subtitles & Speech Rates`](./docs/02-audio-visual-1to1-timeline.en.md)**: Single-shot dialogue closure rule, syllable-per-second speech caps, quote-free SFX hygiene, dramatic audio vacuums, and zero-burned-subtitle guards.
- 📘 **[`03 · Single-Frame Relay & Content-Policy False-Positive Guide`](./docs/03-policy-bypass-and-single-frame.en.md)**: Upscaled final-frame relay for complex transformations, plus why standalone **`POV`** tokens trigger 12-second pre-filter rejections and how to replace them cleanly.
- 📘 **[`04 · Seamless Multi-Clip Cutting, J/L-Cuts & 1080p Mastering`](./docs/04-post-production-seamless-cutting.en.md)**: Trimming AI startup micro-freezes (`3–11 frames`), shockwave flashes, `0.38s` Dip-to-Black + J-Cut pre-breaths, and millisecond envelope ducking.

---

<a id="community"></a>
## 4. Community Open-Source Productions (`community/`)

[`community/`](./community/README.en.md) hosts complete, open-source multi-shot short films and experimental packs (with **unedited 10,000-character scripts, director's iteration notes, policy-rejected vs. approved contrast drafts, animated WebP previews, and lossless 1080p GitHub Release masters**):

| Open-Source Production | Specs & Style | Included Assets & Highlights |
| :--- | :--- | :--- |
| **[Global Exam Ch.521–522 · Dual Gates & Mike](./community/global-exam-ch521-522-164s/README.en.md)** | `164.33s` · `1080p`<br>Dark 3D Chinese CG | 12 first-principles directorial corrections + 5 final 10k-char scripts (49,909 chars) + `POV` false-positive contrast drafts + Plan A seam diagnostics + 1080p Release Master |
| **[Global Exam · Huangquan Road (3D & 2D Dual Editions)](./community/global-exam-huangquan-98s/README.en.md)** | `98s 3D` + `95s 2D`<br>Dual-Style Benchmark | 4 dark 3D multi-shot scripts (53,033 chars) vs. 5 theatrical 2D single-take scripts (with a `120°` monochrome bullet-time orbit) + 10 keyframe prompts + 1080p Release Master |
| **[Codex 30s / 45s / 90s Action Lab](./community/codex-action-experiments/README.en.md)** | `30s–90s`<br>2D Sakuga / 3D CG | 20 deduplicated experimental scripts: *ZhangGe* aerial X-cross impact frames, *Hangar Duel* yellow-line speed ruler, *Spatial Swap*, and *Fengdu Tribulation* 90s two-parter |

| 45s Unbroken Dual-Gate Counterattack (`ch521-522 Seg01`) | Urgent Orb Grab & Silent Rift Betrayal (`ch521-522 Seg02`) | One Coffin Freezing Millions of Demons (`huangquan 98s`) |
| :---: | :---: | :---: |
| ![Seg01](./assets/community/ch521-522/preview_01_onetake_counterattack.webp) | ![Seg02](./assets/community/ch521-522/preview_02_rift_betrayal_cut.webp) | ![Huangquan](./assets/community/huangquan/preview_huangquan_coffin_climax.webp) |

---

<a id="tooling"></a>
## 5. AI Agent Skill, Post-Production Scripts & JSON Index

### 🤖 Install `kling-4-5-prompt-director` Skill (Antigravity / Claude Code / Codex)

This repo bundles [`skills/kling-4-5-prompt-director/`](./skills/kling-4-5-prompt-director/SKILL.md) so your coding/creative AI agent automatically applies 4-Beat sakuga timing, 1:1 speech-rate math, zero-subtitle guards, and pre-filter safety checks:

```bash
# Install to Antigravity global skills
cp -R skills/kling-4-5-prompt-director ~/.gemini/config/skills/

# Or install to universal .agents / Claude Code skills directory
mkdir -p ~/.agents/skills && cp -R skills/kling-4-5-prompt-director ~/.agents/skills/
```

### 🛠️ Automation Scripts & Machine-Readable Catalog

- **[`scripts/validate_prompt_timing.py`](./scripts/validate_prompt_timing.py)**: Pre-flight validator auditing dialogue syllable speed (`chars/sec`), quoted SFX traps, standalone `POV` risks, and anti-subtitle clauses.
- **[`scripts/seamless_cuts_j_l_cut.py`](./scripts/seamless_cuts_j_l_cut.py)**: Trims AI startup micro-freezes and bridges cuts with 4-frame micro-dissolves and J/L-Cut audio overlaps.
- **[`scripts/mix_and_upscale_pipeline.py`](./scripts/mix_and_upscale_pipeline.py)**: Multi-stem BGM keyframe ducking mixer and resumable Real-ESRGAN (`realesr-animevideov3`) 1080p mastering pipeline.
- **[`index/prompts_index.json`](./index/prompts_index.json)**: Machine-readable JSON index of **122** full scripts across curated galleries and community productions.
- **[`index/community_cases_catalog.csv`](./index/community_cases_catalog.csv)**: Deduplicated catalog of **760** global community (with direct MP4 stream preview URLs) Kling 4.5 Preview test videos with creator attributions and source URLs.

---

<a id="contributing"></a>
## 6. Contributing & Credits

- Contributions of verified Kling 4.5 prompts and open-source short films are welcome! See [`CONTRIBUTING.en.md`](./CONTRIBUTING.en.md) and [`CASE_TEMPLATE.en.md`](./CASE_TEMPLATE.en.md).
- Special thanks to the creators and teams who shared public test prompts and benchmarks: `@IamEmily2050`, `@axultan`, `@zhouluobo`, `@towya_aillust`, `@CurieuxExplorer`, `@techhalla`, `@aiIgnatius`, `@plasm0`, `@jerrod_lew`, `@Alin_Reaper05`, `@umesh_ai`, `@gillesguerraz`, `@madmadhere`, `@opener_ai`, AI追光, The Workflow Lab, Blubiu, and the WaytoAGI community. Curated third-party prompts remain copyright of their original authors; repository architecture, engineering playbooks, scripts, Agent Skill, and `community/` productions are released under the [MIT License](./LICENSE).
