# Awesome Kling 4.5 Preview Prompts

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Model: Kling 4.5 Preview](https://img.shields.io/badge/Model-Kling%204.5%20Preview-00c853.svg)](https://klingai.com)
[![Curated Prompts](https://img.shields.io/badge/Verified%20Prompts-85%2B%20Full%20Scripts-ff6f00.svg)](./README.md#matrix)
[![Community Catalog](https://img.shields.io/badge/Indexed%20Cases-397%20Videos-7c4dff.svg)](./index/community_cases_catalog.csv)

**[简体中文](./README.md) | [English](./README.en.md)**

A structured, production-tested prompt gallery, director's engineering playbook, and open-source showcase repository for **Kling 4.5 Preview** (up to **45s single-pass generation**, **52,000-char scripts**, **44.1 kHz stereo lip-sync & foley**, and **deterministic 480p → 1080p upgrades**).

---

## Repository Highlights

1. **Curated Prompt Galleries by Action, Camera, Style & Audio (`prompts/`)**:
   - [`01-action-combat`](./prompts/01-action-combat/README.md): 4-Beat anime sakuga fight formula, 6-character wuxia brawl, rainy stone-bridge duel, 18-cut kunoichi slash, JSON shrine battle, and 9 manga-to-anime start/end keyframe experiments.
   - [`02-camera-choreography`](./prompts/02-camera-choreography/README.md): 5–45s continuous single-take spatial landmark formula, Tokyo rainy corridor unbroken 45s take, extreme fisheye squash-and-stretch, rooftop parkour, and cross-style trailer transitions.
   - [`03-visual-styles`](./prompts/03-visual-styles/README.md): Chinese `shuimo` ink-wash swordplay, 3D xianxia CG, exaggerated TV anime comedy faces, 16mm found-footage horror, alien megastructures, and manga-panel animation workflows.
   - [`04-acting-dialogue-music`](./prompts/04-acting-dialogue-music/README.md): Face-locked lip-sync dialogue formula (avoiding the cutaway trap), 45s dramatic two-handers, 1888 Victorian comedy JSON, underground beatbox rap, and native idol singing/dancing MVs.
   - [`05-keyframe-imagegen`](./prompts/05-keyframe-imagegen/README.md): 28 companion keyframe, logo-cleanup, 3×3 storyboard grid, and manga-to-colour prompts (Nano Banana 3 & Seedream 5.5).

2. **Director's Playbooks (`docs/`)**:
   - [`01-sakuga-and-camera-grammar.md`](./docs/01-sakuga-and-camera-grammar.md): Keyframe rules, impact/smear frame triggers, and 480p-first credit math (~60% savings).
   - [`02-audio-visual-1to1-timeline.md`](./docs/02-audio-visual-1to1-timeline.md): 1:1 single-shot dialogue closure, syllable-per-second speech caps, quote-free SFX rules, and zero-burned-subtitle guards.
   - [`03-policy-bypass-and-single-frame.md`](./docs/03-policy-bypass-and-single-frame.md): Single-first-frame relay for complex VFX and avoiding false-positive pre-filter triggers (such as standalone `POV` tokens).
   - [`04-post-production-seamless-cutting.md`](./docs/04-post-production-seamless-cutting.md): Trimming AI startup micro-freezes, Dip-to-Black + J/L-Cut audio bridging, and Real-ESRGAN 1080p mastering.

3. **Open-Source Multi-Shot Productions (`community/`)**:
   - [`global-exam-ch521-522-164s`](./community/global-exam-ch521-522-164s/README.md): Full 164.33s 1080p dark 3D anime short film case study with 12 directorial iterations, five 10,000-char scripts, policy-contrast drafts, and lossless 1080p Release master.
   - [`global-exam-huangquan-98s`](./community/global-exam-huangquan-98s/README.md): Side-by-side 98s 3D CG multi-shot edition vs. 95s 2D sakuga continuous-shot edition (featuring a 120° monochrome bullet-time orbit).
   - [`codex-action-experiments`](./community/codex-action-experiments/README.md): 20 deduplicated 30s/45s/90s experimental action and narrative scripts.

4. **Agent Skill, Tooling & Machine-Readable Index (`skills/` · `scripts/` · `index/`)**:
   - **Agent Skill**: [`skills/kling-4-5-prompt-director/SKILL.md`](./skills/kling-4-5-prompt-director/SKILL.md) — ready-to-install skill for Antigravity (`~/.gemini/config/skills/`), Claude Code, and Codex to author & audit Kling 4.5 Preview scripts automatically.
   - [`scripts/validate_prompt_timing.py`](./scripts/validate_prompt_timing.py), [`scripts/seamless_cuts_j_l_cut.py`](./scripts/seamless_cuts_j_l_cut.py), [`scripts/mix_and_upscale_pipeline.py`](./scripts/mix_and_upscale_pipeline.py)
   - [`index/prompts_index.json`](./index/prompts_index.json) & [`index/community_cases_catalog.csv`](./index/community_cases_catalog.csv) (397 deduplicated community cases).
