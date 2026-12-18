> 🌐 **Language**: **English (Current)** | [简体中文](./01-sakuga-and-camera-grammar.zh-CN.md) · [⬅ Back to Home](../README.md)

# 01 · Kling 4.5 Sakuga Action & Long-Take Camera Grammar

**Kling 4.5 Preview** expands native single-pass generation to **3–45 seconds** (plus `-1` smart auto-duration) with up to **52,000 English / 22,000 non-English characters**. Eliminating teleportation, limb morphing, and erratic jump cuts in long action sequences comes down to one principle: **replace vague hype adjectives with spatially anchored physical beats**.

---

## 1. Five Golden Rules of Keyframe Input Design

1. **Leave Running Room & Repeating Spatial Rulers**:
   - Avoid tight face-filling frames at the start of a duel. Use a **slightly low-angle wide side/three-quarter two-shot** showing both fighters' boots and open ground between them.
   - Include **repeating environmental rulers** (e.g., a continuous hangar floor yellow line, taut diagonal iron chains, corridor pillars, pool tile grids) so the physics engine solves velocity and travel distance accurately.
2. **All Fighters Must Appear in Frame 0 for Multi-Person Brawls**:
   - In a single-first-frame brawl (such as a 6-person wuxia inn fight), **draw every participant into Frame 0 with clear spatial zones** so characters never vanish or duplicate mid-fight.
3. **Add an End Frame for Exact Landings; Use Single First Frame for Heavy Transformations**:
   - Fast traversal (rooftop parkour, crashing out a skyscraper window into a street crater) stays rock-solid when anchored with **Start + End Keyframes**.
   - When an ending involves extreme colossal transformations or battle damage that might false-trigger static image filters, drive from a **clean Single First Frame + timed prose** for smoother camera dynamics.
4. **Enforce the 180° Faction Axis**:
   - Lock screen-left characters (and background gates/spirits behind them) facing right, and screen-right opponents/structures facing left. Never invert foreground/background scale perspective.
5. **Describe Motion Delta Only—Do Not Re-Describe Static Props**:
   - Once Frame 0 is uploaded, re-describing outfits and static walls wastes attention tokens and invites texture drift. Spend tokens on **center-of-gravity shifts, weapon trajectories, camera verbs, and audio**.
   - **Scrub Brand Logos & Sign Text from Frame 0**: Real car badges or shop signs get tracked and warped into garbled text during I2V—clean them with an image-edit pass first.

---

## 2. The 4-Beat Anime Sakuga Fight Formula

Never prompt *"ultra dynamic fast epic anime fight"*. Break every clash into **4 anatomical beats** and pin each fighter to `screen-left` or `screen-right`:

| Beat | Typical Window | Mandatory Physical Elements |
| :--- | :---: | :--- |
| **Beat 1 · Wind-up** | `0.0–1.2s` | Center of gravity compresses low, boots kick up water/dust, weapon draws back, cape lags |
| **Beat 2 · Dash & Clash** | `1.2–2.5s` | Spine stretches into a forward arc toward centerline, fixed contact point, sparks/shockwave |
| **Beat 3 · Impact & Counter** | `2.5–3.8s` | Explicit sakuga tokens (below), horizontal sweep / low duck evasion, smear arc |
| **Beat 4 · Recovery** | `3.8–5.0s` | Boots carve sliding wakes to bleed momentum, dust settles half a beat later, new standoff |

### Explicit 2D Animation Trigger Tokens
Always specify **at what timestamp** and **who hits whom**:
- **Impact Frames**: `stark black-and-white manga impact frames flash for 0.25s locked at the exact point of weapon contact`
- **Smear Frames**: `fluid motion smears (smear frames) trailing the blade sweep`
- **Squash & Stretch**: `aggressive squash-and-stretch during mid-leap, restoring exact facial proportions upon landing`
- **Framerate Cadence**: `fast bursts animated on ones, heavy grappling on twos, crisp two-tone cel shadows, zero plastic 3D look`

---

## 3. Scripting 5–45s Unbroken Single Takes

1. **One Concrete Spatial Landmark Every `2.5–4 Seconds`**:
   - Chain tangible obstacles along one camera path (`terracotta roof tiles → brick chimney vault → stone clocktower ledge → harbor airships`).
   - Packing 5 maneuvers into 4 seconds causes frantic fast-forward; holding 1 pose across 15 seconds causes background drift.
2. **One Explicit Camera Verb per Beat**:
   - Use unambiguous verbs (`static wide two-shot`, `low-angle lateral tracking right`, `slow dolly push-in`, `extreme Hitchcock dolly-zoom pullback`).
3. **Establish Colossal Scale via an Immediate Wide Two-Shot Hard Cut**:
   - Pair an **extreme eye close-up** (ambient audio stripped) with an immediate **hard cut on the final syllable into a 6-second unbroken wide two-shot** keeping both tiny human and towering colossus in the same frame.

---

## 4. Credit Math: Draft at 480p First → Deterministic 1080p Upgrade (~60% Savings)

Kling 4.5 lets you iterate choreography and lip-sync in **480p Draft** mode, then click **Upgrade to 1080p** on the winning take:
- **100% Frame & Audio Lock**: Upgrading a 480p draft preserves the exact motion trajectory, framing, and stereo audio track while reconstructing crisp 1080p linework.
- **40%–60% Budget Reduction**: Three 480p drafts + one 1080p upgrade costs roughly ~58% of three blind 1080p rolls. Finish all prompt tweaks at 480p first.
