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
11. [A18 · "Ultimate Mosquito Raid": 45s 32-Cut Theatrical 2D Hand-Drawn Micro-Epic (@nima2qisi2 · 5,907 Chars)](#a18)
12. [A19 · 4-Act Desert Canyon 2D Ninja War: 1-vs-Dozens Taijutsu & Fire-vs-Water Wall (@liyue_ai · 45s)](#a19)
13. [A20 · 45s Hollywood Destroyed-City Cobalt Exo-Armor vs. Beasts (@Goodmanprotocol · MP4)](#a20)
14. [A21 · "One Line Every 2 Seconds" 45s Giant Squid Ink-Blackout Anime Battle (@akiyoshisan · MP4)](#a21)
15. [A22 · Heavy Rain Scrapyard Mecha & Kyoto Rooftop Zero-3D-Drift Templates (Runware / APIModels)](#a22)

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

[![▶ Click to watch full HD video with audio (A04)](../../assets/cases/previews/a04_ninja_18cuts.webp)](https://video.twimg.com/amplify_video/2131719539339730944/vid/avc1/1888x1072/lbbJZt--FIax0D2i.mp4?tag=29)
> 🎬 **Direct Video Stream**: [Watch Full MP4 with Audio](https://video.twimg.com/amplify_video/2131719539339730944/vid/avc1/1888x1072/lbbJZt--FIax0D2i.mp4?tag=29)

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

[![▶ Click to watch full HD video with audio (A05)](../../assets/cases/previews/a05_shrine_sakuga.webp)](https://video.twimg.com/amplify_video/2132223411745337344/vid/avc1/1920x1080/RQ3-DdVlAh0_NWCG.mp4?tag=29)
> 🎬 **Direct Video Stream**: [Watch Full MP4 with Audio](https://video.twimg.com/amplify_video/2132223411745337344/vid/avc1/1920x1080/RQ3-DdVlAh0_NWCG.mp4?tag=29)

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
      "appearance": "Towering, gaunt Japanese armored demon-general in charred black lacquered o-yoroi armor and a frayed dark-crimson jinbaori, face hidden behind a cracked black-iron Noh-inspired demon mask with a single dim vertical violet eye-slit",
      "stance_and_weapon": "Grounded on the stone courtyard, wielding a massive curved black-steel nodachi trailing dark violet smoke and faint embers"
    }
  },
  "world": {
    "location": "Vast ruined mountain-top Japanese shrine courtyard at night during a dry gale, featuring weathered cedar pillars, a fractured vermilion torii gate, cracked wet flagstones covered in grey ash and fallen leaves, surrounded by dark cedar silhouettes under a deep indigo night sky",
    "lighting_arc": "Starts dim and cold under slate-blue moonlight with faint violet embers along Kurogane's nodachi; when Hotaru transforms, warm pale-gold light from her wind-sparks illuminates the vermilion torii gate and swirling ash from below, creating strong warm-against-cold contrast while keeping the night sky unchanged"
  },
  "shots": [
    {
      "time": "0-5s",
      "scale": "Vast wide shot",
      "framing_and_motion": "Viewed from beneath the fractured vermilion torii gate; slow, steady push-in",
      "action": "The ruined shrine courtyard lies in cold blue moonlight and drifting ash. Hotaru kneels small on the cracked flagstones on the left, clutching her snapped wooden shaft. Across the open courtyard, the tall armored Kurogane walks slowly toward her, dragging his smoking black nodachi across the stone and scraping a thin trail of violet sparks."
    },
    {
      "time": "5-10s",
      "scale": "Extreme close-up",
      "framing_and_motion": "On Hotaru's face, very shallow depth of field, almost no camera movement",
      "action": "Wind whips strands of jet-black hair across her bruised cheek and dark-amber eyes. She looks up steadily, catches her breath, and speaks with quiet resolve in Japanese: 「……もう、誰にも奪わせない。」 A pale-gold spark reflects in her eyes."
    },
    {
      "time": "10-15s",
      "scale": "Low-angle medium shot",
      "framing_and_motion": "From behind Hotaru's waraji boots, tilting steadily upward to frame her rising figure",
      "action": "She plants both feet firmly into the ash and stands upright. Grey ash and torn white paper talismans pull violently inward around her; a tight pillar of white wind and pale-gold lightning climbs her silhouette as solid white-lacquered and gold samurai armor plates lock cleanly over her shoulders and chest."
    },
    {
      "time": "15-20s",
      "scale": "Frontal medium-wide shot",
      "framing_and_motion": "Slow, steady push-in",
      "action": "The white wind pillar bursts outward in a clean horizontal ring, sweeping ash and leaves across the courtyard. Hotaru stands fully transformed in white-and-gold lacquer armor, her long crimson-and-white sash snapping violently in the gale, holding her slender forged-steel naginata coiled with white wind and pale-gold sparks as she lowers the blade toward Kurogane."
    },
    {
      "time": "20-25s",
      "scale": "Wide low-angle lateral tracking shot",
      "framing_and_motion": "Fast lateral tracking along the courtyard floor",
      "action": "Hotaru kicks off the wet stone and sprints low and fast across the courtyard, leaving a trail of kicked-up ash and gold sparks. Kurogane brings his massive black nodachi down in a heavy vertical cleave; Hotaru intercepts the blade head-on with her naginata, locking steel against steel in a sharp burst of gold and violet sparks."
    },
    {
      "time": "25-30s",
      "scale": "Tight over-the-shoulder close-up",
      "framing_and_motion": "Intense gold-and-violet cross-lighting, steady tight push-in toward Hotaru's amber eyes",
      "action": "The locked blades tremble inches from their faces while wind-blown sparks streak across the soft-focus foreground. Hotaru grits her teeth, shifts her back foot, and shouts one fierce Japanese battle cry: 「断ち切れ！！」"
    },
    {
      "time": "30-36s",
      "scale": "High-angle rising crane shot",
      "framing_and_motion": "Rising above the shattered torii gate in slow motion",
      "action": "Hotaru drives forward in one unbroken physical lunge, her naginata wrapped in a sculptural spiral of white wind and pale-gold sparks. Her thrust physically shatters Kurogane's black nodachi into flying steel shards and carries her body cleanly past his shoulder across the courtyard, carving a glowing wake through the swirling ash."
    },
    {
      "time": "36-41s",
      "scale": "Wide low-angle shot",
      "framing_and_motion": "Normal speed, slow dolly backward across the ruined flagstones",
      "action": "Hotaru skids to a controlled stop on one knee in the foreground, naginata angled down, crimson-and-white sash settling. In the soft-focus background, Kurogane's cracked black armor breaks apart quietly into rising grey ash and fading violet embers drifting toward the night sky."
    },
    {
      "time": "41-45s",
      "scale": "Locked-off intimate close-up",
      "framing_and_motion": "Completely static camera on Hotaru's face until the final frame",
      "action": "The gale dies to a gentle mountain breeze and the pale-gold sparks fade back to quiet blue moonlight. Ash drifts slowly down through the air; she exhales a quiet breath, eyes tired and calm."
    }
  ],
  "camera": {
    "movement_style": "Deliberate, weighty theatrical camera work: slow push-ins, one low tracking sprint, one rising crane shot, and a locked final shot",
    "scale_rhythm": "Every cut alternates scale between vast wide, human medium, and extreme close-up",
    "slow_motion_window": "30-36s only; natural motion speed everywhere else",
    "forbidden_moves": [
      "No erratic handheld shake",
      "No 360-degree orbits",
      "No crash zooms"
    ]
  },
  "audio": {
    "voice_language": "Native Japanese seiyuu voice acting",
    "timeline": [
      {
        "time": "0-10s",
        "music_and_sfx": "Howling mountain wind through cedar trees, distant low temple bell, heavy iron blade scraping flagstones, quiet breathing",
        "dialogue": [
          {
            "at": "2s",
            "speaker": "Kurogane (deep, raspy male Japanese voice)",
            "line": "「その程度で、何を守れる。」"
          },
          {
            "at": "6s",
            "speaker": "Hotaru (trembling yet resolute young female Japanese voice)",
            "line": "「……もう、誰にも奪わせない。」"
          }
        ]
      },
      {
        "time": "10-15s",
        "music_and_sfx": "Deep taiko drum pulse and sharp shakuhachi flute enter as the wind vortex builds"
      },
      {
        "time": "15-20s",
        "music_and_sfx": "Fast Tsugaru shamisen riff, full Japanese orchestral strings, and crisp rock percussion swell cleanly on the armor reveal"
      },
      {
        "time": "20-30s",
        "music_and_sfx": "Driving shamisen-and-orchestra Japanese anime battle score with ringing steel clangs and rushing wind",
        "dialogue": [
          {
            "at": "27s",
            "speaker": "Hotaru (raw, fierce Japanese battle cry)",
            "line": "「断ち切れ！！」"
          }
        ]
      },
      {
        "time": "30-36s",
        "music_and_sfx": "Brief 0.3-second complete silence right on impact at 30s, followed by shattering black steel and a soaring full-orchestra and taiko climax"
      },
      {
        "time": "36-45s",
        "music_and_sfx": "Drums and shamisen cut out completely, leaving a single melancholic koto pluck, faint wind chimes, dying mountain wind, and quiet breathing"
      }
    ]
  },
  "constraints": [
    "Both characters, their armor, and their weapons are completely original and must not resemble any existing anime, film, or game character.",
    "Keep Hotaru's chin-length jet-black hair, matte white-and-gold lacquer samurai armor, crimson-and-white sash, and slender steel naginata consistent in every shot after 15s.",
    "Both fighters remain grounded on the stone courtyard; the climax at 30-36s is a physical naginata lunge, not a stationary energy beam.",
    "No readable text, subtitles, logos, or watermarks anywhere.",
    "No morphing faces, no extra fingers, no warped hands, no duplicated figures."
  ]
}
```

---

<a id="a06"></a>
## A06 · Pitch-Dark Wet Washroom Hand-to-Hand Sakuga

- **Creator**: [@axultan](https://x.com/axultan/status/2132281720565338219) · `16:9` · `#Hand-to-Hand` `#Motion-Smears` · [Watch on X](https://x.com/axultan/status/2132281720565338219)

```text
2D Japanese TV anime sakuga hand-to-hand fight scene in 16:9 with clean thin black outlines, flat cel shading, fluid motion smears, and crisp impact frames. Opens on a slightly elevated wide standoff (@Image1) inside a pitch-dark wet washroom divided by black vertical stall partitions under diagonal falling water spray, framed by a blurred foreground ledge and metal rail, lit by cold cyan-blue glow on the left and warm red-orange glow on the right. On the left stands a tall lean man with slicked-back dark blue-black hair, frameless rectangular glasses, an unbuttoned white dress shirt, a loosened dark navy tie, charcoal trousers, and black dress shoes, calm and deadpan with one hand in his trouser pocket. On the right crouches a muscular spiky ash-blonde man in a white tank top, blue jeans, and black boots with raised fists and a feral grin.

The ash-blonde brawler sprints across the flooded floor kicking up sheets of water as the camera whips down into a tight chest-height profile tracking shot. High-speed bare-knuckle taijutsu exchange: the brawler throws rapid straight punches and a spinning backhand while the deadpan office man keeps one hand in his pocket, deflecting the jab outward with his forearm, ducking under the cross while parrying the wrist upward, and pinning the backhand down with a sharp elbow block. As the brawler drives a double-palm lunge, the office man pulls his second hand free into a crisp X-wrist block pushing both arms down, checks a rising knee with his thigh, and snaps a straight punch squarely into the brawler's jaw.

Tight front-quarter close-up: the punch whips the brawler's head sideways in an arc of water droplets; he turns back with a wider manic grin and charges forward with heavy full-body weight. Ultra-wide close-up camera with exaggerated fist foreshortening and handheld impact shake: the brawler hammers concussive hooks into the office man's double-forearm guard, blasting circular rings of water mist off his sleeves and skidding him backward into a black stall partition. The brawler grabs his shirt collar; the office man breaks the grip with a sharp chin uppercut and ducks aside as the brawler's haymaker shatters the black partition door into flying splinters.

Dynamic low-angle tracking camera rolls into an inverted barrel-roll flip and snaps upright as the office man plants a dress shoe onto the tiled side wall and runs horizontally along the vertical wall above the floor, smoothly evading the brawler's chasing punches that smash a row of ceramic sinks and wall mirrors into porcelain shards and bursting water jets. The grinning brawler kicks off a metal handrail onto the tops of the black stall partitions, rips a partition panel loose, and hurls it forward. The office man vaults over the spinning panel mid-air and rebounds off a central pillar behind the brawler while the camera executes a fast 360-degree corkscrew orbit straight through the shattered stall gap.

Landing on a deep pivot foot on the wet tiles, the office man whips a heavy high roundhouse kick as the camera tilts into a steep Dutch angle following the arc of his leg. Wide side-profile impact shot: the kick slams into the brawler's neck and catapults him sideways crashing straight through two black stall partitions into the far tiled wall in a massive explosion of water spray and debris, where he slides down grinning wildly while the office man stands composed and adjusts his glasses with two fingers.

Purely diegetic anime combat soundscape: continuous overhead water spray hiss, rapid splashes on wet tiles, sharp forearm parry cracks, heavy concussive body blows, shattering porcelain and glass, splintering stall panels, and a deep echoing wall crash.
```

---

<a id="a07"></a>
## A07 · Street Swordswoman Form Practice

- **Creator**: [@aiIgnatius](https://x.com/aiIgnatius/status/2131774813974696376) · `30s` · `16:9` · `#Swordplay` · [Watch on X](https://x.com/aiIgnatius/status/2131774813974696376)

[![▶ Click to watch full HD video with audio (A07)](../../assets/cases/previews/a07_street_sword.webp)](https://video.twimg.com/amplify_video/2131774631900004353/vid/avc1/1440x1440/i6VnpRZd8Hl3kTaZ.mp4?tag=29)
> 🎬 **Direct Video Stream**: [Watch Full MP4 with Audio](https://video.twimg.com/amplify_video/2131774631900004353/vid/avc1/1440x1440/i6VnpRZd8Hl3kTaZ.mp4?tag=29)

```text
Kling 4.5 Preview Prompt Share:

Cinematic 30-second sequence of a woman practising her sword skills in the middle of an empty suburban street intersection at dusk. She has freckled sun-kissed skin, pale blue-green eyes, full lips and voluminous wavy blonde hair inside an ornate copper astronaut-style bubble helmet with a clear glass visor. The helmet is studded with rivets and crowned with a jewelled ornament of turquoise, coral-red gems, pearls and tiny gold trinkets, with matching jewelled hair clips inside. She wears a burnt-orange silk spacesuit with a high collar, heavily embellished with turquoise, coral, pearl and gold beadwork in ornate baroque patterns. She wields a long steel sword with a dark blade engraved in ornate black-and-gold filigree and a carved bronze crossguard. Behind her is a vintage mint-green 1950s car with glowing round headlights, under hanging traffic lights, telephone poles and power lines, with retro storefronts, glowing street lamps and soft neon signs against a dusky blue-grey sky. 0:00–0:03: a close-up through the visor as her calm blue-green eyes focus, her breath faintly fogging the glass, the sword held upright beside her face. 0:03–0:06: a low-angle wide shot as she steps forward into the intersection and swings the sword in a smooth figure-eight, the blade catching the warm street lights. 0:06–0:09: a side tracking shot following a fluid sequence of slashes and spins, the jewelled embroidery shimmering with every movement. 0:09–0:12: a slow-motion macro shot of the engraved blade slicing through the air, light glinting along the filigree, dust particles swirling. 0:12–0:15: an over-the-shoulder shot from behind her helmet as she lunges toward the camera, the vintage car's headlights blazing in the background. 0:15–0:18: a close-up on her gloved hand twisting the bronze grip, then a whip-pan to her feet pivoting on the asphalt. 0:18–0:22: a fast orbit around her as she performs a spinning strike, the blade sweeping in a wide arc while the street lights and traffic signals blur around her. 0:22–0:25: an overhead drone shot looking straight down at the intersection as she moves through a precise series of footwork drills on the painted road lines. 0:25–0:28: a low ground-level shot as she finishes with a powerful downward strike, the blade stopping inches above the asphalt, and holds the pose. 0:28–0:30: a slow push-in on her face through the visor as she raises the sword upright again, the traffic light changing to green behind her, and she gives a confident stare into the lens. Photorealistic editorial fashion-film look, 35mm film grain, 8K detail, 24fps, anamorphic lens, shallow depth of field, slow motion on key strikes, a dusky teal-and-copper colour grade with warm orange street-light glow, cool and stylish yet powerful. Audio: the sharp whoosh of the blade, metallic rings, footsteps on asphalt, a faint helmet breathing echo, a distant traffic hum and buzzing street lamps, and a moody, driving synth-and-percussion score. Avoid changes to her face or identity, distorted hands or extra fingers, a warped sword or helmet, morphing jewellery, flicker, on-screen text, watermarks and jittery camera.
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
---

<a id="a18"></a>
## A18 · "Ultimate Mosquito Raid": 45s 32-Cut Theatrical 2D Hand-Drawn Micro-Epic

- **Creator**: [@nima2qisi2](https://x.com/nima2qisi2/status/2133049296740307118) · `Single First Frame` · `45s` · `32 Cuts` · `#Haikei-Douga` `#Genga-Pencil-Impact-Frames`
- **Why It Works**: Explicitly invokes Japanese theatrical sakuga craft tokens—rotating hand-painted backgrounds (`Haikei Douga`), warm colored light-side ink lines (`Iro-trace`), `on-threes → on-twos → on-ones` framerate modulation, and 2-frame red/blue construction-pencil `genga` flashes during impact.

[![▶ Click to watch full HD video with audio (A18)](../../assets/cases/previews/a18_mosquito_32cuts.webp)](https://www.waytoagi.com/p/model-cases-vid-06/kling45-preview/3106-0d786f14.mp4)
> 🎬 **Direct Video Stream**: [Watch Full MP4 with Audio](https://www.waytoagi.com/p/model-cases-vid-06/kling45-preview/3106-0d786f14.mp4)

```text
Kling 4.5 创作
严格以提供的图片作为视频第一帧以及唯一角色造型、美术画风、光影色彩、线条质感与场景参考。创作一段45秒、32个分镜的高预算日本剧场版纯2D手绘动漫微观史诗喜剧动画短片——《蚊子终极突袭战》。

【全局画风与动漫作画总律】

100%继承首帧原有的角色设计与手绘动漫质感。画面中的微小蚊子主角与夏夜房间内熟睡/暴躁的年轻主人翁为全片唯一核心角色，严格保持首帧蚊子的纤细肢体、半透明振翅、锐利口器与极富戏谑张力的卡通化微表情，以及主人翁的发型、居家白T恤、五官与庞大巨人般的体型压迫感，所有角度均以首帧为造型依据。

高预算日本剧场版纯2D逐帧手绘极限作画，全手绘背景旋转动画（Haikei Douga）、高弹性手绘赛璐璐动画、极具生命力的原画笔触与自然线条抖动。全程锁定首帧的夏日暮色橘金逆光、透白纱帘、深木色日式卧室地板、复古天蓝电风扇、幽蓝电蚊拍电弧与沉重暗蓝阴影的色彩关系。

精准继承首帧细腻而富有变化的轮廓墨线、二阶刀切硬边赛璐璐着色、受光侧暖金彩色描线（Iro-trace）、手绘干笔飞白速度笔触、水粉厚绘黄昏窗景、逆光毛发与翅翼边缘溢光、二次元摄影柔光漫射（Anime Satsuei para-glow）、高亮四角十字星芒、画面边缘棱镜色散与局部微光折射。

帧率采用极致反差调度：起手蓄势使用一拍三硬朗抽帧卡点，正常高速闪避使用一拍二，出招与绝杀瞬间全量切入一拍一24fps满帧作画！精准融入橡皮筋极限挤压拉伸、12mm鱼眼贴脸夸张颜艺、鬼影涂抹帧、无影平涂流体闪避、极端近大远小微缩透视、手绘放射集中线、硬折角锯齿电弧、手绘团块气流与喷雾、0.3秒静默负片蓄力帧与原画铅笔草稿、黑白反转、霓虹纯色三合一冲击帧。

蚊子的突袭力量以猩红与银白交织的极速锐利折线轨迹、高频白色音波环、口器十字星芒表现；主人翁与房间险境的力量以遮天蔽日的巨掌风压白环、电风扇青白色狂风风刃、电蚊拍暴烈紫蓝色锯齿雷电与苍白厚重杀虫剂气浪表现。所有动作具有清晰的起势、逼近、形变、回弹与环境破坏反馈。

【第一幕 00s–09s｜首帧微距突袭 · 巨掌与被浪（7镜）】

* 镜头01（00.0–01.2s｜12mm超广角擦帘倾斜全景）：完全承接首帧画面，首帧即动！画面前景微小蚊子从飘动的白色纱帘边缘猛然振翅起飞，如战斗机般朝远处床上熟睡主人翁裸露的脸颊俯冲。空气中无数金色浮尘被翅风撕开，床铺与人体在微缩视角下宛如绵延山脉，镜头沿首帧对角线贴背狂飙推进，双方距离瞬间缩短！
* 镜头02（01.2–2.5s｜高速旋身闪掌特写·3帧顿帧）：蚊子口器闪过一道银白星芒即将扎下，熟睡的主人翁巨掌突然条件反射般轰然拍向枕面！蚊子在触掌前毫秒间极限扭身，在极度夸张的扇形涂抹帧中划出弧线贴掌擦过，巨掌砸中枕头冻结3帧，接着爆闪2帧带红蓝辅助线的原画铅笔草稿，环形白色气浪将枕边几根白羽毛与尘埃轰然吹飞！
* 镜头03（02.5–03.5s｜12mm曲面鱼眼贴脸颜艺大反转）：镜头突然贴近蚊子脸部，它的两根细触角被扑面掌风吹向后方，原本惊恐瞪圆的复眼瞬间一拧，露出极其嚣张欠揍的顽皮冷笑，细长口器闪过一道猩红十字星芒，六条细腿猛然收紧，双翅爆出耀眼银白高频残影！
* 镜头04（03.5–04.2s｜主人翁睁眼微表演极特写）：阴影笼罩的床铺上，主人翁紧闭的眼皮突然剧烈一抽，猛然睁开一只布满起床气的黑亮眼睛，瞳孔瞬间缩成针尖大小并死死锁定半空，额角隐约透出压迫感十足的暗红阴影。
* 镜头05（04.2–05.5s｜掀被海啸与弹射全景硬切）：主人翁怒气冲冲一把掀飞夏凉被，整张白色棉被在蚊子眼中化作遮天蔽日的恐怖布料海啸横扫而来！蚊子在半空极限缩身蓄势，一拍三短暂停顿，下一帧直接抽掉过渡弹射拉成一道猩红银白流光贴着被浪边缘极限穿出，身后炸开两圈手绘白色音爆小环。
* 镜头06（05.5–07.5s｜巨掌多重残影连拍近景）：主人翁坐起身挥舞双臂发动狂风骤雨般的胡乱连拍，同一画面同时画出八道半透明巨掌扇形速度重影，每次挥动都伴随空气扭曲与尖锐白色风切线。蚊子化作数道猩红色Z字折线光轨在密集掌影间连续闪现，最后一次仰身滑翔时腹部距离对方掌心仅剩一粒灰尘的距离！
* 镜头07（07.5–09.0s｜卷书横扫与前景擦镜暗切）：主人翁顺手抄起床头一卷厚漫画杂志，腰部极限扭转后如挥巨棒般猛然横扫！蚊子细足轻点呼啸而来的书脊借力高跃，杂志因巨大离心力产生满弓般的夸张弹性弯曲，大面积深色书页贴着镜头高速扫过全屏，完成实体黑影擦镜转场！

【第二幕 09s–19s｜电扇飓风与杀虫剂毒雾追逐战（7镜）】

* 镜头08（09.0–10.5s｜全手绘背景旋转高速追逐长镜）：画面从杂志后方冲出，蚊子化作一道迅捷银红流光钻入杂物堆积的书桌峡谷（高耸的书堆、水杯、台灯柱阵）。镜头贴着书脊高速穿行，整座卧室墙壁、书架与橘金黄昏窗框随全手绘背景旋转动画360度狂野倾斜翻转，夕阳穿过窗格产生高速跳动的明暗色块。
* 镜头09（10.5–12.0s｜贴风刃第一人称追击硬切）：角落里那台复古天蓝色落地电风扇恰好摇头对准书桌，高速旋转的扇叶瞬间卷出一连串肉眼可见的青白色几何弧形风刃！镜头紧贴其中一道高速旋转的青白风涡正后方，顶着满屏放射速度线穿过水杯与笔筒缝隙，迎面绞杀向逃窜的蚊子。
* 镜头10（12.0–13.5s｜无影平涂流体闪避中全景）：瞬间切入极具弹性的无影平涂流体作画，蚊子暂时简化全部阴影层次，化作一团深黑带红边的流体橡皮筋微影，在漫天被吹飞的草稿纸与铅笔阵之间连续高速折返弹射，身体被拉成细长的弧线涂抹色块，身后散落纸张被电扇狂风卷成巨大的白色旋涡。
* 镜头11（13.5–14.5s｜音波穿纸拦截特写）：一张被风吹来的白纸如高墙般迎面拍向蚊子，蚊子在半空倒悬翻身，双翅高频狂振爆出一圈璀璨银白几何音波环，顺着纸页折缝极限切过，纸角在逆光中如雪白花瓣般向两侧翻飞绽开。
* 镜头12（14.5–16.0s｜电扇强风皮肉涟漪爆笑特写）：一道擦边而过的强风猛然灌在蚊子正脸，夸张风压让它小小的脸颊、口器与触角像水波一样向后产生剧烈涟漪震颤（Cheek Distortion），六条细长腿被风吹得齐刷刷朝正后方拉成笔直的丝带！它愣住半拍，随即恼怒地疯狂振翅甩头，瞬间稳住飞行姿态。
* 镜头13（16.0–17.5s｜杀虫剂毒雾压境远景）：主人翁面色阴沉地举起一瓶金属杀虫喷雾罐，拇指狠狠按下喷头——一团融合刺眼纯白与荧光毒绿色的巨大手绘赛璐璐团块气浪如巨龙喷息般轰然涌出，沿途桌面文具被气浪掀翻，毒雾以摧枯拉朽之势吞没半个书桌！
* 镜头14（17.5–19.0s｜离地10cm擦地板仰拍硬切）：镜头贴着深色木地板以60度极低仰角望向高处床沿，蚊子在毒雾追至身后的千钧一发俯身压低，周身炸出裹挟全身的耀眼银红高速流光，蹬离地板的瞬间浮尘向后呈扇形爆开。在漫天飘浮的橘金色逆光尘埃散景中，蚊子化作一颗贴地狂飙的猩红彗星正面冲向主人翁！

【第三幕 19s–29s｜电蚊拍雷霆电网 · 0.2倍慢放与黑白冲击帧（7镜）】

* 镜头15（19.0–20.5s｜电蚊拍与蚊子对冲大全景）：主人翁顺手从床头抄起一把亮起刺眼红灯的深蓝色电蚊拍，金属电网瞬间爆出滋滋作响的紫蓝色锯齿电弧！高举的雷霆电网与高速俯冲的猩红蚊子流光在房间中央狂飙对冲，气浪在地面卷起翻飞的书页与飘扬的白纱帘！镜头向后疯狂拉远，前景飘浮的纸角以极端放大透视连续擦过画面。
* 镜头16（20.5–22.0s｜连续变速微距特写）：闪烁紫蓝电弧的巨大金属网格距离蚊子触角仅剩5厘米时，同镜时间骤降至0.2倍极微慢放。主人翁额角甩出的晶莹汗珠与跳动的冰蓝电火花悬停半空如珍珠般高频微颤，每一颗汗珠中都倒映着蚊子惊魂未定的微距身影与步步逼近的铁网，接触边缘亮起八角十字纯白星芒，0.6秒后瞬间恢复全速！
* 镜头17（22.0–23.0s｜3帧黑白与霓虹冲击帧硬切）：蚊子毫秒极限下潜躲过致命一击，电蚊拍狠狠砸在床头木柜边缘！画面连续爆闪三帧纯黑白粗墨正反剪影与电光紫、猩红霓虹纯色反转冲击画，伴随画面边缘彩色通道分离。猛烈撞击爆出一大团紫蓝电火花，强劲冲击波瞬间把整扇窗边的白纱帘冲得高高扬起！
* 镜头18（23.0–24.5s｜巨型枕头投掷中景）：被彻底惹毛的主人翁丢开冒烟的电蚊拍，双手死死抓起床上一只硕大的纯白羽绒枕头，腰马合一原地旋转一圈，将枕头如巨型陨石般向半空全力抛出。
* 镜头19（24.5–26.0s｜踩羽绒折角凌空跳跟拍）：枕头擦过吊灯炸开漫天飘浮的洁白羽毛与纸片，蚊子竟将漫天悬浮的巨大羽毛当作空中踏板连续高速蹬踏借力！每一次凌空折向都摆出极具几何折角张力的定格剪影，双翅与长腿随次级惯性拉出凛冽金红轮廓边，每蹬过一根羽毛，羽毛便向反方向高速旋转弹飞。
* 镜头20（26.0–27.5s｜360度光轴滚转俯视追击）：镜头绕画面中心光轴做360度流畅滚转，天花板、木地板与夕阳窗户逐帧翻转，倒悬正上方的蚊子双翅红光暴走宛如俯冲轰炸机，口器笔直瞄准下方站在榻榻米上严阵以待的主人翁额头。人蚊目光在高速转动画面中始终精准锁定。
* 镜头21（27.5–29.0s｜全局压暗曝光蓄力全景）：大战来到最终临界点，橘金夕阳与暖色卧室的曝光骤然压暗两档，化为深沉靛蓝色负空间，唯一刺亮全屏的只剩天花板下蚊子燃烧般的猩红银白冲刺核心，以及下方主人翁骤然睁圆的双眼与缓缓抬起的双掌光辉，满屋飘散的尘埃与羽毛齐齐向天空反重力升起！

【第四幕 29s–39s｜终极绝杀对撞 · 负片静默与神级一掌（7镜）】

* 镜头22（29.0–30.5s｜主人翁双掌蓄能近景）：主人翁双脚微沉踩稳木地板，刘海被无形气场向后吹起，双臂向身体左右两侧大幅张开，双掌掌心肉眼可见地汇聚起两圈凝练的炽白与暖金色空气压缩环。冷峻专注的瞳孔中清晰映出急速放大俯冲而来的蚊子身影，脚边散落的纸张一张接一张向上漂浮。
* 镜头23（30.5–32.0s｜蚊子超音速俯冲特写）：高空之中蚊子振翅频率突破极限，十余道尖锐的白色超音速圆锥气环在它身周疯狂套叠旋转，形成一道微型雷霆风柱。它突然向着下方主人翁额头垂直俯冲，身后拖拽一道贯穿昏暗卧室的巨大猩红银白光柱！
* 镜头24（32.0–33.5s｜卧室对称极广角终极合掌）：苍穹贯下的细长猩红冲刺光柱一头扎进画面正中，主人翁左右两只裹挟着炽白气浪的庞大巨掌同时向正中猛然合拢拍击，画面形成极致震撼的左右对称三方交汇构图！房间空气瞬间向中心剧烈坍缩，玻璃推拉门被气压震得嗡嗡作响。
* 镜头25（33.5–34.5s｜0.3秒静默负片蓄力定格）：蚊子冲入两掌合拢前的最后毫厘间隙，画面极速交替切入蚊子疯狂自得的大特写与主人翁面无表情的冷酷发力特写。下一瞬画面骤然切入0.3秒反色负片静默定格帧，漫天浮羽、尘埃、合拢的掌纹与声浪一起瞬间凝固！
* 镜头26（34.5–35.5s｜4帧原画草稿＋黑白＋霓虹连环冲击帧）：静默之后双掌轰然拍实，瞬间引爆四帧最高规格动画冲击画——第一帧带红蓝辅助线的原画铅笔合掌草稿，第二帧白底黑墨狂草爆发掌风剪影，第三帧黑底纯白放射裂纹，第四帧冰蓝与猩红霓虹反转冲击剪影。整个画框猛烈震颤，边缘棱镜色散达到顶点！
* 镜头27（35.5–37.5s｜多色手绘气浪大远景）：主人翁合拢的双掌中心轰然绽放一朵融合暖橘金、浅粉与雪白的巨大分层手绘赛璐璐团块冲击云环，环形压缩气浪横扫整个卧室，将白纱帘吹成水平直线，书桌上所有纸张与满屋白羽毛如暴雪般冲向四壁！
* 镜头28（37.5–39.0s｜慢速丁达尔余波前景散景）：狂风骤然平息，房间重新恢复首帧温柔慵懒的夏日黄昏暖橘色调，柔和二次元摄影漫射溢光与斜射金色夕阳穿透浮尘。贴近镜头缓缓飘过几颗大粒虚焦半透明金色微尘与一根孤零零打着旋下坠的洁白羽毛。

【第五幕 39s–44s｜尘埃落定 · 荒诞拍死与安稳补觉（4镜收束）】

* 镜头29（39.0–40.5s｜掌心揭示爆笑特写）：死寂的卧室里，主人翁在镜头前极其缓慢、谨慎地缓缓摊开紧合的双手——只见宽大掌心正中央，赫然印着一只被彻底拍成二维扁平剪影的小黑蚊子（纯卡通喜剧化剪影，零血腥），扁平的小身影上方正极其滑稽地缓缓飘起一缕细如发丝的白色小青烟。
* 镜头30（40.5–41.5s｜主人翁冷面反打近景）：主人翁低头凝视掌心半秒，原本充满杀气的双眼瞬间退回困倦的死鱼眼，嘴角极轻地勾起一丝大仇得报的满足弧度，随即像西部牛仔吹枪口一样，对着掌心轻轻“呼——”吹散那缕细微白烟。
* 镜头31（41.5–43.0s｜抽纸擦手与秒睡中景）：主人翁淡定地从床头抽出一张雪白纸巾，极其自然顺手地一抹擦净掌心，随手将纸团精准抛进角落垃圾桶，随即整个人大字型仰面“噗通”倒回凌乱柔软的夏凉被与枕头堆里，秒速拉起被角盖住肚子。
* 镜头32（43.0–44.0s｜黄昏卧室大远景定格）：温柔绚丽的暮色橘金阳光洒满一片狼藉、飘满纸张与白羽毛的日式卧室。床上的主人翁已经彻底陷入安稳熟睡，角落里的复古天蓝电风扇依然波澜不惊地缓缓摇头，白纱帘随夏夜晚风轻轻鼓动，一缕极其微小的暖金色浮尘缓缓升向窗外暮空。

44s–45s：保持最后一幅温馨又荒诞的手绘定格画面，白纱帘随晚风轻轻拂动一次，随后画面硬切结束。

【声音与画面纯净度要求】

仅生成高燃史诗感与日常荒诞反差拉满的剧场版动画级环境音与拟音。夏日傍晚远处若有若无的蝉鸣与复古电风扇低沉嗡鸣铺底，叠加蚊子极具侵略性的高频“嗡嗡嗡—”俯冲引擎尖啸、巨掌挥空的呼啸气爆、棉被掀起的沉重布料浪声、漫画卷挥舞的破空声、电风扇风刃呼啸、杀虫喷雾罐“嗤——”高压喷射声、电蚊拍“滋啦—噼啪”高频电弧爆鸣与撞击木柜的沉闷震响。

第16镜0.2倍慢放时汗珠与电火花如水晶风铃般叮咚清响，第25至26镜0.3秒完全抽空静音，随后接黑白冲击帧一声惊天动地、带超重低音震撼回响的清脆合掌巨响“啪——！！！”与满屋纸张纷飞的哗啦声。结尾收于绝对寂静的房间里主人翁轻轻吹烟的“呼—”声、抽纸揉团抛进垃圾桶的轻响、一头倒回床铺的柔软闷响，以及回归宁静的夏日蝉鸣与电风扇匀速微嗡。

不配BGM，无人声台词，画面纯净无任何文字、无招式字幕、无分屏边框、无血条UI、无水印Logo。全程保持首帧原有纯2D手绘动漫作画质感、角色身份稳定、身体结构稳定、五官与配色稳定、动作连续自然。
```

---

<a id="a19"></a>
## A19 · 4-Act Desert Canyon 2D Ninja War: 1-vs-Dozens Taijutsu & Fire-vs-Water Wall

- **Creator**: [@liyue_ai](https://x.com/liyue_ai/status/2133215301949141249) · `Single First Frame` · `45s` · `1080p` · `#4-Act-Sakuga` `#Elemental-Clash`

[![▶ Click to watch full HD video with audio (A19)](../../assets/cases/previews/a19_desert_ninja_war.webp)](https://www.waytoagi.com/p/model-cases-vid-01/kling45-preview/82-ad865b6f.mp4)
> 🎬 **Direct Video Stream**: [Watch Full MP4 with Audio](https://www.waytoagi.com/p/model-cases-vid-01/kling45-preview/82-ad865b6f.mp4)

```text
Kling 4.5 Preview目前还不支持全能参考，但是支持首帧参考。  

我们只需要添加首帧参考图，然后提示词里尽量规避版权人物信息，只参考动画风格，大概率就可以生成类似的AI视频。  

这个视频的提示词和首帧参考图如下：

【核心风格与作画规格】
45秒，16:9横屏，1080P，顶尖剧场版纯2D日本热血动作动画作画风格（高帧率顶级作画回质感）。严格保持凌厉粗黑的漫画手绘轮廓线、极具爆发力的广角夸张透视、高速动态模糊、速度线、手绘烟尘粒子与高燃黑白对比冲击帧；强烈午后荒漠暖阳与炫目忍术光效形成剧烈明暗对比。绝对禁止转为3D立体建模或光滑写实CG。无对白、无字幕、无水印。

【战场与主体锁定】
战场：一望无际、极其开阔的荒漠红岩碎石大峡谷。高耸陡峭的赤褐色风化岩壁与巨型石柱林立四周，干裂沙地上散落着大小不一的红岩碎石，热风卷起漫天干燥黄沙，极易呈现大规模地形破坏效果。
主体锁定：
1. 赤甲长发忍将（严格参考 @图片1）：45秒内面容、狂野飘扬的黑色长发、带细密暗纹的猩红双眸、分层清晰的暗赤红色传统叠片战甲、高领深玄色忍服与黑手套全程高度一致，气场如渊。首帧直接进入动画，@图片1只做完整剧情的参考。
2. 联军忍者大军：数十名身着统一深灰绿色战术马甲、深蓝紧身忍服、额系金属护额、手脚缠白色绷带的联军忍者，手持苦无、太刀与发光纸符，列阵密布于峡谷谷底。

【45秒四幕高燃调度：冲阵无双→火海对水墙→破雾围攻→幽蓝巨影压场】
0-11秒【孤身冲阵·一敌数十超高频体术无双】：
苍茫广角开场：高耸红岩斜坡上，@图片1 双手抱胸俯瞰谷底黑压压冲锋而来的数十名深灰战术忍服联军，狂风吹得他满头黑发与赤红叠片裙甲猎猎翻飞。下一秒，他纵身跃下化作一道赤黑疾影，迎着如潮水般涌来的忍军正面突入阵中！镜头瞬间切入贴地超高速一镜穿行跟拍：@图片1 在密密麻麻的围攻人潮中闪转腾挪、行云流水，先侧身以毫厘之差避开左右夹击的苦无与太刀，顺势扣住一名联军忍者的手腕反手夺过长刀，借势旋身横扫挡开漫天飞来的苦无火花，随即接连打出重拳、肘击与迅猛回旋踢！每一记打击都爆出刺目火星与环形白色气浪，周围数名联军忍者接连被凌空震飞，脚下干裂地面不断被踏出蛛网裂纹与飞溅碎石，烟尘滚滚。

11-23秒【一人结印火海 vs 十数联军齐结印水墙】：
@图片1 借力轻盈后跃，稳稳落回一块高耸赤红巨岩之上。镜头骤推至他的双手极近特写：十指以惊人速度翻飞交错，化作约0.8秒极其流畅的极速结印残影，随即干脆利落定格在清晰的最终立指手印（双指并拢竖于胸前），滚烫的赤金气浪瞬间震飞周身沙砾！@图片1 深吸一口气向前释放遮天蔽日的【赤红烈焰火海】——一片宽达百米、如怒涛海啸般翻涌推进的炽烈火墙贴着峡谷地面疯狂席卷而来，将沿途红岩烤得焦黑扭曲，整片天空被映成刺目橘红！
快切谷底联军阵线：前排十余名深灰战术忍服的联军忍者迅速并排站定，整齐划一地双手高速结印成残影后齐齐向前发力！一道同样百米高的汹涌【碧蓝怒水巨墙】拔地而起，化作咆哮盘旋的巨型水浪正面迎击漫天火海！赤红烈焰与蔚蓝洪流在峡谷正中狠狠相撞，瞬间炸起冲天翻滚的炽热浓白水蒸汽，彻底吞没整座大峡谷！

23-35秒【破雾多路围攻·幽蓝巨影轰然震场】：
镜头如高速穿越机猛然扎进翻涌的浓白热雾之中！尖锐的电流与呼啸狂风同时撕裂水雾——五六名联军精英从左、右、上方三个角度同时破雾奇袭！左侧忍者挥出缠绕青白雷电的疾速光刃，右侧与高空忍者联手卷起数道撕裂沙石的翠青色狂暴风刃，多股炫目忍术光芒呈合围之势直扑 @图片1！
白雾被劲风吹散一角，极速特写 @图片1 猩红双眸中冷冽地倒映出漫天袭来的雷光与风刃，嘴角勾起一丝冰冷从容的笑意。他双手在胸前干脆利落地“啪”一声合十定格！刹那间，极具压迫感的【半透明深幽蓝色巨型武士能量肋骨与遮天巨拳虚影】以 @图片1 为中心轰然炸现，狂暴的深蓝能量气压瞬间将两侧数百米高的红岩绝壁震出无数崩裂巨缝！多道青白雷光与翠青风刃狠狠轰击在幽蓝能量护体之上却纹丝不动，巨型幽蓝能量拳顺势横扫挥出——撞击刹那画面爆发极具张力的纯黑白手绘冲击帧，恐怖的蓝紫与赤金混合环形冲击波横扫整座大峡谷，成片红岩巨石被掀飞上高空，围攻的联军忍者在狂暴气浪中被整齐震退翻滚出去！

35-45秒【峡谷崩塌·孤影压境史诗定格】：
史诗级高空大远景缓慢拉升：剧烈的能量横扫在峡谷中央炸出一道直冲云霄的深蓝光柱，四周赤红崖壁大块垮塌滑落，碎石与滚烫烟尘如瀑布般倾泻进深坑。高速快切收束为极具电影呼吸感的慢镜头：漫天燃烧的火星、余烟与沙尘在夕阳逆光中缓缓飘散。被彻底改写地形的巨大焦黑弹坑中央，@图片1 独自稳立于半截断裂的赤岩残峰之上，双手重新抱胸，狂野黑发与战损赤甲在热风中缓缓飞扬，周身残余的幽蓝能量微光如火焰般静静熄灭；下方狼藉的碎石深坑与沙尘中，数十名身着深灰战术忍服的联军忍者互相搀扶或单膝跪地微喘，神情惊愕震撼，齐齐仰望孤峰之上那道不可撼动的赤甲身影。

【节奏与高燃日式音效要求】
严守快慢极度反差的动作美学：0-11秒一人冲阵体术极度干脆连贯、镜头紧贴主角穿梭人群；结印严格采用“极速残影→清晰定格”；火海撞水墙与幽蓝巨影横扫两处留足半秒蓄力停顿与黑白冲击帧爆发。原生声音极度还原顶级热血番剧质感：荒漠狂风呼啸、密集的军靴冲锋脚步声、高频干脆的拳脚破风与金属苦无碰撞声、结印手掌清脆拍击声、铺天火海呼啸燃烧的滚雷巨响、巨量水流咆哮与烈焰碰撞瞬间震耳欲聋的“嘶啦”蒸汽爆鸣、高频雷电电流与风刃尖啸、幽蓝巨型能量爆发的低频重音震撼与山岩崩裂轰鸣，配乐采用激昂凌厉的日式三味线、急促太鼓与史诗交响摇滚，每一记大招与卡点严丝合缝。
```

---

<a id="a20"></a>
## A20 · 45s Hollywood Destroyed-City Cobalt Exo-Armor vs. Hunting Beasts

- **Creator**: [@Goodmanprotocol](https://x.com/Goodmanprotocol/status/2132544359795146935) · `45s` · [X Post](https://x.com/Goodmanprotocol/status/2132544359795146935) | [Direct MP4 Preview](https://video.twimg.com/amplify_video/2132544195156201473/vid/avc1/1888x1072/Zrd_dXote9BqNonJ.mp4?tag=29)

[![▶ Click to watch full HD video with audio (A20)](../../assets/cases/previews/a20_scifi_exo_armor.webp)](https://video.twimg.com/amplify_video/2132544195156201473/vid/avc1/1888x1072/Zrd_dXote9BqNonJ.mp4?tag=29)
> 🎬 **Direct Video Stream**: [Watch Full MP4 with Audio](https://video.twimg.com/amplify_video/2132544195156201473/vid/avc1/1888x1072/Zrd_dXote9BqNonJ.mp4?tag=29)

```text
Testing the power of Kling 4.5 Preview - pushing cinematic AI video generation to the next level. 🚀

Prompt:
Create a 45-second ultra-realistic Hollywood sci-fi action sequence set in a destroyed futuristic city. Cracked asphalt, burning vehicles, shattered glass, smoke, sparks, and falling debris create a dramatic battlefield atmosphere.

CHARACTER: Use the adult Caucasian male from image1. Preserve 100% facial identity, hairstyle, and facial structure. His face is covered in dust and battle wounds. He wears a damaged brown high-neck shirt and dark trousers.

ARMOR: Advanced streamlined cobalt-blue mechanical armor with matte-black components, carbon-fiber textures, hydraulic joints, glowing blue circuits, and a circular chest reactor. The chest insignia must match image2 exactly. Maintain realistic adult male proportions.

ENEMIES: Aggressive grey-black hunting beasts with rough skin, metallic claws, and glowing eyes, attacking from multiple directions.

ACTION SEQUENCE:

- 0–8s: The protagonist runs through the destroyed streets while beasts chase him. Blue armor modules fly toward him. Boots attach first, followed by leg armor. He jumps over an attacking beast.
- 8–16s: Waist, hip, and abdominal armor assemble mechanically. He slides beneath a destroyed truck while avoiding enemy attacks.
- 16–25s: Chest, back, and shoulder armor lock into position. He blocks a beast's claw attack, creating realistic metallic sparks. The chest reactor activates with glowing blue light.
- 25–34s: Arm, elbow, forearm, and glove modules attach sequentially. Finally, the helmet seals around his head and the blue visor illuminates. The entire suit activates.
- 34–41s: Several beasts charge. He blocks an attack, grabs one creature, and throws it into a burning vehicle, causing realistic destruction.
- 41–45s: He delivers a powerful palm strike to another beast, sending it crashing onto the asphalt. He slides into a half-kneeling hero pose as flames rise behind him. Finish with a dramatic low-angle camera push toward his glowing helmet and chest reactor.

VISUAL QUALITY: Photorealistic 4K, cinematic lighting, realistic physics, detailed mechanical movements, smooth camera transitions, natural motion blur, and Hollywood-level action choreography.

STRICT RULES: Exact facial identity from image1, exact insignia from image2, one protagonist only, progressive armor assembly, consistent armor design, no duplicated characters, no morphing, no magical effects, no subtitles.

AUDIO: Epic sci-fi orchestral music, mechanical locking sounds, hydraulic movements, beast growls, metallic impacts, explosions, and realistic battle ambience.
```

---

<a id="a21"></a>
## A21 · "One Line Every 2 Seconds" 45s Giant Squid Ink-Blackout Anime Battle

- **Creator**: [@akiyoshisan](https://x.com/akiyoshisan/status/2132401960242516136) · `Single First Frame` · `45s` · [X Post](https://x.com/akiyoshisan/status/2132401960242516136) | [Direct MP4 Preview](https://video.twimg.com/amplify_video/2132401263988158464/vid/avc1/848x480/0UFlHqz7el3Mvkbl.mp4?tag=29)

```text
Kling 4.5 Preview 画像1枚だけスタートフレームに入れただけ。1080pはエラーになり生成速度が遅いため480pで試しました。

実写シリーズを、アニメにしてみました。

終了の画像なし、人物の参照なし、開始の画像1枚と文章だけで一発生成です。

文章は2秒ごとに1行。
墨を吐く大イカとのバトルで、さくらは走りながら結晶の鎧に変身して、1回やられて海の底へ。
綱で空まで飛び出して、イカの背中を駆け上がって、最後は相棒のシオと合わせた結晶の拳。

カメラは最後まで止まらず、寄って、回って、海に潜って、空に抜ける。
アニメになっても、いつもの戦いが45秒高密度で動きました。

惜しかったところ
・7秒あたり、墨で画面が真っ黒になる所で、何も描かれない時間が少しあります
・後半、イカが黒く染まったまま、最後まで白に戻りませんでした

プロンプト（抜粋）
One continuous 45-second hyper-kinetic battle: a new shot every 2 seconds, the camera never stops moving, exaggerated smears, speed lines, white impact frames.
6-8s: the forehead crystal glows, then the squid blasts ink at the camera; the whole frame turns flat black with white outlines only.
10-12s: transformation on the run: … clear hexagonal crystal armor snaps over her arm, shoulders, chest and legs in white light …
33-36s: she shouts "シオ、いって!"; the crab's crown glows, a ring of crystals flies onto her gauntlet and it becomes a huge crystal fist.
#KlingAI #KlingCPP
```

---

<a id="a22"></a>
## A22 · Heavy Rain Scrapyard Mecha & Kyoto Rooftop Zero-3D-Drift Templates

### Template A: Heavy Industrial Mecha Weight & Hydraulics (`10s` · Runware Benchmark)
```text
Cinematic sci-fi epic, 16:9 widescreen, heavy mechanical realism. No text, no subtitles.
0–4 s: Low-angle medium shot of a massive, weathered industrial mecha robot standing motionless in a muddy industrial scrapyard under heavy rain, water streaming off scratched chrome and rusted armor plates.
4–10 s: The mecha's optical visor flares a bright neon orange. With heavy mechanical weight, it slowly pivots its massive torso, hydraulic joints hissing pressurized steam, and steps forward, crushing a rusted car chassis beneath its titanium foot.
Audio: Heavy hydraulic servo hisses, metallic scraping, rain hitting steel, and low mechanical bass rumbles. No background music.
```

### Template B: Kyoto Rainy Tiles Zero-3D-Drift 3-Beat Sakuga (`10s` · APIModels Benchmark)
```text
[2D hand-drawn Japanese theatrical anime sakuga, cel shading, crisp ink lineart, zero 3D CGI, no text, no subtitles]
[00:00-00:03 Beat 1 Anticipation] Character stays screen-left on rain-slick Kyoto tiles, low crouch, hand tightening on hilt, water droplets trembling on blade guard.
[00:03-00:07 Beat 2 Speed-Ramp Dash] Explosive forward dash with fluid smear frames and shattering puddles toward opponent anchored screen-right.
[00:07-00:10 Beat 3 Impact Frame] High-contrast black-and-white monochrome impact flash as golden blade slices azure energy spear in bullet-time, followed by sliding recovery.
Audio: Heavy downpour on ceramic roof tiles, sharp katana unsheathing ring, thunderous metal clash.
```
