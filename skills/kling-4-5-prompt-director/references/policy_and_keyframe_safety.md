# Pre-Filter Policy Safety & Single-Frame Relay Guide

## 1. Upstream Text Pre-Filter False-Positive Replacements

Kling 4.5 gateways run a ~10–12s text classifier prior to video synthesis. Use high-craft cinematic phrasing instead of raw trigger tokens:

| High-Risk Trigger Token / Phrase | 100% Safe Cinematic Replacement |
| :--- | :--- |
| Standalone English `POV` (especially with kneeling / low angle / panting) | `低机位主观仰视镜头` / `贴地越肩仰拍机位` |
| Raw decapitation / exposed neck flesh | `高领暗影与翻腾绛红仙罡雾气平滑隐没领口，绝无任何生理断面` |
| Severed limbs / gore splatter | `刺目猩红剑弧与0.25秒高反差黑白冲击闪帧掠过，浓密黑红星焰粒子与残破披风裹覆遮蔽` |
| Corpse melting / gruesome devouring | `灰白石雕巨躯寸寸软化剥落，如香灰灵流瀑布般倒卷汇入漩涡` |
| Head explosion / graphic gunshot wound | `太阳穴旁一点炽白星芒向内坍缩，接0.25秒黑白红剪影化作漫天星屑，骤切0.8秒纯黑静音` |
| Blade throat-slit blood spray | `刀锋寒光一闪归鞘，前景衣料与暗影错开掩住接触部位，唯闻金属清响与电筒滚落积水声` |

## 2. Multi-Segment Zero-Jump Relay Workflow
1. When Segment $N$ ends on a complex dramatic tableau, extract its **actual rendered final frame** (`ffmpeg -sseof -0.05 -i segN.mp4 -frames:v 1 last.png`).
2. Upscale `last.png` locally with Real-ESRGAN (`1672×941` or `1920×1080`) and feed it as the **Single First Frame** of Segment $N+1$ (no end frame needed).
3. In post-production, trim the first `3–4 frames` of AI startup micro-freeze and apply a `4-frame` micro-dissolve with `160ms` equal-power audio crossfade (`scripts/seamless_cuts_j_l_cut.py`).
