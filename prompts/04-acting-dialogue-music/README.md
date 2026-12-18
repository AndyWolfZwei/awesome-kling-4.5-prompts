> 🌐 **语言切换**: **简体中文 (当前)** | [English](./README.en.md) · [⬅ 返回首页](../../README.md)

# 04 · 微演技、口型对白与原生唱跳图鉴 (Acting, Lip-Sync & Native Music)

**Kling 4.5 Preview** 默认全片同步生成 `44.1 kHz` 立体声音轨（含角色口型同步语音、环境拟音 Foley 与原生歌声）。本目录收录写实文戏对手戏、年代喜剧对白、地下说唱 Beatbox 与动漫偶像原生唱跳案例。

> **口型同步与防乱切黄金法则**：
> 1. 所有需要角色念出的台词必须放在引号内，并明确标注说话人的性别、年龄与情绪音色；
> 2. **防意外切特写陷阱（The Cutaway Trap）**：Blubiu 实测发现，若在说话时间段写了 *"0–1.2s: 用戴手套的手推下发光节流阀"*，Kling 4.5 会自动把它当成分镜切去拍手部特写，导致前半句看不到嘴型！**若要全程锁脸讲完台词，说话窗口内只写面部微表情与视线，省去手部/道具子动作**。

---

## 目录

