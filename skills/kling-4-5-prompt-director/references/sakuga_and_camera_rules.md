# Sakuga Action & Long-Take Camera Rules (Kling 4.5 Preview)

## 1. The 4-Beat Sakuga Combat Template (5s–15s Block)

```text
2D cel-shaded Japanese TV anime sakuga, crisp hand-drawn ink lineart, dynamic impact frames, 24fps anime timing.
Continuous single-take wide side-view camera, no jump cuts.
0–1.2s (Beat 1 - Wind-up): The screen-left swordsman lowers his center of gravity on the wet roof tiles as cyan lightning arcs along his blade; the screen-right lancer plants his rear boot and draws his spear back.
1.2–2.5s (Beat 2 - Dash & Clash): Both fighters burst toward the center line; weapons collide at frame center with a 0.25s stark black-and-white manga impact frame flash, scattering rainwater droplets radially.
2.5–3.8s (Beat 3 - Sweep & Evade): Fluid motion smears trail the spear's horizontal follow-through sweep while the screen-left swordsman ducks low beneath the shaft, cape snapping behind with delayed inertia.
3.8–5.0s (Beat 4 - Recovery): Boots carve twin water wakes across the tiles as both fighters slide back into poised opposing stances, framing clean breathing space between them. No text, no subtitles.
Audio: heavy rainstorm on ceramic tiles, sharp metallic sword-on-spear clang, electric crackle, boot slide in water, no speech, no background music.
```

## 2. Explicit 2D Animation Tokens Recognized by Kling 4.5
- **Impact Frames**: `0.25s stark black-and-white ink impact frames (white-on-black inverting to black-on-white brush strokes) locked at the exact point of weapon contact` / `相交瞬间插入约四分之一秒黑白手绘冲击帧，白底黑线、黑底白线交替，交点不移动`
- **Smear Frames**: `fluid motion smears along the blade arc` / `一拍一锐利残影拉弧`
- **Squash & Stretch + Fisheye**: `extreme fisheye lens distortion over curved tile lines, aggressive squash-and-stretch during mid-leap, restoring exact facial proportions upon landing`
- **Framerate Cadence**: `高速爆发动作一拍一（on ones），重压角力与慢镜悬停一拍二（on twos），两档硬边赛璐璐阴影`

## 3. Continuous Long-Take Pacing Rules (15s–45s)
- **Landmark Interval**: Introduce **1 new concrete physical landmark every 2.5–4.0 seconds**.
- **Single Camera Verb per Window**: Choose one clear verb (`贴地高速侧追` / `越肩缓缓推进` / `低机位斜侧固定远景` / `极端希区柯克逆向急拉 Dolly Zoom` / `120度极端慢动作黑白空间环绕`).
- **Delayed Environmental Consequence**: Make colossal impacts feel heavy by delaying secondary destruction by `0.3–0.5s` (e.g., *"两人从楼体两侧飞出，中间钢架大楼腰部先裂开一道横缝，慢半拍才开始倾斜坍塌"*).
