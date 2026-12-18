> 🌐 **语言切换**: **简体中文 (当前)** | [English](./README.en.md) · [⬅ 返回首页](../../README.md)

# 02 · 镜头调度、一镜到底与特殊运镜图鉴 (Camera & Choreography)

本目录聚焦 **Kling 4.5 Preview** 的空间运镜控制：15–45 秒真一镜到底（Single Continuous Take）、首尾双帧落点锁定、极限鱼眼挤压拉伸、手持快切（Smash Cuts）与跨画风无缝转场。

---

## 目录

1. [通用标准模板：5–45s 连续摇臂/跟拍长镜头空间地标公式（Blubiu 实测）](#tpl-longtake)
2. [C01 · 45 秒一镜到底：东京雨夜走廊的静默与爆发（@IamEmily2050 + @opener_ai 复现）](#c01)
3. [C02 · 45 秒写实一镜到底：外骨骼助行连续长镜头（@CurieuxExplorer · 首尾帧）](#c02)
4. [C03 · 极限鱼眼镜头与夸张挤压拉伸：手绘墨线泳池变身（@IamEmily2050 · JSON）](#c03)
5. [C04 · 屋顶快递跑酷：首尾双帧锁定终点构图的高速跟拍（AI 追光 · 45s）](#c04)
6. [C05 · 斗牛场手持多镜头硬切：Smash Cuts 动感实验（@gillesguerraz）](#c05)
7. [C06 · 大片预告 A：暗黑史诗四种视觉风格无缝合流转场（AI 追光 · 45s 首尾帧）](#c06)
8. [C07 · 大片预告 B：高饱和狂欢节奏与背景空间大字视差（AI 追光 · 45s 首尾帧）](#c07)

---

<a id="tpl-longtake"></a>
## 通用标准模板：5–45s 连续长镜头空间地标公式

- **来源**：Blubiu Benchmark (`Scripting 5–45 s continuous long takes and Auto (-1) duration`)
- **核心法则**：每 `2.5–4 秒` 给摄影机一个新的具象物理空间地标（如：瓦片屋脊 → 红砖烟囱翻越 → 石钟楼边缘 → 海港飞艇），用单一连续镜头动词串联；若单窗口塞入 5 个动作会变成鬼畜快进，若 15 秒只写一个姿态背景就会漂移。

```text
Multi-beat continuous crane/tracking template (5–15 s or Auto −1)Hand-painted theatrical anime film aesthetic, painterly clouds and warm sunlight, rich atmospheric depth, fluid 24fps animation.
One continuous unbroken tracking-to-crane shot following a white-haired courier girl in an olive hooded windbreaker:
0–2.5s: low-angle lateral tracking shot as she sprints across sunlit Mediterranean terracotta rooftops and vaults cleanly over a red brick chimney, cape and leather satchel strap whipping in the sea wind.
2.5–5.0s: she lands lightly on a weathered stone clocktower ledge in the foreground while the camera cranes smoothly upward and wide behind her to reveal gigantic brass-and-canvas airships drifting above the turquoise harbor.
Audio: brisk footsteps on ceramic tiles, cloth flapping in coastal wind, distant airship horn echoing over waves, no speech, no background music.
```

---

<a id="c01"></a>
## C01 · 45 秒一镜到底：东京雨夜走廊的静默与爆发

- **原作者 / 来源**：[@IamEmily2050](https://x.com/IamEmily2050/status/2131397988937506943) ｜ 社区复现验证：[@opener_ai (Jin.B)](https://x.com/opener_ai/status/2132319321284387221)
- **模式与规格**：`45s` · `16:9` · `#一镜到底` `#情绪递进` `#JSON结构`
- **原片播放**：[Emily 原帖视频](https://x.com/IamEmily2050/status/2131397988937506943) ｜ [Jin.B 同词复现视频](https://x.com/opener_ai/status/2132319321284387221)

### 为什么有效
- 在 JSON 顶层用 `"pacing": "45s unbroken single take; slow quiet tension, micro-hesitation, sudden raw rupture..."` 锁死整条 45 秒严禁切镜，并明确情绪弧线。

### 完整可复制 Prompt
```json
{
  "pacing": "45s unbroken single take; slow quiet tension, micro-hesitation, sudden raw rupture, ice-cold finish.",
  "visual_physics": {
    "medium": "35mm naturalistic cinema film, fine grain",
    "color": "warm-lifted milky blacks, airy highlights, restrained nocturnal palette",
    "lighting": "low amber floor lamp behind them mixing with cool rain-streaked Tokyo skyline light through tall hallway glass"
  },
  "environment": {
    "location": "dim Tokyo high-rise apartment hallway at 1:30 AM",
    "layout": "wooden dining chair screen-left by rain-streaked glass; dark foyer entrance screen-right; narrow hardwood corridor between them"
  },
  "characters": {
    "woman": {
      "appearance": "Japanese woman, 31, narrow angular jawline, dark tired almond eyes with faint under-eye shadows, unretouched matte skin with natural pores, dark shoulder-length straight hair tucked behind her right ear with two loose strands brushing her cheek",
      "wardrobe": "oversized dark charcoal ribbed cashmere sweater with slightly pushed-up sleeves, loose black wool trousers, barefoot",
      "posture_and_tells": "seated sideways on the wooden chair in half-shadow, spine straight, hands resting calmly on her thighs, watching him with eerie unblinking stillness"
    },
    "man": {
      "appearance": "Japanese man, 33, lean build, slightly damp sh
```

---

<a id="c02"></a>
## C02 · 45 秒写实一镜到底：外骨骼助行连续长镜头

- **原作者 / 来源**：[@CurieuxExplorer](https://x.com/CurieuxExplorer/status/2131371895547363675)
- **模式与规格**：`Start + End Keyframes` · `45s` · `16:9` · `1080p` · `#写实长镜头` `#人物跟随`
- **原片播放**：[X 原帖视频](https://x.com/CurieuxExplorer/status/2131371895547363675)

### 完整可复制 Prompt
```text
Prompt:

Create a 45-second, 16:9, hyper-realistic live-action cinematic video in one continuous unbroken shot. Use @ Image 1 as the exact opening keyframe and use @ Image 2 as the exact ending keyframe. The video must begin exactly from the macro close-up composition and mood of Image 1, and must end exactly in the fully assembled standing reveal shown in Image 2.

Core concept:

This is a premium, emotionally uplifting tech-for-good transformation film about a futuristic assistive lower-body exoskeleton helping restore human mobility. The tone is hopeful, precise, elegant, and deeply human. The entire film should feel like a scene from a major cinematic feature, while also functioning like ultra-premium industrial macro videography. No cuts. No montage. No jump transitions. One single continuous camera move from start to finish.

Reference image roles:

@ Image 1 is the direct opening
```

---

<a id="c03"></a>
## C03 · 极限鱼眼镜头与夸张挤压拉伸：手绘墨线泳池变身

- **原作者 / 来源**：[@IamEmily2050](https://x.com/IamEmily2050/status/2132268398503772345)
- **模式与规格**：`45s` · `16:9` · `#鱼眼畸变` `#挤压拉伸` `#水墨冲击帧` `#JSON提示词`
- **原片播放**：[X 原帖视频](https://x.com/IamEmily2050/status/2132268398503772345)

### 导演拆解
- 鱼眼在带有几何网格/边缘线（如泳池瓷砖、走廊透视线）的场景中最有效：圆弧池底天然承接广角弯曲，人物在动作中段发生夸张拉伸（Squash-and-Stretch），落定后恢复脸型。

### 完整可复制 Prompt
```json
{
    "visual_style": "Loose sketchy hand-drawn black ink outlines with 100% flat solid color fills, zero shading gradients, extreme fisheye lens distortion, aggressive squash-and-stretch, and stark black-and-white sumi-e ink impact frames"
  },
  "characters": {
    "mina": {
      "role": "Protagonist (original Japanese character)",
      "appearance": "18-year-old Japanese girl with messy chin-length bleached-blonde hair, intense eyes with rough hatched ink shadows under her brow, wearing a simple flat mustard-yellow oversized bomber jacket, flat black track shorts, tall white socks, and chunky red-and-white sneakers",
      "initial_weapon": "Plain dented aluminum baseball bat",
      "transformed_state_after_13s": "Yellow jacket snaps open into a wind-whipped flat stark-white and electric-yellow long streetwear coat with jagged flapping hems; aluminum bat stretches and morphs into a bold oversized flat white-and-yellow kinetic bat crackling with rough hand-drawn black-ink lightning bolts (no armor, no gradients, no glossy glow)"
    },
    "jiro": {
      "role": "Rival (original Japanese character)",
      "appearance": "Tall, lanky Japanese rival with messy jet-black hair and round wire glasses, wearing a simple flat slate-violet tracksuit with white side stripes and plain black sneakers",
      "fighting_style": "Bare-handed with flat white boxing ta
```

---

<a id="c04"></a>
## C04 · 屋顶快递跑酷：首尾双帧锁定终点构图的高速跟拍

- **原作者 / 来源**：AI 追光
- **模式与规格**：`Start + End Keyframes (首帧+尾帧)` · `45s` · `21:9` · `#第一视感跑酷` `#首尾帧锁落点`
- **原片播放**：[YouTube 原片直链](https://www.youtube.com/watch?v=tUZyYMFUMx0)

### 导演拆解
- 高速位移戏若不给尾帧，第 35 秒后极易乱跑失控；加上尾帧后，跑酷腾跃的最终落点与收尾构图稳如泰山。

### 完整可复制 Prompt
```text
SCENE CONTEXT
45-second photoreal cinematic parkour sequence across the rooftops of a dense old Asian city at golden hour. A young free runner races to deliver a small box to an old woman in a rooftop garden across the district. Motion is the star: real body weight, momentum, impacts and recoveries, filmed like a high-end action film. Ends warm and quiet.

CHARACTERS
RUNNER: young man about 20, lean athletic build, short messy black hair, charcoal hoodie with sleeves pushed up, black jogger pants, worn grey running shoes, fingerless training gloves, small black backpack with a small cardboard box inside. Focused, light on his feet, breathing hard.
GRANDMA: Chinese woman about 75, grey hair in a bun, floral blouse and cardigan, kind crinkled eyes; she waters plants in a rooftop garden.

VOICES
RUNNER: young man, breathless and warm.
GRANDMA: old woman, soft, gentle, a little teasing.

FIRST FRAME
Matches the start image: the runner crouched on the edge of a concrete rooftop parapet on the left, seen from behind his right shoulder at low angle, looking across the district at sunset; the rooftop garden with the tiny figure of the old woman far away on the right.

END FRAME
Matches the end image: in the rooftop garden at sunset, the runner kneels exhausted with a tired grin beside the opened box; the old woman wearing her new reading glasses smiles and pats his head.

CAMERA
Photoreal action cinematography, ARRI Alexa 35 look, anamorphic lenses, golden-hour backlight with flares. Handheld and gimbal follow shots that move with his body, drone shots for the big jump, ground-level and POV angles. Lenses: 14 mm and 18 mm for vertigo and POV, 24–32 mm for follow shots, 50 mm for the ending two-shot, 85 mm at f/1.8 for close-ups of breath and hands. Fast but readable; a short slow-motion feel only on the big jump.

SHOTS
0:00–0:05 85 mm close-up from the side: he exhales, sweat on his temple, eyes locked on the far rooftop; he tightens the backpack straps. Pull back to 32 mm as he rises.
0:05–0:10 Gimbal follow at his back, 24 mm: he sprints across the roof, vaults over an air-conditioner unit with one hand, runs two steps up a wall and pulls himself onto a higher ledge.
0:10–0:16 Camera low inside the gap between two buildings, looking up at 14 mm: he leaps across the gap directly over the lens, knees tucked, sky and laundry lines behind him; cut to the landing from the side: feet hit, he rolls over one shoulder to absorb the impact and pops back up running.
0:16–0:22 Side tracking shot at speed, 32 mm: he slides down the handrail of an outdoor metal staircase, drops onto a lower roof, ducks under a laundry line; a white sheet billows across the lens in the wind.
0:22–0:28 Low angle at roof level: a flock of pigeons on a ledge explodes into the air as he runs straight through them, wings flashing past the lens in golden backlight.
0:28–0:35 THE BIG JUMP. Wide drone side shot: he sprints along a long rooftop and launches across a whole street, silhouetted against the setting sun, legs cycling in the air. Cut to his POV at 14 mm looking down: the busy street with tiny cars far below. Music cuts out; only wind.
0:35–0:40 85 mm macro on his gloved hands catching the far rooftop railing, knuckles white, shoes scraping the wall; he pulls himself up and over and collapses onto the garden floor among the plant pots, chest heaving. 18 mm wide as the watering can tips over.
0:40–0:45 50 mm two-shot settling exactly into the end frame: he kneels, opens the box and holds it up: a pair of reading glasses. GRANDMA puts them on, laughs and pats his head: 「哎哟，还是你跑得快。」 He grins, out of breath: 「下次……我走楼梯。」

PHYSICS
Real body mechanics: weight transfer, plants and pushes, landing compression, rolls, grip strain, breath. Clothing and backpack react to every move. Pigeons, laundry and dust react naturally. No superhuman floating.

LIGHTING
Golden-hour sun low behind the city, warm backlight and rim light on the runner, long shadows, teal shade on the north sides of buildings, anamorphic flares; the same light from start to end.

AUDIO
City ambience far below: traffic, horns, distant voices; wind on the rooftops. Foley: sneakers slapping concrete, hands slapping ledges, the roll on gravel, the metal rail squeal, the backpack rattling, heavy breathing. Music: a driving electronic percussion score that hits on each vault and landing; it cuts to silence and wind on the big jump; on landing, warm piano takes over to the end. Pigeon wing flutter, sheet flapping. Dialogue in Chinese in their VOICES, only the two final lines. All sound fades out over the last 1.5 seconds.

STYLE AND QUALITY
Photoreal action cinema, natural colour, real skin and fabric, matte not glossy, no CG look. The runner keeps the same face, hair and clothes from first to last frame. Five-finger hands. No text, no readable signs, no logos, no brand marks on clothes or shoes.
```

---

<a id="c05"></a>
## C05 · 斗牛场手持多镜头硬切：Smash Cuts 动感实验

- **原作者 / 来源**：[@gillesguerraz](https://x.com/gillesguerraz/status/2131416055134216523)
- **模式与规格**：`Multishot` · `#极简提示词` `#手持晃动` `#SmashCuts`
- **原片播放**：[X 原帖视频](https://x.com/gillesguerraz/status/2131416055134216523)

### 完整可复制 Prompt
```text
Multishot : man is riding a wild bull, rodeo, fast smash cuts, shaky handheld camera, motion blur, intense action.
```

---

<a id="c06"></a>
## C06 · 大片预告 A：暗黑史诗四种视觉风格无缝合流转场

- **原作者 / 来源**：AI 追光
- **模式与规格**：`Start + End Keyframes` · `45s` · `21:9` · `#跨画风转场` `#电影预告片`
- **原片播放**：[YouTube 原片直链](https://www.youtube.com/watch?v=QFyXw4K0-Ds)

### 完整可复制 Prompt
```text
SCENE CONTEXT
45-second epic movie-trailer opening, dark Hollywood blockbuster style. Story: an AI screenwriter-director writes a script in light, and every line it writes is instantly filmed by a camera; the worlds it writes crash into each other faster and faster until all of them merge into one huge poster moment. Mixed styles in one trailer: photoreal live action, black-and-white ink wash, anime, and 3D CG. Heavy use of diagonal split screens, kinetic typography sliding through the background, real-person smear frames with after-images, and impact frames. Tone: dark, massive, thrilling.

CHARACTERS (each keeps its own style)
GUNSLINGER: photoreal woman about 35, wasteland gunslinger, dusty brown long coat, scarf, bandolier, long brown hair, revolver.
SWORDSMAN: black-and-white ink-wash painted swordsman, topknot, flowing robe, katana-style sword.
IDOL: anime-style neon idol singer, purple twin-tails with pink ribbons, sparkly blue-pink stage outfit, microphone.
SPY: photoreal clumsy spy, lanky man about 45, rubbery face, too-small black tuxedo, crooked bow tie, half-eaten sandwich.
PHOENIX and ICE DRAGON: 3D CG fire phoenix and crystal ice dragon.
FIGHTER: photoreal stunt fighter, muscular man about 30, black tank top, taped hands.
THE SCRIPT and THE CAMERA: a floating screenplay book made of golden light and a vintage film camera on a wooden tripod.

FIRST FRAME
Matches the start image: a dark empty soundstage, a single spotlight, the glowing screenplay book floating beside the vintage film camera, golden dust in the beam.

END FRAME
Matches the end image exactly: the poster freeze: the gunslinger and ink swordsman on the left, the spy front centre with his sandwich, the idol on the right, phoenix and ice dragon in the sky, the script and camera at the top centre, the title GPT-6.3 ASTRA × KLING 4.5 and 会发生什么？ above, diagonal light cracks between the styles, debris frozen in the air.

KINETIC TYPOGRAPHY
Huge bold words slide across the background behind the action like a trailer, each word appearing for about one second, sliding fast left or right, half-transparent, cut by the split-screen lines, often motion-blurred: 「一个写」, 「一个拍」, ONE SCRIPT, EVERY STYLE, 45 SECONDS, IMPACT. Some words are hit by the action and shatter. The words never cover faces.

CAMERA LIFE
Trailer cinematography: crash zooms, whip pans, fast dolly-ins, a 360° orbit, a camera that punches forward through shattering frames; hard cuts on every drum hit. Lenses: 18–24 mm for scale, 35 mm action, 85 mm f/1.8 close-ups, 100 mm macro on the camera lens and the eyes.

SHOTS
0:00–0:04 Slow push-in on the floating script. Its pages flip by themselves; golden light letters fly out of it into the darkness. 100 mm macro: the vintage camera's lens cap snaps open, the red record light turns on. A deep 「咚」 trailer boom; the word 「一个写」 slides across the background.
0:04–0:11 DIAGONAL SPLIT SCREEN: a bright diagonal line slices the frame in two. Left half: the photoreal GUNSLINGER in a desert wind draws her revolver. Right half: the ink-wash SWORDSMAN draws his sword in a splash of ink. They fire and strike at the same instant toward the split line; the muzzle flash and the sword meet at the line. NEGATIVE IMPACT FRAME: colours invert, both become white silhouettes on black with a starburst, held 3 frames. The halves swap sides. 「一个拍」 slides past.
0:11–0:19 PHOTOREAL STUNT FIGHT: in a rain-soaked alley the FIGHTER throws a punch; his arm becomes a SMEAR with 4 fading after-images; a fast spinning kick with after-images trailing. The punch lands: IMPACT FRAME, pure white with black silhouettes and radial crack lines, held 3 frames; snap back: his opponent flies backward through a glass window that explodes into shards toward the lens. ONE SCRIPT slides behind.
0:19–0:27 TRIPLE DIAGONAL SPLIT SCREEN, cutting faster and faster: panel 1, the 3D PHOENIX and ICE DRAGON collide in the sky (red-and-black impact flash); panel 2, the anime IDOL spins and flips her hair on a neon stage (pink-and-white flash); panel 3, the photoreal SPY jumps back from a red laser beam, eyes huge (black-and-white flash). Each panel swap is preceded by a 2-frame impact flash. EVERY STYLE and 45 SECONDS slide behind and shatter.
0:27–0:35 THE MERGE: all the split-screen panels crack and shatter into flying glass shards toward the lens; the camera punches through the shards into one massive street where all the characters charge toward the camera together, each in their own style, every move a SMEAR with after-images; fireworks, coloured powder, ink, fire sparks and ice crystals explode around them. The final punch from the FIGHTER flies straight at the lens.
0:35–0:38 IMPACT FRAME: full-screen black with one huge white slash and a crack across the lens, held still; total silence for one second. IMPACT slides through and shatters.
0:38–0:45 The camera pulls back and settles exactly into the end frame: the poster freeze with the metal title. All flying debris freezes in mid-air. One last massive drum hit. Hold.

PHYSICS
Real weight and momentum in the live-action fight; glass shards, rain, dust, ink, fire, ice and powder all move and fall believably; in the merge everything freezes cleanly into the end frame.

LIGHTING
Dark navy and black world cut by hard spotlights, warm gold backlight bursts, red muzzle and fire light, cold blue ice light, neon pink and purple from the stage; lens flares on the impacts.

AUDIO
Modern blockbuster trailer music: deep sub-bass booms, a rising synth riser, ticking clock and heartbeat drums, orchestral hits on every cut, a massive braaam on the merge; total silence on the 0:35 impact frame; one final huge drum hit on the end frame. SFX: pages flipping, camera shutter clack, revolver shot, sword ring, ink splash, punches, glass explosion, phoenix scream, dragon roar, idol crowd cheer, laser hum, fireworks. No dialogue. All sound fades out over the last 1.5 seconds.

STYLE AND QUALITY
Premium blockbuster trailer, each character in its own style (photoreal, ink wash, anime, 3D CG) and consistent from first appearance to the end frame. Five-finger hands. Only the listed words and the end-frame title as text; no other text, no subtitles, no logos.
```

---

<a id="c07"></a>
## C07 · 大片预告 B：高饱和狂欢节奏与背景空间大字视差

- **原作者 / 来源**：AI 追光
- **模式与规格**：`Start + End Keyframes` · `45s` · `21:9` · `#高快节奏` `#空间排版转场`
- **原片播放**：[YouTube 原片直链](https://www.youtube.com/watch?v=JCjb_Agb7nc)

### 完整可复制 Prompt
```text
SCENE CONTEXT
45-second hype movie-trailer opening, bright, colourful and playful, like a big summer event-film trailer mixed with a music video. Story: an AI screenwriter-director writes a script in light and a camera films every line instantly; the worlds it writes start invading each other's scenes, crossing over in funny and spectacular ways, until everyone ends up in one giant poster moment. Mixed styles in one trailer: photoreal live action, black-and-white ink wash, anime and 3D CG. Heavy use of comic-book style diagonal split panels, big pop kinetic typography sliding through the background, real-person smear frames with after-images, and colourful impact frames. Tone: loud, joyful, energetic, funny.

CHARACTERS (each keeps its own style)
GUNSLINGER: photoreal woman about 35, wasteland gunslinger, dusty brown long coat, scarf, bandolier, long brown hair, revolver.
SWORDSMAN: black-and-white ink-wash painted swordsman, topknot, flowing robe, katana-style sword.
IDOL: anime-style neon idol singer, purple twin-tails with pink ribbons, sparkly blue-pink stage outfit, microphone.
SPY: photoreal clumsy spy, lanky man about 45, rubbery face, too-small black tuxedo, crooked bow tie, half-eaten sandwich.
PHOENIX and ICE DRAGON: 3D CG fire phoenix and crystal ice dragon.
DANCERS: photoreal street dancers, young men and women in bright colourful streetwear.
THE SCRIPT and THE CAMERA: a floating screenplay book made of golden light and a vintage film camera on a wooden tripod.

FIRST FRAME
Matches the start image: a dark empty soundstage, a single spotlight, the glowing screenplay book floating beside the vintage film camera, golden dust in the beam.

END FRAME
Matches the end image exactly: the poster freeze: the gunslinger and ink swordsman on the left, the spy front centre with his sandwich, the idol on the right, phoenix and ice dragon in the sky, the script and camera at the top centre, the title GPT-6.3 ASTRA × KLING 4.5 and 会发生什么？ above, diagonal light cracks between the styles, debris frozen in the air.

KINETIC TYPOGRAPHY
Big chunky colourful pop-art words zoom and slide through the background like a music-video lyric trailer, each for about one second, bouncing in with squash and stretch, outlined, with drop shadows: 「一个写」, 「一个拍」, ACTION!, ALL STYLES, 45 SECONDS, BOOM! Characters run through the words and knock them over; the words never cover faces.

CAMERA LIFE
Energetic music-video camera: whip pans that wipe from one world into another, snap zooms on every beat, a spinning 360° orbit, Dutch tilts, a camera that dives through split-panel borders like doors; cuts land on the beat. Lenses: 18–24 mm wide and close for energy, 35 mm action, 85 mm f/1.8 close-ups for funny reactions.

SHOTS
0:00–0:04 The floating script flips open; instead of quiet light, a burst of confetti-like golden letters explodes out. The vintage camera's red light turns on, the soundstage lights slam on one row after another in rainbow colours. 「一个写」 bounces in; the beat drops.
0:04–0:10 COMIC SPLIT PANELS: the frame breaks into diagonal comic-book panels. In one, the photoreal GUNSLINGER fires; the bullet flies through the panel border into the ink-wash panel, where the SWORDSMAN slices it in half with a SMEAR of ink and after-images. COLOURFUL IMPACT FRAME: hot pink background with yellow silhouettes and a starburst, held 3 frames. 「一个拍」 slides past.
0:10–0:17 PHOTOREAL DANCE-FIGHT: the street DANCERS do a fast breaking routine; a dancer's spinning kick is a SMEAR with 4 fading after-images; a flying freeze into the camera: IMPACT FRAME of cyan background with black silhouettes and radial lines, held 3 frames; coloured powder explodes from their feet on every landing. ACTION! zooms through.
0:17–0:25 CROSSOVER GAGS in fast diagonal split screens, each swap with a 2-frame colourful flash: the 3D PHOENIX flies across a panel border and lands on the anime IDOL's stage, she keeps singing and high-fives its wing; the ICE DRAGON breathes frost into the SPY's panel and freezes his sandwich solid, the SPY stares at it in horror; the ink SWORDSMAN steps into the anime panel and becomes briefly anime-coloured, looks at his hands, surprised. ALL STYLES and 45 SECONDS bounce through and get knocked over.
0:25–0:33 THE PARTY MERGE: all panel borders burst like balloons; everyone lands in one giant festival street at night: fireworks, rainbow powder clouds, confetti, ink splashes, sparks and ice glitter. Everyone charges toward the camera together in their own styles, every move with SMEAR after-images; the IDOL sings into the camera, the GUNSLINGER spins her revolver, the SPY runs in panic with his frozen sandwich.
0:33–0:37 IMPACT FRAME: full-screen bright yellow with all the characters as black silhouettes mid-jump and a huge starburst, held still; then a half-second of total silence. BOOM! slams into the frame and shatters.
0:37–0:45 The camera pulls back and settles exactly into the end frame: the poster freeze with the metal title; confetti and debris freeze in mid-air. One last big beat and a crowd cheer. Hold.

PHYSICS
Real weight in the live-action dancing and fighting; powder, confetti, ink, sparks, frost and fireworks move and fall believably; everything freezes cleanly into the end frame.

LIGHTING
Starts dark, then bright rainbow stage lights, neon pink, cyan and gold; festival fireworks light up the merge; warm gold backlight at the end.

AUDIO
High-energy EDM / big-beat trailer track with a huge drop at 0:04, punchy drums, brass stabs and a crowd chant; a short silence on the 0:33 impact frame, then the final beat and cheer on the end frame. SFX: confetti pop, stage lights slamming on, gunshot, ink slash, dance sneaker squeaks, powder whoosh, phoenix cry, dragon frost breath, ice crack on the sandwich, the spy's gasp, fireworks. No dialogue except the IDOL singing a wordless melody. All sound fades out over the last 1.5 seconds.

STYLE AND QUALITY
Bright premium event-trailer, each character in its own style (photoreal, ink wash, anime, 3D CG) and consistent from first appearance to the end frame. Five-finger hands. Only the listed words and the end-frame title as text; no other text, no subtitles, no logos.
```
