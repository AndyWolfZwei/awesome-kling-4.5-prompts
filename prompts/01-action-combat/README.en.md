> 🌐 **Language**: [简体中文](./README.md) | **English (Current)** · [⬅ Back to Home](../../README.en.md)

# 01 · Action & High-Density Sakuga Combat Prompts

Verified **Kling 4.5 Preview** prompts for melee weapon clashes, multi-fighter brawls, 2D anime sakuga impact frames, and manga-panel-to-fight workflows.

> **Core Principle**: Vague hype words (*"epic intense fast anime fight"*) break within 2 seconds into disconnected face close-ups. Winning combat prompts anchor **`screen-left` / `screen-right` positions + timed anatomical beats (Wind-up → Dash & Clash → Impact/Smear Counter → Sliding Recovery) + one explicit camera verb per beat**.

---

## Contents

1. [Universal Template: 4-Beat Anime Sakuga Fight Formula (Blubiu Benchmark)](#tpl-4beat)
2. [A01 · 6-Fighter Wuxia Inn Brawl: Locking 6 Characters in Frame 0 (AI追光 · 45s)](#a01)
3. [A02 · Rust-Town Western Duel Escalating into Superpower Clash (AI追光 · 45s)](#a02)
4. [A03 · Rainy Stone-Bridge Wuxia Deathmatch (@zhouluobo · 30s)](#a03)
5. [A04 · Twilight Exorcist Kunoichi: 18 High-Speed Cuts in 45s (@towya_aillust · 45s)](#a04)
6. [A05 · Shrine Maiden vs. Demon: JSON-Structured 2D Theatrical Anime (@IamEmily2050 · 45s)](#a05)
7. [A06 · Pitch-Dark Wet Washroom Hand-to-Hand Sakuga (@axultan)](#a06)
8. [A07 · Street Swordswoman Form Practice (@aiIgnatius · 30s)](#a07)
9. [A08 · City Rooftop Dialogue into Superpower Clash (@jerrod_lew · 33s)](#a08)
10. [A09–A17 · Manga Panel to 2D Theatrical Fight: 4 Start+End Pairs × Dual Pacing + Single-Take Chase (The Workflow Lab · 9 Prompts)](#a09-a17)

---

<a id="tpl-4beat"></a>
## Universal Template: 4-Beat Anime Sakuga Fight Formula

- **Source**: Blubiu Benchmark (Same-First-Frame Test)
- **Specs**: `Image-to-Video (Single First Frame)` · `5s` · `16:9` · `24fps`
- **Comparison Videos**: [Vague Adjective Failure](https://blubiu.ai/examples/kling45-anime/duel-vague-480p.mp4) | [4-Beat Formula 1080p Output](https://blubiu.ai/examples/kling45-anime/duel-1080p.mp4)

![Vague vs 4-Beat Formula](../../assets/cases/blubiu_4beat_vs_vague.webp)

```text
Copy-paste 4-beat sakuga fight template (Image-to-Video, 5 s)2D cel-shaded Japanese TV anime sakuga, crisp hand-drawn ink lineart, dynamic impact frames, 24fps anime timing.
Continuous single-take wide side-view camera, no jump cuts, keep the silver-haired swordsman strictly on the left and the crimson-haired lancer strictly on the right.
0–1.2s (Beat 1 - Wind-up): the left swordsman lowers his center of gravity on the wet roof tiles as cyan lightning arcs along his katana; the right lancer spins her amber twin-blade spear into a horizontal thrust stance.
1.2–2.5s (Beat 2 - Strike): both fighters dash inward across rain puddles, kicking up water spray.
2.5–3.8s (Beat 3 - Contact Impact): high-contrast anime impact flash at center frame as cyan katana clashes hard against the amber spear shaft, shockwave ring pushing rain outward; the swordsman ducks low under her follow-up horizontal amber spear sweep.
3.8–5s (Beat 4 - Recovery): both slide back two steps across the wet tiles into balanced guard stances, chests heaving.
Audio: heavy rainstorm on ceramic tiles, sharp metallic sword-on-spear clang, electric crackle, boot slide in water, no speech, no background music.Swap the character descriptions, weapon colors and environment foley to match your own keyframe; keep the 4 time windows and screen-side lock intact.
```

---

<a id="a01"></a>
## A01 · 6-Fighter Wuxia Inn Brawl: Locking 6 Characters in Frame 0

- **Creator**: AI追光 (GPT-6.3 Astra + Kling 4.5) · `45s` · `21:9` · `#2D-Wuxia` `#6-Fighter-Brawl` `#Impact-Frames`
- **Video**: [Watch on YouTube](https://www.youtube.com/watch?v=eRVX4CozH4A)

![6-Fighter Inn Start Frame](../../assets/cases/zhui_inn_6fighters.webp)

### Why It Works
- When driving a multi-person brawl from a single first frame, **all 6 fighters must already be drawn inside Frame 0** with distinct positions so nobody vanishes or duplicates mid-fight.

```text
SCENE CONTEXT
45-second premium hand-drawn 2D wuxia action anime: one calm white-robed swordsman versus three black-clad assassins inside a two-storey wooden inn at night. A dazzling, intricately choreographed fight that uses every piece of the room: tables, benches, pillars, lanterns, the balcony railing, wine jars, chopsticks and a stack of bowls. Running gag: the waiter weaves through the chaos without breaking a single bowl, and the innkeeper keeps popping up to count the damage on his abacus. Tone: cool, explosive, playful.

CHARACTERS (six people; each keeps exactly this look and stays recognisable)
SWORDSMAN: young man about 25, white robe with grey sash, long black hair in a high ponytail with a white ribbon, calm half-closed eyes; a long straight sword. Moves like flowing water, never hurries, barely spills his wine.
ASSASSIN A (from the roof), ASSASSIN B (from the window), ASSASSIN C (from the door): three men in tight black outfits and black face masks showing only their eyes, each with a curved blade. A is the biggest, B is the fastest, C fights with two blades.
WAITER: skinny young man, grey cap, white towel on his shoulder, carrying a tall stack of ten bowls.
INNKEEPER: round bald middle-aged man, thin moustache, brown robe and apron, behind the counter with an abacus.

VOICES
SWORDSMAN: young man, low, calm, lazy, almost bored.
INNKEEPER: high-pitched, panicky, whiny middle-aged man.
WAITER: nervous squeaky young man.
ASSASSINS: grunts and battle cries only.

LOCATION MAP
Swordsman's table in the centre; the window on the left; the front door on the far right; the counter with the innkeeper at the right edge; the second-floor balcony gallery runs around the top of the hall; red lanterns hang from the beams; wine jars along the left wall. The swordsman starts centre, the innkeeper always stays behind the counter on the right.

FIRST FRAME
Matches the start image: wide low angle at table height; the swordsman seated centre-left drinking with eyes closed, sword on the table; ASSASSIN A crashing through the roof above, ASSASSIN B through the left window, ASSASSIN C kicking in the right door; the waiter frozen in the foreground with his bowl stack; the innkeeper sweating behind the counter.

CAMERA LIFE
A living camera inside the choreography like a top action director: fast orbits, whip pans that follow each blade, crash zooms, low angles from the floor, overhead shots from the balcony, a one-take tracking move through the fight, debris and wine splashing the lens, the frame jolting on every hit. Lenses: 18–24 mm wide for geography, 35 mm for the fight, 85 mm f/1.8 close-ups on eyes, hands and blades, 100 mm macro inserts. Impact frames are the only moments the camera holds perfectly still.

SHOTS
0:00–0:03 Continuing from the first frame: all three assassins strike at the same instant from three sides. The swordsman, eyes still closed, tilts his head back to sip his wine; three blades miss him by a hair, one slicing the cup in half while the wine stays in the air.
0:03–0:06 85 mm close-up: his eyes open. He catches the falling wine back into the half cup and says: 「酒还没喝完。」
0:06–0:10 He kicks the table up: it spins into the air between them; his sword draws from the sheath on the table as a white SMEAR arc; the table is sliced into four pieces that fly at the three assassins. IMPACT FRAME: pure white screen with a black X slash and four black silhouettes, held still.
0:10–0:16 One continuous tracking shot orbiting through the fight, every move a SMEAR with 3 to 5 fading after-images: he blocks B's lightning stabs with the flat of his sword; spins and sweeps C's legs with a bench; uses a pillar as a pivot to swing around and kick A in the chest. Through it all the WAITER weaves between them with his stack of bowls, ducking a blade, stepping over a falling body, spinning past a kick; not one bowl falls.
0:16–0:19 Overhead shot from the balcony: A throws a heavy wine jar; the swordsman slices it in half mid-air; wine explodes outward in a perfect ring; the two halves land neatly on either side of the waiter, who freezes, then keeps walking.
0:19–0:21 Insert: the INNKEEPER pops up behind the counter, clicks his abacus beads fast, sees the damage, and wails: 「我的桌子！」 Then ducks down.
0:21–0:27 Vertical fight: B runs up a pillar and leaps at him from the balcony; the swordsman runs up the opposite pillar; they clash in mid-air crossing the hall in a spiral, their blades sparking along the balcony railing, lanterns cut loose and falling around them like red comets; he lands on the railing, B lands below; C attacks with two blades along the railing; rapid exchange on the narrow rail, the camera tracking alongside at 35 mm.
0:27–0:30 IMPACT FRAME: black screen with a single white crescent slash; then the whole balcony railing splits along its length and C drops through it onto a table, which collapses.
0:30–0:36 All three assassins attack together from three directions. The swordsman spins in place: his sword becomes a full white circle of light, a SMEAR ring with afterimages; chopsticks from a table fly up and he flicks them with his blade: three chopsticks pin the three assassins' sleeves to a pillar, a table and the door frame. Lanterns swing; camera crash-zooms on each pinned assassin.
0:36–0:39 IMPACT FRAME: pure white with three black silhouettes frozen in mid-struggle and the swordsman's silhouette in the centre sheathing his sword; held still; total silence; then the click of the sword sliding home.
0:39–0:42 Wide: the waiter arrives at the swordsman's table and places the tall stack of ten unbroken bowls on it, proud; the swordsman sets a coin on top.
0:42–0:45 Insert: the innkeeper pops up, sees the coin, sees the destroyed inn, his eyes pop out and his jaw drops; he faints backwards behind the counter. The swordsman sits back down and pours another cup of wine.

PHYSICS
Real weight and momentum: kicks push bodies back, tables flip and splinter, wine splashes and drips, lanterns swing and fall, paper and wood debris float and settle, the bowl stack wobbles but never falls. Damage stays: sliced table, cut lanterns, split railing, collapsed table, pinned sleeves.

LIGHTING
Warm red lantern light, deep amber shadows, moonlight blue from the broken roof and window; light swings as the lanterns swing; falling lanterns streak red light.

AUDIO
Music: fast traditional Chinese percussion with pipa and dizi, a heavy drum accent on every hit, a playful pizzicato motif for the waiter and the innkeeper; total silence on each impact frame; a guqin note at the end. SFX: roof tiles crashing, paper window tearing, door bursting, steel ringing and sliding, whooshes of smear strokes, wood splintering, the wine jar shattering, wine splashing, lanterns crashing, chopsticks thunking into wood, abacus beads clacking, bowls clinking, the sword clicking into its sheath, the innkeeper's thud as he faints. Dialogue in Chinese in their VOICES: SWORDSMAN 「酒还没喝完。」; INNKEEPER 「我的桌子！」. All sound fades out over the last 1.5 seconds.

STYLE
Premium hand-drawn 2D wuxia action anime, forceful clean line art, rich cel shading with painted gradients, painterly warm backgrounds. Fight animation packed with SMEAR FRAMES and 3 to 5 fading AFTER-IMAGES on every fast move; at least four IMPACT FRAMES (full-screen white or black flashes, silhouettes, slash lines), each held 2 to 4 frames; key hits on ones, the rest on twos. Gag reactions for the innkeeper drawn in exaggerated comedy style.

QUALITY AND CONSTRAINTS
All six characters keep their faces, hair, outfits and roles from first to last frame; never more than these six people; five-finger hands; every strike readable; no blood. No text, no characters on lanterns or signs, no calligraphy, no subtitles, no logos.
```

---

<a id="a02"></a>
## A02 · Rust-Town Western Duel Escalating into Superpower Clash

- **Creator**: AI追光 · `45s` · `#2D-Anime` `#Gunfight` `#Superpower` · [Watch on YouTube](https://www.youtube.com/watch?v=qEHBIcYyE5g)

![Rust-Town Start Frame](../../assets/cases/zhui_rust_v2.webp)

```text
SCENE CONTEXT
45-second hand-drawn 2D anime western duel that escalates into a brutal close-quarters fight on the main street of a post-apocalyptic scrap town at high noon. Exactly two fighters: GREY CROW and TUSK. Three gang members only watch from the saloon doorway. Tone: tense, heavy, explosive, one dry joke.

CHARACTERS
GREY CROW: woman about 30, slim, short messy black hair, aviator goggles on her forehead, scar on her left cheek, amber eyes, long tattered brown duster coat, scarf, worn brown boots, heavy revolver at the hip. LEFT ARM: copper-and-brass mechanical prosthetic with pistons that glows orange at the joints when hit.
TUSK: 2.2 m raider boss, bald with burn scars, glowing red monocle over his left eye, spiked rusted shoulder armour, bandoliers. RIGHT ARM: a huge rusty chainsaw spitting sparks and blue smoke.

VOICES
GREY CROW: woman about 30, low, chest resonance, cool and dry, slow and quiet, slight rasp.
TUSK: man about 45, very deep, gravelly, booming, mocking, drags out the last word, laughs between words.

LOCATION MAP
Dusty main street between rusted aircraft-fuselage shacks. Screen-left: rain barrels, a hitching rail, a shack with a tin awning. Screen-right: the saloon with swinging doors and three gang members. Centre background: a rusty fuel-tank water tower. Two suns, amber sky. GREY CROW always on the left of frame, TUSK always on the right.

FIRST FRAME
Matches the start image: ground level, 16 mm, horizon tilted 12°. GREY CROW left third pulling her revolver, coat whipping; TUSK lunging on the right third, chainsaw revving at camera; tumbleweed blurred in the foreground.

CAMERA LIFE
A living handheld operator inside the fight: shake in every fight shot, a hard jolt on every impact, whip pans that overshoot, crash zooms, dust and sparks hitting the lens. Impact frames are the only moments it holds perfectly still.

SHOTS
0:00–0:03 Ground level 16 mm. The tumbleweed rolls into the lens and clears. TUSK revs twice, sparks bounce off the lens. Slow push-in.
0:03–0:06 Locked 85 mm split screen: her eye narrowing, a sweat drop past the scar; his monocle whirring, lip curling into a sneer.
0:06–0:08 Macro on her hand; she draws in one orange smear frame.
0:08–0:10 Over TUSK's shoulder, chainsaw blurred in the foreground. Three muzzle flashes; he blocks with the blade, bullets spark off; whip pan with the ricochets as they punch holes in the water tower and water jets out. Low angle on him: 「就这？」
0:10–0:13 Camera rushing backward in front of TUSK charging at the lens; hard cut to the reverse, GREY CROW sprinting at the lens, coat flying.
0:13–0:15 Top-down overhead on the collision: the chainsaw comes down on her mechanical forearm. IMPACT FRAME: two frames of solid red, black silhouettes, a white starburst; a ring shockwave blows the dust outward. Frame shakes, sparks shower into the lens.
0:15–0:18 Camera squeezed between them at 24 mm, spinning with each exchange: her hook to his ribs; his head-butt; her knee to his stomach; his elbow whooshes past the lens as she ducks; her mechanical fist cracks his monocle in a glass-splinter close-up.
0:18–0:20 Crash zoom, dutch angle: ink-black spit flies, his shock turns into a booming laugh.
0:20–0:23 Ground level down the street, 16 mm. He hurls her; she flies at the lens as a smear, lands on her back and SLIDES boots-first straight at camera, stopping inches away; behind her barrels explode into planks and water, a porch post snaps and a tin awning collapses.
0:23–0:25 Camera on the ground beside her face, water drops on the lens. Mechanical arm sparking. Her eyes snap open: 「这件外套……是新买的。」
0:25–0:28 Whip pan, very low. He charges; the red-hot blade sweeps RIGHT ACROSS THE LENS as a blurred streak and slices a hitching post and a tin sign in half.
0:28–0:31 Fast 180° orbit as she rises and flings her duster; it covers the lens like a curtain, then wraps his head and is shredded into strips.
0:31–0:34 Five micro-shots: worm's-eye as she slides between his legs over camera; his chainsaw carves open a corrugated shack wall in a fountain of sparks; she leaps off the rail, silhouetted against the suns; her knee hits the back of his head; he staggers into the water jet and the hot blade bursts into a steam cloud that rolls over the lens.
0:34–0:36 Inside the steam, silhouettes only, slow push-in; the red monocle searches.
0:36–0:38 Over his shoulder: her silhouette behind him; she draws with the mechanical hand; the barrel turns to the lens.
0:38–0:40 IMPACT FRAME: pure white, two black silhouettes, held still. Cut: the chainsaw engine shatters, the blade spins at camera and whizzes past the lens, then thuds into the saloon door frame between the three gang members, a hinge flying off.
0:40–0:43 Low wide, steam clearing, slow crane up: TUSK on one knee staring at his stump, GREY CROW standing over him, revolver smoking, no coat; the wrecked street behind them.
0:43–0:45 Locked close-up: the corner of her mouth lifts: 「下一个。」 Wide: the gang raise their hands; the tumbleweed rolls back.

PHYSICS
Real weight: the chainsaw drags his body, boots dig grooves, every hit throws a ring of dust. Damage accumulates and stays: cracked monocle, smashed barrels, collapsed awning, cut post, peeled wall, leaking water tower, missing coat, snapped blade.

LIGHTING
Harsh white noon from two suns, short hard shadows, amber sky, heat haze; sparks add orange-red on faces; inside the steam only the monocle and the orange joints glow.

AUDIO
Theatrical sound design, every effect synced to its frame, deep sub-bass on impacts. Music: lonely harmonica and twangy guitar in the standoff; silence on the draw; from 0:10 driving western rock with heavy toms, every hit on a drum beat; silence 0:34–0:38; one huge guitar chord at 0:38; soft harmonica to close. SFX: desert wind and rattling tin, idling and screaming two-stroke chainsaw, gunshots with long desert echo, ricochet pings, bullets clanging through the tank and water hissing, chain screeching on metal, distinct punches, head-butt crack, grunts, barrels splintering and water splashing, tin awning crashing, steam blasting, the spinning blade whirring and thunking into wood, the engine coughing dead. Only three Chinese lines, each in the character's VOICE. All sound fades out over the last 1.5 seconds.

STYLE
Hand-drawn 2D anime action film: clean confident line art, two-tone cel shading, painted backgrounds with depth, bold smear frames, after-images, speed lines, hand-drawn dust, sparks and debris. Animated on twos, key hits on ones. Impact frames as full-screen colour floods with black silhouettes. Rust orange, sand yellow, burnt umber, neon-red accents.

QUALITY AND CONSTRAINTS
Crisp lines, stable faces, hair, outfits and mechanical arm from first to last frame, five-finger hands, consistent screen direction, every hit readable. Every frame asymmetric with a blurred foreground object for depth. Blood and spit are glossy ink-black. Signs show only abstract colour blocks. Hard cuts unless a move is continuous.
```

---

<a id="a03"></a>
## A03 · Rainy Stone-Bridge Wuxia Deathmatch

- **Creator**: [@zhouluobo](https://x.com/zhouluobo/status/2132689606764003782) · `30s` · `16:9` · `#Live-Action-Wuxia` `#Slow-Fast-Ramping` · [Watch on X](https://x.com/zhouluobo/status/2132689606764003782)

```text
30秒，中国古代写实武侠动作电影，双人近身生死对决，真实物理规律，极具爆发力与压迫感的动作设计，强烈的快慢镜头交替。

暴雨之夜，一座横跨深山峡谷的古老石桥，桥面布满积水，两侧是斑驳的石栏和摇曳的灯笼，远处群山隐没在雨雾中，偶尔闪电划破夜空。一名身穿灰白色粗布长衫的青年，与一名身穿黑色劲装的壮年男子，在雨中展开激烈的徒手搏斗。

开场直接进入白热化的近身交锋。两人动作迅猛，攻防密集，贴身缠斗、连续进攻、惊险闪避、摔打与反击自然衔接，双方不断争夺主动权。白衣男子灵活敏捷，黑衣男子沉稳刚猛，两种截然不同的动作风格激烈碰撞。每一次身体接触都有真实的重量、惯性和受力反馈，拳脚带起衣袖上的雨水，鞋底在湿滑的石板上摩擦打滑，身体猛烈撞上石栏，发出沉重的闷响。

连续数秒令人窒息的高速交锋之后，画面在最惊险的瞬间骤然切入极致慢动作。镜头贴近人物面部，捕捉擦着脸颊掠过的拳锋、瞬间绷紧的肌肉、被甩向空中的水珠、随身体惯性飞扬的湿发，以及眼神中一闪而过的惊愕。周围声音骤然抽离，只剩低沉的心跳。

下一瞬，画面毫无预兆地恢复全速，沉重的撞击声突然炸响，两人再次陷入更加凶猛的近身缠斗。

战斗逐渐失控，双方从桥中央一路打到石栏旁，身体不断碰撞、失衡、跌倒、翻滚，又挣扎着迅速起身继续交锋。利用湿滑桥面、石栏、木制灯架等真实环境自然展开动作。衣衫逐渐凌乱，呼吸愈发急促，体力明显消耗，动作开始带有疲惫与孤注一掷的狠劲。

战斗后半段节奏进一步加快，多次穿插短促的高速摄影慢镜头。每当碰撞即将发生，时间突然放缓，清晰展现身体姿态、衣料形变和飞溅的雨水，随后瞬间恢复真实速度，让冲击力完整释放。快慢反差强烈，节奏变化出人意料。

最后一次激烈交锋，两人同时失去平衡，重重摔在满是积水的石桥上，水花猛烈溅起。镜头缓缓拉远，两人相隔数米，浑身湿透，艰难撑起身体，死死盯着对方，胸膛剧烈起伏。暴雨依旧，远处传来沉闷的雷声，胜负未分。

采用高水准真人动作电影摄影，贴身手持跟拍、低机位追踪、快速甩镜、动态环绕、极近特写与高速摄影灵活结合。强调拳拳到肉的打击感、真实的身体重量、动作惯性、疼痛反馈和体力消耗。音效突出拳脚碰撞、衣料摩擦、鞋底踏水、急促喘息与暴雨声。

具体招式、动作组合、攻防转换、环境互动及运镜方式由模型自由发挥，鼓励设计富有创意、惊险且连贯的动作场面。

严格遵循现实人体运动能力与物理规律。无玄幻特效、无内力外放、无飞天轻功、无超自然位移、无夸张环境破坏、无明显威亚感、无舞蹈式套招。全程无对白、无字幕。
```

---

<a id="a04"></a>
## A04 · Twilight Exorcist Kunoichi: 18 High-Speed Cuts in 45s

- **Creator**: [@towya_aillust](https://x.com/towya_aillust/status/2131720079981310390) · `45s` · `16:9` · `#18-Fast-Cuts` `#Ninja-Action` · [Watch on X](https://x.com/towya_aillust/status/2131720079981310390)

```text
プロンプトはこちら

---

Title: 宵闇の祓い忍 (Twilight Exorcist Kunoichi)
 
45-second high-speed martial arts action sequence, semi-realistic anime (2.5D), 24fps, 16:9. Highly detailed painterly 3D backgrounds, anime-styled characters with fine lines and smooth shading. Muted teal night sky against warm amber city light, strong rim light.
Pacing: relentless, fast-cut, 18 cuts, hard cuts and match-on-action, 3-5 strikes per combat cut, no pauses between exchanges, real-time speed with only two very brief speed ramps, smear frames and motion blur, camera shake on every impact. No subtitles, no on-screen text, no blood or gore.
 
Start frame: use <image1> exactly as the opening composition, character design and lighting.
Heroine: adult female kunoichi, tied black hair with loose strands, sharp amber eyes, black face mask, black high-neck combat suit with mesh sleeves, utility belt with dark red straps, th
```

---

<a id="a05"></a>
## A05 · Shrine Maiden vs. Demon: JSON-Structured 2D Theatrical Anime

- **Creator**: [@IamEmily2050](https://x.com/IamEmily2050/status/2132223767879569417) · `45s` · `16:9` · `#JSON-Prompt` `#2D-Theatrical` · [Watch on X](https://x.com/IamEmily2050/status/2132223767879569417)

```json
{
  "meta": {
    "format": "Theatrical high-budget 2D Japanese anime film sequence",
    "duration_seconds": 45,
    "aspect_ratio": "16:9",
    "fps": 24,
    "visual_style": "Crisp hand-drawn 2D character animation with clean cel shading over rich painted 3D-perspective Japanese temple architecture and subtle 35mm film grain",
    "language": "Japanese"
  },
  "hero": {
    "hotaru": {
      "role": "Protagonist (original Japanese character)",
      "appearance": "18-year-old Japanese female shrine-blade apprentice with messy chin-length jet-black hair, sharp dark-amber eyes, a smudge of ash, and a thin cut across her cheekbone",
      "initial_state": "Torn dark-indigo linen haori and mud-stained white battle hakama, clutching the snapped cedar shaft of a broken naginata",
      "transformed_state_after_15s": "Sleek, solid white-lacquered and brushed-gold Japanese samurai shoulder and chest armor plates (sode and do) over her indigo tunic, a long crimson-and-white cloth sash snapping in the wind, wielding a single slender forged-steel naginata coiled with tight ribbons of white wind and pale-gold sparks"
    },
    "kurogane": {
      "role": "Antagonist (original Japanese character)",
      "appearance": "Towering, gaunt Japanese armored demon-general in charred black lacquered o-yoro
```

---

<a id="a06"></a>
## A06 · Pitch-Dark Wet Washroom Hand-to-Hand Sakuga

- **Creator**: [@axultan](https://x.com/axultan/status/2132281720565338219) · `16:9` · `#Hand-to-Hand` `#Motion-Smears` · [Watch on X](https://x.com/axultan/status/2132281720565338219)

```text
2D Japanese TV anime sakuga hand-to-hand fight scene in 16:9 with clean thin black outlines, flat cel shading, fluid motion smears, and crisp impact frames. Opens on a slightly elevated wide standoff (
@Image1
) inside a pitch-dark wet washroom divided by black vertical stall…
— Axultan (@axultan)
December 14, 2026
```

---

<a id="a07"></a>
## A07 · Street Swordswoman Form Practice

- **Creator**: [@aiIgnatius](https://x.com/aiIgnatius/status/2131774813974696376) · `30s` · `16:9` · `#Swordplay` · [Watch on X](https://x.com/aiIgnatius/status/2131774813974696376)

```text
Cinematic 30-second sequence of a woman practising her sword skills in the middle of an empty suburban street intersection at dusk. She has freckled sun-kissed skin, pale blue-green eyes, full lips and voluminous wavy blonde hair inside an ornate copper astronaut-style bubble helmet with a clear glass visor. The helmet is studded with rivets and crowned with a jewelled ornament of turquoise, coral-red gems, pearls and tiny gold trinkets, with matching jewelled hair clips inside. She wears a burnt-orange silk spacesuit with a high collar, heavily embellished with turquoise, coral, pearl and gold beadwork in ornate baroque patterns. She wields a long steel sword with a dark blade engraved in ornate black-and-gold filigree and a carved bronze crossguard. Behind her is a vintage mint-green 1950s car with glowing round headlights, under hanging traffic lights, telephone poles and power lines, with retro storefronts, glowing street lamps and soft neon signs against a dusky blue-grey sky. 0:00–0:03: a close-up through the visor as her calm blue-green eyes focus, her breath faintly fogging the glass, the sword held upright beside her face. 0:03–0:06: a low-angle wide shot as she steps forward into the intersection and swings the sword in a smooth figure-eight, the blade catching the warm street lights. 0:06–0:09: a side tracking shot following a fluid s
```

---

<a id="a08"></a>
## A08 · City Rooftop Dialogue into Superpower Clash

- **Creator**: [@jerrod_lew](https://x.com/jerrod_lew/status/2131492523864683001) · `33s` · `Image-to-Video` · [Watch on X](https://x.com/jerrod_lew/status/2131492523864683001)

```text
Image used is here, prompt:

A heavy dialogue scene, the man looks out over the city and desperately calls out that he wants to get his super powers to fly. His friend, the red haired girl comforts him and says they will come when needed. The girl hovers up into the air and sees a large explosion in the city, she apologies and flies off. Epic action sequence, cutting every second to when she lands to see a group of enemies attacking a building.
The fight is desperate, she is losing, she sees s flash of blue energy as her friend appears from the sky and defeatrs the enemies.
```

---

<a id="a09-a17"></a>
## A09–A17 · Manga Panel to 2D Theatrical Fight: Dual-Pacing Benchmark (9 Prompts)

- **Source**: The Workflow Lab — compares fast theatrical phrasing against `PACING: unhurried` TV-anime timing across 4 Start+End keyframe pairs, plus 1 unbroken single-take street follow-up. (Companion manga & colourisation prompts: [`05-keyframe-imagegen`](../05-keyframe-imagegen/README.en.md)).

| Scene | Keyframe Span | Visual Card | MP4 Output |
| :--- | :--- | :--- | :--- |
| **Scene 1 (A09 / A10)** | Indoor standoff → Window crash into city skyline | ![S1](../../assets/cases/workflow_01_window_fall.webp) | [Watch K05 MP4](https://theworkflowlab.ai/downloads/tutorials/tut-143/kling45-K05.mp4) |
| **Scene 2 (A11 / A12)** | Airborne dive → Skyscraper collapse | ![S2](../../assets/cases/workflow_02_sky_collapse.webp) | [Watch K06 MP4](https://theworkflowlab.ai/downloads/tutorials/tut-143/kling45-K06.mp4) |
| **Scene 3 (A13 / A14)** | Street fire impact → Upper-floor counter explosion | ![S3](../../assets/cases/workflow_03_street_counter.webp) | [Watch K07 MP4](https://theworkflowlab.ai/downloads/tutorials/tut-143/kling45-K07.mp4) |
| **Scene 4 (A15 / A16)** | Rooftop flame charge → Street impact crater | ![S4](../../assets/cases/workflow_04_rooftop_crater.webp) | [Watch K08 MP4](https://theworkflowlab.ai/downloads/tutorials/tut-143/kling45-K08.mp4) |
| **Scene 5 (A17)** | Smoking street crater → Single-first-frame continuous take | ![S5](../../assets/cases/workflow_05_crater_singletake.webp) | Single-Take Extension |

### A09 · Start+End Keyframes · Theatrical Action Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. Rough, powerful sakuga: smear frames, speed lines, a black-and-white manga impact frame on the knuckle crack, camera shake, embers. RAIGA: black short topknot with red streaks and shaved sides, a lava-cracked scar on his left cheek, a long black gang coat with gold flames worn open, a white bandage chest wrap, red baggy pants, black boots. Bright midday sun, a wrecked anime city street. He speaks rough gangster Japanese and finishes every word clearly. Every shot uses a DIFFERENT angle and size; only ONE face close-up in the whole take.
[0.0-0.4s | extreme close-up of his mouth, crash zoom in] he snarls 「あぁ？」
[0.4-1.2s | high angle craning down with a quarter turn] he stalks through the rubble, embers trailing: 「なんだテメェ…」
[1.2-1.8s | close on his hands at chest height, manga impact flash] ANATOMY: exactly TWO hands, his right hand is a fist pressed into his open LEFT palm, he cracks his knuckles once and both hands burst into fire. Correct hands, five fingers each, no extra hands.
[1.8-3.8s | WIDE full-body shot from a low angle at street level, the whole wrecked street and burning buildings behind him, the camera tracking sideways] he plants his feet, spreads his burning fists and roars the whole line at the sky: 「人間がこの世界で何してんだ、コラァ！」
[3.8-5.0s | hard snap zoom into his eyes] his eyes flare bright orange, a fire aura explodes behind him in a shockwave of embers.
SOUND: whooshes on the camera moves, crunching footsteps, one knuckle crack with an impact hit, fire roar, his rough voice, a fire aura blast. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A10 · Start+End Keyframes · Unhurried TV Anime Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. PACING: unhurried like a TV anime episode, every beat plays out fully and lands, hold half a second on each reaction, only the shots listed below, no extra cuts. A REAL photographed man standing in a hand-drawn anime street (keep this mix exactly as in the first frame: he is real, the world is drawn). THE MAN: the real, photographed man of the first frame (keep his face exactly), cream ribbed knit polo, light-wash wide jeans. 
[0.0-2.2s | low hero angle at knee height, slow half orbit, sun flare behind his head] he stands calm, hands in pockets, a cool half-smile, and says in a calm, confident English voice: "Relax. I'm just here to fit in."
[2.2-2.6s | crash zoom into his real eye] the iris flashes lime green.
[2.6-4.6s | full body, the camera circling him once, clean transformation, no melting] a bright ring of lime light rises from his feet to the top of his head and everywhere it passes he becomes a hand-drawn anime version of himself (same face, same cream polo and jeans); his hair lifts in a lime lightning aura, speed lines burst around him.
[4.6-4.8s] a black-and-white manga impact frame.
[4.8-7.0s | camera rockets up and looks down] the anime hero lands a hero pose, one hand raised, fierce grin, the asphalt cracking in a ring, lime lightning crackling.
SOUND: wind, his line, a rising electric whine as the light rises, a deep impact on the manga frame, an energy explosion, lightning crackle. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A11 · Start+End Keyframes · Theatrical Action Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. THE HERO: young man, messy black hair, dark eyes, small silver cross earrings, cream ribbed knit long-sleeve polo, light-wash wide jeans, lime-green aura. RAIGA: black topknot with red streaks, lava-cracked scar, long black gang coat with gold flames, white chest wrap, red baggy pants. Bright midday, a wrecked anime street; the two stand at opposite ends, far apart.
HAND ANATOMY (very important): only ONE hand in the sign, his RIGHT hand, exactly FIVE fingers: the index finger and the middle finger are raised and crossed once (middle finger over index finger, like a 'fingers crossed' sign), the ring finger and little finger are folded down into the palm, the thumb rests over the folded fingers. Clean, correct anatomy in every frame, no extra fingers, no second hand, no melting fingers.
[0.0-0.8s | macro, the camera sliding slowly across his hand] his right hand rises toward his lips forming the crossed-fingers sign, a lime glint running along the two raised fingers.
[0.8-2.2s | close-up in profile of his lips and the sign, tilting slowly up his face] calm, eyes half closed, he whispers low and slowly in Japanese: 「領域…展開」
[2.2-2.6s | snap push-in on his eye] his eye opens, a thin glowing lime ring in the dark iris.
[2.6-3.4s | crash zoom OUT to full body] the aura bursts and at that exact moment his knees snap together and cross in an X like he desperately needs to pee, his other hand a trembling fist, face dead serious.
[3.4-5.0s | whip pan to the far end of the street] Raiga, alone and far away, jaw dropped, eyes bulging, frozen in shock.
SOUND: low drone, a soft breath, his whispered words, a crystal chime on the eye, a comedy pause on the leg snap, a whoosh on the whip pan. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A12 · Start+End Keyframes · Unhurried TV Anime Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. PACING: unhurried like a TV anime episode, every beat plays out fully and lands, hold half a second on each reaction, only the shots listed below, no extra cuts. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. Rough, powerful sakuga: smear frames and motion blur on every fast move, afterimages, thick speed lines, black-and-white manga impact frames on every hit, camera shake, shockwaves, debris. Characters keep the same faces and outfits as in the first frame in every shot. THE HERO: young man, messy black hair, dark eyes, small silver cross earrings, cream ribbed knit long-sleeve polo, light-wash wide jeans, grey sneakers, lime-green lightning aura. RAIGA: black short topknot with red streaks and shaved sides, a lava-cracked scar on his left cheek, a long black gang coat with gold flames worn open, a white bandage chest wrap, red baggy pants, black boots, fire powers. A domain expansion. Colours lime green and black. Fast cutting, the camera never still. Anime characters speak JAPANESE like a Japanese anime and finish every word clearly. 
[0.0-0.5s | almost locked medium shot] the world is pure white; the hero stands in the centre, knees crossed, fingers in the sign, and black ink EXPLODES outward from behind him across the white frame.
[0.5-1.1s | the camera is yanked backward very fast] the hero shrinks to a point as lime and black light streaks rush past the lens.
[1.1-1.9s | flying forward through a lime-and-black tunnel of streaks] glowing glass frames flash past.
[1.9-2.6s | camera swings sideways, chasing] a white burst spits Raiga out, tumbling down the tunnel.
[2.6-3.8s | snap close-up on Raiga's terrified face] he screams in rough Japanese: 「な、なんじゃこりゃ！？テメェ…どうやってこんな力を！？」
[3.8-4.2s | extreme close-up of his eye] his pupil shrinks.
[4.2-7.2s | over the shoulder from behind Raiga, pushing toward the hero, calm with a smug grin] the hero answers in cool, calm Japanese, a young male anime voice, every word clear: 「正直？クリング4.5の力…と、主人公補正だ。」
[7.2-7.3s] a white flash.
[7.3-9.0s | wide, slow drift] an endless black void full of floating glowing glass frames; Raiga small from behind, frozen.
SOUND: an ink-burst whoosh, rushing wind, glass shimmer, Raiga's scream, the hero's calm Japanese line, a deep boom on the flash, then near silence. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A13 · Start+End Keyframes · Theatrical Action Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. Energetic shonen anime action: smear frames, afterimages, thick speed lines, black-and-white manga impact frames, glass shards and sparks. CHARACTER LOCK (both characters look exactly as in the first frame in every frame, no design changes): THE HERO: young man, short messy BLACK hair, cream ribbed knit polo, light-wash wide jeans, lime-green lightning aura. RAIGA: SHORT black hair tied in a small topknot with red streaks and shaved sides (never long hair), a cracked scar on his left cheek, a long BLACK gang coat with gold flame embroidery worn open, a white bandage wrap on his chest, RED baggy pants, black boots, fire glowing on his fists. Setting: a black void full of floating glowing glass frames. The hero on the LEFT, Raiga on the RIGHT; everything moves LEFT to RIGHT.
[0.0-0.5s | wide side view] Raiga rushes in from the right, fire fist raised.
[0.5-0.8s] the hero flash-steps in a lime flicker and appears low beside him.
[0.8-1.5s] the hero's glowing lightning punch connects: black-and-white manga impact panels flash, shock rings.
[1.5-2.4s | side tracking shot moving RIGHT] Raiga is sent flying across the void, glass frames bursting into sparkles as he passes.
[2.4-2.8s] he crashes through the dark glass wall on the right; it bursts into shards and bright daylight floods in.
[2.8-5.0s | slow motion] Raiga tumbles out into a bright blue sky high above an anime city, shards glittering around him, then drops toward the skyscrapers.
SOUND: fire whoosh, a flash-step zip, an electric charge, a big punch impact, a huge glass burst, rushing wind. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A14 · Start+End Keyframes · Unhurried TV Anime Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. PACING: unhurried like a TV anime episode, every beat plays out fully and lands, hold half a second on each reaction, only the shots listed below, no extra cuts. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. Rough, powerful sakuga: smear frames and motion blur on every fast move, afterimages, thick speed lines, black-and-white manga impact frames on every hit, camera shake, shockwaves, debris. Characters keep the same faces and outfits as in the first frame in every shot. THE HERO: young man, messy black hair, dark eyes, small silver cross earrings, cream ribbed knit long-sleeve polo, light-wash wide jeans, grey sneakers, lime-green lightning aura. RAIGA: black short topknot with red streaks and shaved sides, a lava-cracked scar on his left cheek, a long black gang coat with gold flames worn open, a white bandage chest wrap, red baggy pants, black boots, fire powers. A bright daytime anime city street. Anime characters speak JAPANESE like a Japanese anime and finish every word clearly. 
[0.0-0.6s | wide, low, shake] Raiga falls out of the sky and slams into the street: a fiery crater, cars flipping.
[0.6-1.9s | close-up in the smoke] Raiga wipes blood from his lip and shouts in rough Japanese, eyes wide: 「ありえねぇ！なんでそんなに強ぇんだ！？」
[1.9-5.4s | WALL-RUN: the hero sprints along the vertical glass face of a skyscraper, his sneakers slapping ON the glass windows with every step, the glass cracking under each footfall, body sideways to the ground; the camera rolled to match so the glass wall reads like a floor; fireballs explode on the glass behind him] the hero glances at the lens and says clearly in cool Japanese, a young male anime voice: 「クリング4.5がHiggsfieldに来た。ビデオを押して、クリング4.5を選べ。」 Then he accelerates with afterimages and speed lines and vanishes in a lime flicker.
[5.4-5.7s] he reappears right in front of Raiga's face, lightning roaring around his fist.
[5.7-5.9s] three black-and-white manga impact panels flash as the fist lands.
[5.9-7.1s | tracking alongside Raiga, very fast] Raiga is launched down the street through a parked bus and a shopfront, each exploding.
[7.1-8.0s | wide] he slams into a building, which collapses in dust and fire.
SOUND: a falling whoosh, crater explosion, Raiga's shout, explosions, the hero's clear Japanese line, a speed whoosh, a massive impact, a bus crash, a building collapse rumble. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A15 · Start+End Keyframes · Unhurried TV Anime Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. PACING: unhurried like a TV anime episode, every beat plays out fully and lands, hold half a second on each reaction, only the shots listed below, no extra cuts. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. Rough, powerful sakuga: smear frames and motion blur on every fast move, afterimages, thick speed lines, black-and-white manga impact frames on every hit, camera shake, shockwaves, debris. Characters keep the same faces and outfits as in the first frame in every shot. THE HERO: young man, messy black hair, dark eyes, small silver cross earrings, cream ribbed knit long-sleeve polo, light-wash wide jeans, grey sneakers, lime-green lightning aura. RAIGA: black short topknot with red streaks and shaved sides, a lava-cracked scar on his left cheek, a long black gang coat with gold flames worn open, a white bandage chest wrap, red baggy pants, black boots, fire powers. A bright daytime anime city street. The hero speaks calmly and clearly, never rushing. Anime characters speak JAPANESE like a Japanese anime and finish every word clearly. 
[0.0-0.4s | low angle] Raiga bursts out of a collapsed building in a pillar of fire and raises both arms.
[0.4-1.0s | wide, high] blazing meteors rain down; the hero flash-steps between the impacts in lime flickers.
[1.0-3.6s | slow motion, camera orbiting] the hero flips over an exploding car, calm in mid-air, and says in cool Japanese: 「漫画のコマを描いて、色を塗って、最初のフレームに入れろ。」
[3.6-4.0s | close-up of Raiga, fire blazing] 「ふざけんな！」 he hurls one giant flaming meteor.
[4.0-4.5s | low angle, manga impact panels, shake] the hero catches the meteor with one lime-aura hand, feet sliding back and ripping up the road.
[4.5-7.0s | slow push-in on his face, the meteor glowing beside him] he glances at the lens and says clearly in Japanese: 「動きは一拍ずつ、秒数を書くだけ…」
[7.0-8.0s | wide, fast] he hurls the meteor back; it explodes on Raiga, blasting him through a glass tower.
SOUND: fire pillar roar, meteor whistles, explosions, flash-step zips, the hero's clear Japanese lines, Raiga's roar, a heavy catch impact, a huge explosion and a shattering tower. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A16 · Start+End Keyframes · Theatrical Action Pacing
```text
The first frame and the last frame are given: start exactly on the first frame and end exactly on the last frame. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. Rough, powerful sakuga: smear frames and motion blur, afterimages, thick speed lines, black-and-white manga impact frames on every hit, camera shake, shockwaves, debris. SCALE: both characters are normal HUMAN size at all times, never giant; buildings, floors and cars stay much bigger than them. THE HERO: young man, messy black hair, cream ribbed knit long-sleeve polo, light-wash wide jeans, lime-green lightning aura. RAIGA: black topknot with red streaks, lava-cracked scar, long black gang coat with gold flames, white bandage chest wrap, red baggy pants, black boots, fire powers. Bright daytime anime city: a tall office building beside a wide road. The hero speaks JAPANESE like a Japanese anime. The hero is NOT in the first shot: he arrives from the sky.
[0.0-0.7s | medium-wide on the rooftop, as the first frame] Raiga, alone, roars and the column of fire around him flares higher.
[0.7-1.4s | wide, fast orbit, looking up past Raiga into the sky] far above, the hero appears as a lime streak and dives straight down.
[1.4-2.4s | the camera circles his charged fist as he dives] he says in Japanese: 「…ジェネレートを押せ。」
[2.4-2.6s] black-and-white manga impact panels flash.
[2.6-3.8s | slow motion, then snap to speed] his fist hits Raiga on the roof from above, a huge lime-and-fire explosion blows the rooftop apart; he says in Japanese: 「ドン。お前の漫画が、アニメになった。」
[3.8-5.4s | SIDE CROSS-SECTION of the building, the camera dropping with them] he hammers Raiga down through the floors, each slab exploding.
[5.4-5.8s | inside a lower floor, side view] a second punch; manga impact panels flash.
[5.8-7.2s | tracking with Raiga] Raiga is blasted sideways out through the wall and flies over the road.
[7.2-9.0s | wide street view] he slams into the road far below in a big fiery explosion; cars flip.
SOUND: fire roar, electric charge, a dive whoosh, his Japanese lines, a massive impact with sub bass, a crash on every floor, a wall blowing out, a road explosion and a long rumble. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

### A17 · Single First Frame · One Continuous Take
```text
Start exactly on the first frame. ONE continuous take in ONE location: the same hand-drawn anime street with the smoking crater from the first frame for the whole video. The background, the buildings and the light never change. Stylized hand-drawn 2D anime film, theatrical feature quality, keep EXACTLY the linework, colours and cel shading of the first frame. THE HERO: young man, short messy black hair, dark eyes, small silver cross earrings, cream ribbed knit long-sleeve polo, light-wash wide jeans, grey sneakers, lime-green aura. He stays this same hand-drawn anime character the whole time and never turns into a real person. RAIGA: black topknot with red streaks, lava-cracked scar, long black gang coat with gold flames, white bandage chest wrap, red baggy pants. Both speak JAPANESE like a Japanese anime and finish every word clearly. Fast, snappy pace with no pauses.
[0.0-1.2s | close on Raiga lying on his back in the smoking crater] beaten, he mutters in rough Japanese: 「…バケモンかよ。」
[1.2-1.9s] the hero drops from above and lands in a crouch just behind him, a lime shockwave ring and a puff of dust.
[1.9-2.6s | the camera pushes in and rises as he stands up] a medium shot of the hero in the same street.
[2.6-5.0s] grinning at the lens, he points down to the bottom of the frame and says in cool Japanese, a young male anime voice: 「コメントに『AI』って書け。」
[5.0-6.8s | push-in] HAND ANATOMY: only his RIGHT hand, five fingers, index and middle fingers raised and crossed, ring and little finger folded, thumb over them; he raises it to his lips with a smirk and says in Japanese: 「…リンク送ってやるよ。」
[6.8-8.2s] black ink EXPLODES outward from behind him and floods the whole frame.
[8.2-9.0s] pure black void, a few faint glowing glass frames drifting.
SOUND: settling debris and crackling fire, Raiga's tired mutter, a landing thud, the hero's Japanese lines, a crystal chime on the hand sign, a deep boom and a rushing ink whoosh, then near silence. Native sound only. No music. No text, no subtitles, no logos, no watermark.
```