1. [通用标准模板：不断切锁脸动漫口型对白公式（Blubiu 实测 · 4s）](#tpl-dialogue)
2. [D01 · 修车铺兄弟：45 秒写实电影双人感情对手戏（AI 追光 · 45s）](#d01)
3. [D02 · 1888 伦敦客厅喜剧 `Separate Honeymoons`：JSON 精准台词对手戏（@IamEmily2050 · 45s）](#d02)
4. [D03 · 霓虹舞团：不喂音频，纯提示词歌词驱动动漫女团自唱自跳（AI 追光 · 45s）](#d03)
5. [D04 · 地下涂鸦隧道：45 秒写实街头口技 Beatbox 与高速说唱（@plasm0 · 45s）](#d04)
6. [D05–D07 · 歌词直嵌提示词的 45 秒原生唱段口型实测记录（@miilesus / @ClaraOnAI / @WanderingC76）](#d05-d07)

---

<a id="tpl-dialogue"></a>
## 通用标准模板：不断切锁脸动漫口型对白公式

- **来源**：Blubiu Benchmark (`Spoken dialogue & lip-sync prompting`)
- **关键点**：末尾用显式的 `Audio:` 行锁死说话音色、环境底噪并声明 `no background music`，防止模型自行铺设喧宾夺主的背景乐。

```text
Unbroken face-locked anime dialogue template (4 s)2D cel-shaded Japanese anime medium close-up, crisp ink lineart, expressive eye highlights.
Single unbroken shot locked on the character's upper body and face, no cutaway insert shots, slow subtle camera push-in.
0–1.0s: the pilot glances across the glowing cyan HUD instruments, draws a sharp breath, and turns her gaze directly toward the camera with a determined expression.
1.0–4.0s: speaking clearly with natural anime mouth sync, she says: "All thrusters green. Launching from catapult deck two!"
Audio: clear energetic young female anime voice speaking the exact quoted line in English, subtle cockpit hum underneath, no background music.
```

---

<a id="d01"></a>
## D01 · 修车铺兄弟：45 秒写实电影双人感情对手戏

- **原作者 / 来源**：AI 追光
- **模式与规格**：`Image-to-Video (单首帧)` · `45s` · `21:9` · `#写实电影文戏` `#微表情对手戏` `#ARRI质感`
- **原片播放**：[YouTube 原片直链](https://www.youtube.com/watch?v=WuOeYE48WVE)

![修车铺兄弟首帧](../../assets/cases/zhui_garage_drama.webp)

### 完整可复制 Prompt
```text
SCENE CONTEXT
45-second photoreal cinematic drama, one location, two people. Late at night after their father's funeral, two brothers argue in the old family car-repair workshop. The younger brother wants to sell the workshop; the older brother has spent his life working here. The argument escalates from cold to explosive, then breaks into grief. Real, raw acting with precise micro-expressions; no melodrama, no violence beyond a shove and a thrown wrench into the floor.

CHARACTERS
OLDER BROTHER, DA GANG: Chinese man about 40, broad shoulders, short black hair greying at the temples, stubble, tired red eyes, oil-stained navy work jacket over a grey T-shirt, dirty hands. Proud, wounded, explosive.
YOUNGER BROTHER, XIAO WEI: Chinese man about 32, slimmer, neat short hair, clean-shaven, wrinkled black dress shirt with rolled sleeves and a loosened black tie, a folded sale contract in his hand. Practical, defensive, guilty.

VOICES
DA GANG: man about 40, deep, rough, gravelly, starts quiet and goes to a raw shout, voice cracks at the end.
XIAO WEI: man about 32, tenor, fast, sharp and defensive, rises to a shout, then breaks.

LOCATION MAP
DA GANG stands on the left by the red pickup truck on the lift; XIAO WEI stands on the right near the workbench; the open hood of the truck between them; a bare bulb swinging overhead; the father's framed photo with a white flower on a shelf in the background between them; rain outside the half-open shutter. DA GANG stays screen-left, XIAO WEI screen-right.

FIRST FRAME
Matches the start image: medium-wide two-shot at chest height, the brothers facing each other across the truck hood, DA GANG gripping a wrench, XIAO WEI holding the folded contract, the father's photo soft in the background.

CAMERA
Photoreal cinema, ARRI Alexa 35 look, anamorphic lenses. Handheld camera that grows more agitated as the anger rises, then becomes still for the grief. Classic shot–reverse shot with over-the-shoulder framing that keeps the axis (DA GANG left, XIAO WEI right). Lenses: 40 mm two-shots, 50 mm over-the-shoulder, 85 mm f/1.8 close-ups with very shallow focus, 100 mm macro inserts on hands and the contract, one slow push-in on the photo. Focus racks between the two faces.

SHOTS
0:00–0:04 40 mm two-shot, slow push-in. Silence except rain. XIAO WEI unfolds the contract and places it on the truck fender between them. DA GANG does not look at it; his knuckles whiten on the wrench.
0:04–0:08 50 mm over DA GANG's shoulder onto XIAO WEI, who speaks quickly, avoiding his eyes: 「哥，买家明天就来签字。爸不在了，这铺子留着干什么？」
0:08–0:12 85 mm close-up on DA GANG: a long breath through the nose, nostrils flaring, jaw muscle pulsing, eyes slowly lifting to his brother. Quietly, dangerously: 「你再说一遍。」
0:12–0:17 Reverse 85 mm close-up on XIAO WEI: he swallows, then gets angry, his voice rising: 「我说卖了！你守着这破地方一辈子，有什么用？」 A vein shows on his neck.
0:17–0:21 Handheld, 40 mm, the camera jolting: DA GANG slams the wrench into the concrete floor with a clang, steps around the hood and shoves XIAO WEI back against the workbench; tools rattle and fall; the bulb swings wildly, light and shadow sweeping across both faces.
0:21–0:26 Tight two-shot, faces inches apart, 50 mm handheld: DA GANG shouts, spit flying, eyes wet and red: 「这是爸一辈子的心血！你回来过几次？！」 XIAO WEI shoves back, shouting over him: 「我在外面拼命，不也是为了这个家！」
0:26–0:30 100 mm macro: the contract slides off the fender and falls into a puddle of oil on the floor; the ink of the signature line blurs. Sound drops away.
0:30–0:35 Slow push-in at 85 mm, rack focus from the brothers' blurred shoulders to the father's photo on the shelf with the white flower. Silence, only rain and the creak of the swinging bulb.
0:35–0:40 85 mm close-up on XIAO WEI: his anger collapses; his lips tremble; he looks at the photo, then down; a tear runs down; he whispers, breaking: 「……我只是，不想再看到这里。」
0:40–0:45 40 mm two-shot, still camera. DA GANG's fists slowly open; his face crumples; he pulls his younger brother into a rough hug, one hand on the back of his head; both shoulders shake. The bulb slowly stops swinging. Hold.

PERFORMANCE NOTES
Real, specific micro-expressions: jaw clenching, nostrils flaring, eyelids twitching, lips pressing white, swallowing, a vein rising, eyes reddening and filling, a chin trembling, a breath catching. Anger is shown through the body and face, never cartoonish. The shift from rage to grief is gradual and readable.

PHYSICS
The wrench clangs and bounces on concrete; the shove pushes a body back with weight; tools fall and scatter; the bulb swings on its wire with real pendulum motion and its light sweeps; the contract falls and soaks in oil; tears and sweat on real skin; rain outside.

LIGHTING
One swinging bare tungsten bulb and a flickering fluorescent tube, cold blue rain light from the shutter, hard shadows that move as the bulb swings, warm skin tones against cold surroundings; the same light setup throughout.

AUDIO
No music until 0:30. Room sound: heavy rain on the shutter, the fluorescent tube buzzing, the bulb wire creaking, a dripping tap. SFX: the wrench clanging on concrete, tools crashing, bodies hitting the workbench, heavy breathing. Dialogue in Chinese, raw and close, each brother in his VOICE; only these lines. At 0:30 all sound drops to rain only; at 0:38 a low cello note enters and a quiet piano carries the hug. All sound fades out over the last 1.5 seconds.

STYLE AND QUALITY
Photoreal arthouse cinema, natural desaturated colour, real skin with pores, stubble, sweat and tears, matte not glossy, no beauty filter, no CG look. Both faces, hair and clothes stay identical from first to last frame; the axis is kept. Five-finger hands. No text, no readable writing on the contract, no logos or brand marks on the truck or tools, no subtitles.
```

---

<a id="d02"></a>
## D02 · 1888 伦敦客厅喜剧 `Separate Honeymoons`

- **原作者 / 来源**：[@IamEmily2050](https://x.com/IamEmily2050/status/2132455644225749331)
- **模式与规格**：`45s` · `16:9` · `24fps` · `#年代戏剧` `#英文台词交锋` `#JSON剧本`
- **原片播放**：[X 原帖视频](https://x.com/IamEmily2050/status/2132455644225749331)

### 完整可复制 Prompt
```json
{
     "title": "Separate Honeymoons",
  "format": "45 seconds, 16:9, 24 fps editorial target. Live-action period comedy in English. Two adult women seated opposite one another. Open mid-conversation. No title card.",
  "setting": "London, 1888, fictional aristocratic household. Late afternoon after rain. A shuttered green drawing room, one tall window with ivory muslin, a coal fire out of frame. At the far edge of a small round walnut table, a low fluted silver teapot on folded linen. Two fine white cups of amber tea on matching saucers, teaspoons resting behind the handles. A plate of three untouched lemon cakes. Keep the space between the two faces clear.",
  "cast": {
    "C": {
      "name": "Princess Camille, 20, French, screen left, looks right",
      "face": "Short heart-shaped face, high round cheeks, small rounded chin. Wide-set grey-blue eyes beneath fine curved brows. Honey-coloured lashes. Small upturned nose with a faint spray of freckles. Rosebud upper lip, fuller lower lip. One cheek dimples a fraction before she laughs. The proportions give her a doll-like appearance. Preserve fine translucent hairs at her temples, pores beside her nose and natural colour around the eyelids.",
      "hair_and_dress": "Strawberry-blonde hair in two soft waves swept up into a high coil. Three short curls over the brow. Pearl-tipped gold comb tucked into the
```

---

<a id="d03"></a>
## D03 · 霓虹舞团：纯提示词歌词驱动动漫女团自唱自跳

- **原作者 / 来源**：AI 追光
- **模式与规格**：`Image-to-Video (单首帧)` · `45s` · `21:9` · `#原生唱歌` `#女团唱跳MV` `#舞台灯光`
- **原片播放**：[YouTube 原片直链](https://www.youtube.com/watch?v=ZNdBKi9rBks)

### 导演拆解
- 完全不需要上传外部音乐音频，直接在 Prompt 中写明曲风、BPM 与分段歌词，Kling 4.5 即可原生合成匹配卡点舞蹈与口型的完整女团唱跳视频。

### 完整可复制 Prompt
```text
SCENE CONTEXT
45-second anime idol concert music video, one continuous live performance. An original five-member adult female idol group sings and dances a fast, high-energy song on a huge rotating circular stage in a packed arena at night. The lead singer sings every line live into her headset microphone with clear lip-sync; the four dancers sing the group chants and backing vocals. Bright candy-coloured lights, lasers and strobes flash on every beat. Tone: young, sexy, confident, explosive, fun.

CHARACTERS (all adult women in their early twenties, tall, slim, athletic, very long legs, glamorous concert stage outfits)
RIN, lead singer, centre: long straight silver-white hair with a neon-pink streak, violet eyes, headset microphone, sparkling silver crop top, black mini skirt with a sheer glitter cape, black thigh-high boots.
MAI: black high ponytail, hot-pink sequinned crop top, white hot shorts, black knee-high boots.
KAI: short pink bob, black corset top, pleated mini skirt, pink cropped jacket off the shoulders.
NORA: long wavy dark-blue hair, electric-cyan sequinned crop top and shorts.
YUZU: blonde twin buns, lemon-white crop top and mini skirt, white boots.
Each keeps exactly this look, hair colour and outfit in every shot.

VOICES
RIN: young adult female lead, bright, powerful and confident, clear high belt with a sexy breathy tone on the verses.
GROUP: four young female voices shouting chants together, crisp, energetic, in unison.

LOCATION MAP
A round rotating stage with a glowing LED floor, a giant neon light ring hanging above, laser rigs and moving spotlights on trusses, pyro sparkler fountains on the stage edge, a sea of glowing light sticks in the crowd all around. RIN always centre, MAI and KAI on her left, NORA and YUZU on her right.

FIRST FRAME
Matches the start image: low angle from the stage floor, ultra-wide, RIN centre pointing at the camera, the four dancers in a V behind her kicking one leg high, confetti and lasers.

SONG (the characters sing this, generated live in the same take)
Style: Japanese anime opening theme, high-energy J-pop dance, 150 BPM, punchy four-on-the-floor kick, slap bass, bright synth stabs, funky guitar, brass hits, big drop, polished concert mix with crowd cheering.
0:00–0:04 Intro: synth riser, claps. GROUP shouts: "Hey! Hey! Ready? Go!"
0:04–0:14 Verse, RIN sings in Chinese: 「霓虹点亮 午夜的街 / 高跟踩碎 所有的规则 / 眼神一扫 全场安静 / 下一秒钟 节拍爆裂」
0:14–0:20 Pre-chorus, RIN: 「一 二 三 四 跟上我」 GROUP answers: 「跟上我！」 RIN: 「心跳加速 别停下」 GROUP: 「别停下！」
0:20–0:34 Chorus, RIN with full GROUP, powerful: 「Step it up 霓虹舞团 / 转身甩出 一道闪电 / Step it up 整座城市 / 跟着我们 一起旋转」
0:34–0:42 Dance break: brass hits, GROUP chant: "Hey! Hey! Ho!"
0:42–0:45 Final hit, all five shout: "NEON STEP!" then the crowd roars.

SHOTS (fast concert editing, every cut on the beat)
0:00–0:04 Low angle, ultra-wide, continuing from the first frame. The stage starts rotating; lasers fan out; RIN flips her hair and points at the lens; sparkler fountains erupt on the beat.
0:04–0:08 Close-up of RIN singing into the headset mic, camera orbiting fast around her face, strobe light flashing on each word, a wink to camera.
0:08–0:11 Wide from the crowd, light sticks in the blurred foreground: all five hit a sharp synchronized move, hips sway, long legs step in perfect unison.
0:11–0:14 Low tracking shot along the LED floor: boots stamping on the beat, the floor lighting up under every step.
0:14–0:17 Medium shot: RIN counts 「一 二 三 四」 on her fingers; each dancer pops into frame one by one on each count, shouting back.
0:17–0:20 Overhead top-down: the five form a flower shape on the spinning stage, arms opening like petals, the LED floor rippling in rainbow colours.
0:20–0:24 THE DROP: crash zoom in, a white strobe flash, confetti cannons blast; the group jumps and lands in a power pose, hair and capes flying.
0:24–0:28 Fast 360° orbit around the whole group dancing the chorus choreography: body rolls, sharp arm hits, kicks, turns, RIN singing at the centre.
0:28–0:31 Quick close-ups cut on each beat: MAI's ponytail whipping; KAI's smirk; NORA spinning; YUZU winking and making a heart with her hands.
0:31–0:34 Wide crane shot rising above the arena: the stage spinning like a glowing disc, the crowd jumping, lasers sweeping.
0:34–0:38 Dance break, low angle: a synchronized group turn, then a line of high kicks with long legs in a perfect wave from left to right; sparklers fire on each kick.
0:38–0:42 RIN steps forward alone into a single spotlight, a slow-motion-feel hair flip with sparkles, then the four dancers slide in around her on their knees.
0:42–0:45 Final pose: all five strike a powerful ending pose and shout "NEON STEP!"; every light flashes white at once, confetti fills the frame, the crowd roars, then the lights snap to black.

LIGHTING
Very bright, vivid, saturated candy colours: hot pink, electric cyan, lemon yellow, violet and lime lasers; strobes and moving spotlights flashing in time with the beat; the LED floor changing colour on every bar; strong neon rim light on every dancer; bloom and lens flare.

STYLE
High-budget Japanese anime idol concert music video, clean sharp line art, glossy cel shading with neon rim light, smooth sakuga-quality dance animation on ones for the big moves, flying hair and capes, sparkling particles, confetti. Choreography sharp, synchronized and confident, every move landing on the 150 BPM beat.

QUALITY AND CONSTRAINTS
Stable faces, hair and outfits from first frame to last, five-finger hands, long legs drawn with correct proportions, clear lip-sync on every sung line. Tasteful glamorous stage outfits, no nudity. No text, no subtitles, no lyrics on screen, no logos, no signs with words. All sound fades out over the last 1 second.
```

---

<a id="d04"></a>
## D04 · 地下涂鸦隧道：45 秒写实街头口技 Beatbox 与高速说唱

- **原作者 / 来源**：[@plasm0](https://x.com/plasm0/status/2132137848446804431)
- **模式与规格**：`45s` · `16:9` · `#Beatbox` `#街头说唱` `#极限唇齿同步`
- **原片播放**：[X 原帖视频](https://x.com/plasm0/status/2132137848446804431)

### 完整可复制 Prompt
```text
Raw, photorealistic underground street-performance footage in a graffiti-covered concrete pedestrian underpass, filmed like a real handheld music video on Sony FX3 cameras with fisheye and wide lenses. Available practical light only: tall LED tube lights on stands in cool white and pale blue, with a few red ones, and haze rolling along the floor. Aggressive handheld energy, snap-zooms, whip pans and camera shake that hits on the beat. Real-time speed with no slow motion and no polished CGI look. Two young Korean performers in their mid-20s: BEATBOXER, in a black bucket hat, oversized black t-shirt and heavy silver Cuban link chain; and RAPPER, with bleached white-blond messy hair and an open black-and-white track jacket over a bare chest with a thin silver chain. Their mouths, cheeks, throats and breathing must sync exactly to every sound. The music is performed entirely by the beatboxer's mouth, with no backing track. The tempo is 170 BPM drum and bass.
0–7s: An extreme fisheye close-up on the beatboxer's face. He launches into a fast, technical drum-and-bass beatbox pattern: deep throat bass, sharp inward K snares and crisp hi-hat
```

---

<a id="d05-d07"></a>
## D05–D07 · 歌词直嵌提示词的 45 秒原生唱段口型实测记录

社区创作者在 `Image-to-Video` 模式下验证的高成功率音乐 MV 组合栈（Midjourney 首帧 + GPT-6.3 Astra 含歌词分镜脚本 + Kling 4.5 45s 原生演唱）：

| 编号 | 创作者 | 时长 | 核心工作流配方与原帖链接 |
| :--- | :--- | :---: | :--- |
| **D05** | `@miilesus` | `45s` | `Midjourney V9 首帧` + `Prompt 内直接写入完整歌词段落` → Kling 4.5 原生高贴合度唱歌口型（收编自 APIModels I2V 实测档案） |
| **D06** | `@ClaraOnAI` | `45s` | 同配方跨角色声线与歌唱呼吸感验证（45s 单次直出，无需后期对口型插件） |
| **D07** | `@WanderingC76` | `45s` | 长句歌词换气与镜头推拉同步实测 |

> **进阶中文多角色配音秒表控制**：关于中文急吼（`≤ 4.0 字/秒`）、哽咽慢叙（`2.9–3.7 字/秒`）、濒死漏气（`1.45 字/秒`）及“严禁给拟声词加双引号”的完整量化公式，请阅读 [`docs/02-audio-visual-1to1-timeline.md`](../../docs/02-audio-visual-1to1-timeline.md)。
