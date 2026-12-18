> 🌐 **语言切换**: [English](./README.md) | **简体中文 (当前)** · [⬅ 返回首页](../../README.zh-CN.md)

# 05 · 首尾帧、改图与九宫格分镜前置生图提示词 (Keyframe & Storyboard Prompts)

好首帧决定 Kling 4.5 成片上限的 70%。本目录完整收录 **28 条**配套社区实测视频的前置图像生成与编辑提示词（涵盖 **Nano Banana 3** 与 **Seedream 5.5**），包含：**首尾帧成对设计、6 人同框调度图、无损去车标改图、3×3 九宫格故事板、2D 转 3D 仙侠重绘、以及黑白三格条漫转全彩剧场版首帧**。

---

## 一、Nano Banana 3 电影首尾帧与改图实战集（AI 追光 · 17 条）

![九宫格故事板示例1](../../assets/cases/zhui_grid_storyboard_1.webp)
![九宫格故事板示例2](../../assets/cases/zhui_grid_storyboard_2.webp)

### IMG-01 · 片头预告 2 张 · 首帧和尾帧，A、B 两版共用（`trailer_start.webp`）
```text
Cinematic film still, 21:9 ultra-wide, photoreal. A vast dark empty film soundstage at night, black floor with faint reflections, haze in the air. A single hard spotlight from above makes a pool of light in the centre. In the light, a glowing open screenplay book floats in mid-air, its pages made of golden light particles, exactly the same book design as in the reference image. Next to it stands the same vintage film camera on a wooden tripod as in the reference image, its lens cap just beginning to open, its red record light still off. Golden dust particles drift slowly in the beam. Mysterious, quiet, the calm before a trailer explodes. Deep navy and black tones with warm gold light. No people, no text, no logos, no watermark.
```

### IMG-02 · 片头预告 2 张 · 首帧和尾帧，A、B 两版共用（`trailer_end.webp`）
```text
Epic cinematic movie trailer poster frame, 21:9 ultra-wide, a frozen climactic moment where different film styles collide in one image. Composition: a pyramid of heroes facing the camera. At the top centre, a glowing open screenplay book floating in the air, its pages made of golden light particles, beside a vintage film camera on a tripod with its red record light glowing. Left side: a photoreal wasteland gunslinger woman in a dusty long coat aiming a revolver, next to a black-and-white ink-wash swordsman in a flowing robe holding his sword horizontally, painted with brush strokes and ink splashes. Right side: a 3D CG fire phoenix and a crystal ice dragon crossing in the sky above, and below them an anime-style neon idol singer in a sparkly stage outfit striking a final pose with one hand up. Front centre: a photoreal clumsy spy in a slightly too-small tuxedo with a crooked bow tie, holding a half-eaten sandwich, mouth open in surprise. The image transitions from photoreal on the left through ink-wash and anime to 3D CG on the right, with each character rendered in its own style; the style borders are cut by sharp diagonal split-screen lines and cracks of white light. Behind them a huge golden backlight burst; coloured powder, fire sparks, ice crystals and ink droplets frozen in mid-air around them, like the instant after an impact frame. In the upper third, big bold metallic 3D chrome-and-gold title lettering with sharp bevels and a light glint, reading exactly: GPT-6.3 ASTRA × KLING 4.5. Below it in smaller clean white letters: 会发生什么？ Deep dark navy and black background, high contrast, volumetric light, dramatic and cinematic. Hands with five fingers. No other text, no logos, no watermark.
```

### IMG-03 · 锈火镇 2 张 · 第二张在第一张上重画得更有冲击力（`rust_v1.webp`）
```text
Single frame from a modern hand-drawn 2D TV anime, 16:9. Clean confident line art, two-tone cel shading, painted background with real depth, dramatic action composition.

SCENE: High noon in RUSTFIRE, a post-apocalyptic wild-west scrap town in a cracked desert under two pale suns. The main street is lined with shacks built from rusted aircraft fuselages and corrugated metal, a saloon with swinging doors on the right, a water tower made from an old fuel tank in the background, heat haze, a tumbleweed rolling across the dusty road.

CHARACTERS:
LEFT THIRD - GREY CROW: woman about 30, lean, long tattered dusty-brown duster coat, scarf around neck, short messy black hair, aviator goggles pushed up on her forehead, sharp tired eyes, a thin scar on her cheek, her LEFT ARM is a full copper-and-brass mechanical prosthetic with exposed pistons and rivets. She stands side-on in a gunslinger stance, right hand hovering over a heavy revolver at her hip, mechanical left hand clenched.
RIGHT THIRD - TUSK: a hulking 2.2 m raider boss, bald with tribal burn scars, a single glowing red monocle over his left eye, wearing patched leather and scrap-metal shoulder armor, his RIGHT ARM replaced by a huge rusty chainsaw blade, revving, sparks and blue smoke. Behind him, half in shadow, three smaller scrap-armored gang members.

COMPOSITION: low angle at boot height from the middle of the street, ultra-wide lens, horizon tilted 10 degrees. Grey Crow on the left third with her coat whipping in the wind, Tusk towering on the right third, the tumbleweed blurred in the near foreground between them, the two suns flaring in the sky. Long hard noon shadows across the dust. Tension right before a duel.

COLOURS: rust orange, sand yellow, deep brown, bleached sky, with small neon-red accents on Tusk's monocle and the chainsaw sparks.

No text, no letters, no signs with words, no logos, no watermark. Clean hands with five fingers. Not 3D, not photoreal.
```

### IMG-04 · 锈火镇 2 张 · 第二张在第一张上重画得更有冲击力（`rust_v2.webp`）
```text
Redraw this exact scene and the same two characters as a stronger anime action frame, modern hand-drawn 2D TV anime, 16:9. Clean confident line art, two-tone cel shading, painted background with real depth, saturated colours.

Keep: the post-apocalyptic wild-west scrap town, two pale suns, rusted aircraft-fuselage shacks, the fuel-tank water tower, the saloon swinging doors on the right, the tumbleweed, the three gang members behind the boss.

CHANGES:
1. GREY CROW (left) must clearly read as a WOMAN about 30: feminine face with defined lashes and lips, slimmer waist and shoulders, short messy black hair framing the face, goggles on her forehead, cheek scar, long tattered brown duster coat, copper-and-brass mechanical LEFT arm. Keep the same outfit as image 1.
2. CAMERA: very low angle at boot height in the middle of the street, ultra-wide 18mm lens, horizon tilted 12 degrees, strong perspective. Her boot and coat hem huge in the near-left foreground, TUSK towering on the right third looking down, the two suns flaring behind him.
3. COLOURS much richer: deep rust orange, hot sand yellow, burnt brown shadows, a warm orange haze, small neon-red accents on Tusk's monocle and the chainsaw sparks.
4. MOMENTUM: a strong wind whips her duster and scarf wide open to the left, dust streaks blowing across the frame; her right hand is already pulling the revolver half out of the holster; TUSK lunges forward a step, chainsaw revving toward camera with a spray of sparks and blue exhaust smoke, his mouth open in a roar. The tumbleweed is a blurred mass in the extreme foreground between them. The moment right before the first strike.

No text, no letters, no logos, no watermark. Clean hands with five fingers. Not 3D, not photoreal.
```

### IMG-05 · 客栈大乱斗 1 张 · 一张图放六个角色（`inn_start.webp`）
```text
Key frame from a premium hand-drawn 2D Chinese wuxia action anime film, 21:9 widescreen. Clean forceful line art, rich cel shading with painted soft gradients, warm painted background with deep perspective, cinematic lighting.

SCENE: night inside a two-storey old Chinese wooden inn hall: wooden pillars, a second-floor balcony gallery with railings running around the hall, red paper lanterns hanging from the beams, long wooden tables and benches, stacked wine jars, a wooden counter with an abacus on the right, paper lattice windows, a front door. Warm lantern light, dust in the air.

SIX CHARACTERS, each instantly recognisable, in a frozen moment the instant before the fight:
1. WHITE SWORDSMAN (centre-left): young man about 25, white robe with a light grey sash, long black hair in a high ponytail with a white ribbon, calm half-closed eyes, sitting alone at a table, a wine cup raised to his lips, his sheathed long sword lying on the table beside his hand.
2-4. THREE BLACK ASSASSINS, all in tight black outfits with black face masks showing only their eyes, each holding a curved blade, bursting in at the same instant from three directions: ASSASSIN A crashing down through the roof tiles from above (top centre) in an explosion of broken tiles and dust; ASSASSIN B smashing through the paper lattice window on the left, paper and wood splinters flying; ASSASSIN C kicking open the front door on the far right, the door flying off its hinges.
5. FAT INNKEEPER (far right): round bald middle-aged man with a thin moustache, brown robe and apron, ducking behind the wooden counter with only his eyes and the top of his head visible, clutching his abacus, sweating, terrified.
6. WAITER (front centre-right): skinny young man with a white towel over his shoulder and a grey cap, balancing a tall wobbly stack of ten bowls in his arms, frozen mid-step, eyes wide, mouth open.

COMPOSITION: wide low-angle shot from the floor at table height, ultra-wide lens, the swordsman's table in the middle ground, the waiter in the near foreground slightly blurred, the three assassins entering from top, left and right forming a triangle around the swordsman, broken tiles, splinters and paper scraps suspended in the air, lanterns swinging. Tension, chaos and comedy in one frame.

No text, no characters on signs or lanterns, no calligraphy, no logos, no watermark. Clean hands with five fingers. Not 3D, not photoreal.
```

### IMG-06 · 午夜快递 4 张 · 颜艺测试、去车标、九宫格故事板（`gag_test.webp`）
```text
Key frame from a Japanese TV anime comedy, 21:9 widescreen, in the classic exaggerated GAG style: clean anime line art and bright cel shading, but the characters' faces are wildly distorted for comedy at the moment of impact. Huge comic energy, vivid saturated colours.

SCENE: a rainy neon city street at night, wet asphalt reflecting magenta and cyan, abstract neon signs without any letters.

ACTION: a sleek black pursuit car has just smashed into a red fire hydrant; a giant column of water blasts the car and lifts its front wheels off the ground. Behind the windscreen, TWO HENCHMEN in black suits and sunglasses react in extreme gag-anime style: their sunglasses flying off, eyeballs POPPING OUT of their heads on springs, mouths stretched open wider than their faces with rows of teeth and wobbling tongues, giant sweat drops, faces turned pale blue with vertical shock lines, one with his hair shot straight up. Water sprays through the open car window straight into one henchman's open mouth, his cheeks puffing out like a balloon.

IN THE FOREGROUND RIGHT: AKI, a young woman about 24 with a short black bob with a red streak, red cropped racing jacket with a white stripe, white-and-red visor helmet with the visor up, riding past on a sleek red motorcycle. She looks back over her shoulder at them with a deadpan half-lidded smug face and a tiny chibi 'peace sign', a cartoon sparkle next to her grin. A small glowing blue metal case on her back.

COMEDY GRAPHICS: radiating speed lines from the crash, a big cartoon impact star burst, little cartoon stars and birds circling one henchman's head, comic sweat drops, dramatic background turned into a flat yellow flash behind the henchmen like a gag reaction panel.

No text, no letters, no sound-effect lettering, no logos, no watermark. Clean hands with five fingers.
```

### IMG-07 · 午夜快递 4 张 · 颜艺测试、去车标、九宫格故事板（`gag_start.webp`）
```text
Edit image 1: keep absolutely everything the same. Only remove the car emblem/badge on the front grille of the black car, leaving a plain smooth black grille with no logo or badge of any kind. No text, no logos anywhere.
```

### IMG-08 · 午夜快递 4 张 · 颜艺测试、去车标、九宫格故事板（`grid_num.webp`）
```text
A 3x3 storyboard grid sheet, 21:9 overall. Nine equal panels arranged in 3 rows and 3 columns, each panel itself a wide 21:9 cinematic frame, separated by thin clean white gutters, with a white outer margin. In the white margin at the top-left corner OUTSIDE each panel, a small bold black number: 1, 2, 3 in the first row, 4, 5, 6 in the second row, 7, 8, 9 in the third row. The numbers are only in the white gutters, never inside the pictures. No other text anywhere.

STYLE OF EVERY PANEL: authentic late-1980s Japanese cel animation feature film, hand-painted cels on painted backgrounds, thick confident ink lines, large expressive eyes, film grain, slight VHS softness and colour bleed, a few dust specks, retro neon palette of magenta, violet, electric blue and sunset orange, rain and neon reflections. Same character design in all nine panels.

MAIN CHARACTER: AKI, a young woman about 24, short asymmetrical black bob with a red streak, sharp brown eyes, red cropped leather racing jacket with a white stripe, black bodysuit, black gloves, white-and-red visor helmet, riding a sleek red futuristic motorcycle with round headlights. She carries a small metal case with a soft blue glow strapped to her back.

PANEL 1: a rainy neon megacity at midnight, 1987 retro-futuristic skyline; the red motorcycle bursts out of a garage door in a spray of rain, headlight beam cutting the darkness.
PANEL 2: close-up of AKI on the bike, visor up, determined eyes, the glowing blue case on her back, neon reflected in her helmet.
PANEL 3: three black boxy pursuit cars behind her on a wet avenue, blinding headlights, wipers, sparks from their tyres.
PANEL 4: inside a long underground tunnel, AKI leaning into a curve at high speed, neon light strips on the walls streaking past as speed lines.
PANEL 5: one black car smashes into a street fire hydrant, a huge column of water bursts into the air, glowing in the neon light.
PANEL 6: AKI jumps the red motorcycle off a broken elevated highway, flying through the air over a neon gap, the city lights far below.
PANEL 7: in mid-air the blue case pops open and a small glowing mechanical bird made of brass and blue light bursts out, wings spreading.
PANEL 8: the mechanical bird flies high above the city; behind it the whole city's neon signs switch on one by one in a wave of colour.
PANEL 9: dawn at a quiet harbour, pink and orange sky, AKI sitting on her parked motorcycle with her helmet off and hair blowing, the little mechanical bird perched on her shoulder, she smiles softly.

No text, no letters, no signs with words, no logos, no watermark inside the panels: all neon signs are abstract shapes and colour blocks. Clean hands with five fingers.
```

### IMG-09 · 午夜快递 4 张 · 颜艺测试、去车标、九宫格故事板（`grid_toon.webp`）
```text
A 3x3 storyboard grid sheet, 21:9 overall. Nine equal panels in 3 rows and 3 columns, each panel itself a wide 21:9 cinematic frame, separated by thin clean white gutters, with a white outer margin. In the white margin at the top-left corner OUTSIDE each panel, a small bold black number: 1, 2, 3 in the first row, 4, 5, 6 in the second row, 7, 8, 9 in the third row. Numbers only in the white gutters, never inside the pictures. No other text anywhere.

STYLE OF EVERY PANEL: stylized 3D cel-shaded toon render, like a modern anime-style 3D animated feature: 3D models rendered with flat cel shading and crisp ink outlines, painterly 2D-looking textures, toon ramp lighting with hard shadow shapes, bold rim lights, cinematic depth of field and volumetric light, dynamic camera angles impossible in 2D. Vivid colours: hot magenta, electric blue, cyan and sunset orange neon in rain. Same character and bike design in all nine panels.

MAIN CHARACTER: AKI, a young woman about 24, short asymmetrical black bob with a red streak, big expressive brown eyes, red cropped racing jacket with a white stripe, black bodysuit, black gloves, white-and-red visor helmet, riding a sleek red futuristic motorcycle with round headlights. A small metal case with a soft blue glow is strapped to her back.

PANEL 1: a rainy neon megacity at midnight; the red motorcycle bursts out of a garage door toward the camera in a spray of rain, headlight beam cutting the darkness, low angle.
PANEL 2: close-up of AKI on the bike, visor up, determined eyes, the glowing blue case on her back, neon reflected in her helmet.
PANEL 3: three sleek black boxy pursuit cars with no markings chasing her on a wet avenue, blinding headlights, sparks from their tyres, wide shot.
PANEL 4: inside a long underground tunnel, AKI leaning hard into a curve, knee almost on the road, neon light strips on the walls streaking past, camera low beside the wheel.
PANEL 5: one black car smashes into a street fire hydrant, a huge column of water bursts into the air glowing with neon colours, AKI speeding past.
PANEL 6: AKI jumps the red motorcycle off a broken elevated highway, flying high through the air over the neon gap, the city lights far below, dramatic wide angle from below.
PANEL 7: in mid-air the blue case pops open and a small glowing mechanical bird made of brass and blue light bursts out, wings spreading, AKI looking up in surprise.
PANEL 8: the mechanical bird soars high above the city; behind it the whole city's neon lights switch on in a wave of colour, aerial view.
PANEL 9: dawn at a quiet harbour, pink and orange sky, AKI sitting on her parked motorcycle with her helmet off and hair blowing, the little mechanical bird perched on her shoulder, she smiles softly.

Inside the panels: no text, no letters, no signs with words, no logos, no police lights, no watermark; all neon signs are abstract shapes and colour blocks. Clean hands with five fingers.
```

### IMG-10 · 水墨比剑 1 张（`ink_start.webp`）
```text
Key frame from a hand-painted Chinese ink-wash animation film, 21:9 widescreen. Traditional shuimo painting on rice paper: black ink in many tones from deep black to pale grey wash, expressive dry-brush strokes, wet ink bleeding into the paper, generous white empty space, visible rice-paper fibre texture. The ONLY colours are black and grey ink, plus two small accents of vermilion red.

SCENE: a lonely mountain peak above a sea of clouds at dawn. Jagged ink-painted cliffs, a twisted old pine clinging to the rock, misty peaks fading into pale wash in the distance, a thin waterfall far away. Light snow drifts in the air as tiny white specks.

CHARACTERS, facing each other on the narrow ridge:
LEFT THIRD - BAI QING: a young female swordswoman about 25, slim, long black hair tied high with a long vermilion RED ribbon flowing in the wind, white layered hanfu robe painted in pale wash, a straight jian sword held low and pointed to the ground, calm cold eyes, completely still.
RIGHT THIRD - HEI YAN: a tall male swordsman about 35, broad shoulders, long loose hair and a short beard, a heavy black robe painted in thick dark ink with a ragged straw cloak, a vermilion RED tassel on the hilt of his broad dao sabre, held across his shoulder, a fierce grin.

COMPOSITION: wide shot from a low angle on the ridge, the two figures small but sharp against the huge empty white sky, a single fallen pine needle or a falling snowflake hanging between their blades in the centre, their robes and her red ribbon blown sideways by the same gust, ink splashes at their feet. Stillness and tension the instant before the first strike.

No text, no calligraphy characters, no seals, no signature, no logos, no watermark. Hands with five fingers.
```

### IMG-11 · 修车铺兄弟 1 张 · 写实电影（`garage_start.webp`）
```text
Photoreal cinematic film still, 21:9 anamorphic widescreen, shot on ARRI Alexa 35 with a 40 mm anamorphic lens at T2, shallow depth of field, natural film grain, moody desaturated colour grade with warm practical light against cold blue night.

SCENE: late at night inside a cramped old family car-repair workshop in a Chinese small town. Concrete floor with oil stains, an old red pickup truck up on a lift with its hood open, tools hanging on a pegboard, a workbench with scattered wrenches, a single bare bulb hanging from a wire and a fluorescent tube flickering, a half-open roller shutter door showing rain outside, a small framed black-and-white photo of an old man on a shelf with a white flower beside it, stacks of tyres.

CHARACTERS:
OLDER BROTHER (left): Chinese man about 40, broad shoulders, short black hair with grey at the temples, stubble, tired red eyes, oil-stained navy work jacket over a grey T-shirt, dirty hands, standing by the truck gripping a wrench, jaw clenched, glaring.
YOUNGER BROTHER (right): Chinese man about 32, slimmer, neat short hair, clean-shaven, wearing a wrinkled black dress shirt with the sleeves rolled up and a loosened black tie, holding a folded document in one hand, leaning forward, mouth open mid-sentence, veins on his neck, pointing at the document.

COMPOSITION: medium-wide two-shot at chest height, the two brothers facing each other across the frame at about two metres apart, the open hood of the truck between them, the bare bulb above swinging slightly, the father's photo small and out of focus on the shelf in the background between their heads. Tense, hostile, grief underneath. Real skin texture with pores, sweat and stubble, matte, no CG look.

No text, no readable writing on the document, no logos, no brand marks on the truck or tools, no watermark. Hands with five fingers.
```

### IMG-12 · 屋顶快递 2 张 · 首帧 + 尾帧（`roof_start.webp`）
```text
Photoreal cinematic film still, 21:9 anamorphic widescreen, shot on ARRI Alexa 35 with a 32 mm anamorphic lens, golden hour, natural film grain, rich warm colour grade with teal shadows, horizontal anamorphic lens flare from the low sun.

SCENE: the rooftops of a dense old Asian city district at sunset. Layers of concrete rooftops at different heights, rusty water tanks, air-conditioner units, TV antennas, laundry lines with white sheets fluttering, potted plants, a flock of grey pigeons on a ledge, narrow gaps between buildings dropping down to busy streets far below, a hazy skyline glowing orange in the distance.

CHARACTER: a young male free runner about 20, lean athletic build, short messy black hair, a little sweat on his forehead, focused determined eyes, a faded charcoal hoodie with the sleeves pushed up, black jogger pants, worn grey running shoes, fingerless training gloves, a small black backpack with a small cardboard box half visible as he zips it closed. Real skin texture, matte.

COMPOSITION: low angle from the rooftop surface behind his right shoulder, he crouches on the very edge of a rooftop parapet on the left third, one hand on the concrete, looking across a wide gap toward a farther rooftop garden on the right third where a tiny figure of an old woman waters plants among green pots; the sun flares between them; his shoes in sharp focus in the foreground, the street far below blurred. The moment before the run, breath held.

No text, no readable signs, no logos, no brand marks on clothes or shoes, no watermark. Hands with five fingers. Photoreal, no CG look.
```

### IMG-13 · 屋顶快递 2 张 · 首帧 + 尾帧（`roof_end.webp`）
```text
Photoreal cinematic film still, 21:9 anamorphic widescreen, same film look as image 1: ARRI Alexa 35, golden hour, warm grade with teal shadows, film grain. This is the END of the same story a minute later, on the ROOFTOP GARDEN that was far away in image 1.

SCENE: a small rooftop garden on an old building at sunset, full of green potted plants, a watering can, a low parapet, laundry and water tanks on nearby rooftops, the same old Asian city skyline glowing orange behind, the low sun flaring.

CHARACTERS: the SAME young male free runner from image 1 (same face, short messy black hair, charcoal hoodie with sleeves pushed up, black jogger pants, worn grey running shoes, fingerless gloves, small black backpack), now kneeling on the garden floor, exhausted, sweat on his face and neck, chest heaving, a tired happy grin, the opened small cardboard box in front of him. Beside him a kind old Chinese woman about 75 with grey hair in a bun, a floral blouse and cardigan, has just put on a pair of reading glasses from the box; she smiles warmly with crinkled eyes and gently pats his head with her hand.

COMPOSITION: medium two-shot at 50 mm, eye level with the kneeling boy, the two of them on the right half of the frame, the sunset and skyline on the left, warm rim light on both. Tender, quiet, earned.

No text, no readable signs, no logos, no brand marks, no watermark. Hands with five fingers. Real skin, no CG look.
```

### IMG-14 · 玄幻对决 1 张 · 把 2D 原画重绘成 3D 仙侠（`xx_start.webp`）
```text
Completely re-render this scene in a NEW medium: exquisite high-end 3D Chinese xianxia animated feature film CG, sophisticated semi-realistic digital humans, like a frame from an expensive fully ray-traced fantasy movie. Use the reference only for the full-body airborne poses, left/right identities and theme. Replace ALL illustrated outlines and flat color with sculpted forms, real fine material textures and subtle continuous shading. No cel shading. One cinematic 16:9 frame.
Keep BOTH adults clearly airborne and fully framed from hair to boots, all four feet inside frame with visible mist and valley below them. They occupy 78 percent of frame height, leaning intensely toward each other, faces in three-quarter profile turned enough toward camera to read their eyes. Refined natural East Asian facial anatomy, beautifully modeled cheekbones, faint translucent ears, subtle pore detail and warm skin scattering, individual moist eyelashes, tight brows, wet highlights in irises, fine stray hair clinging to temples. No waxy faces or heavy makeup. 
Left: handsome adult immortal, long silver hair in a high ponytail cascading into thousands of luminous windblown silver strands, narrow crimson silk ribbon. Layered oxblood red silk robes over charcoal, intricately woven tonal brocade of feathers with delicate antique gold thread embroidery at cuffs, fitted belt, dark boots. Right: poised adult female immortal, silky black hair in a half-up style with fine silver filigree and translucent carved jade pin, floating wisps and subtle flying hair, ivory and pale celadon translucent silk gauze over fitted deep teal garments, exquisite embroidered cloud motifs along sleeve edges, ivory boots. Billowing ribbons and hems stretch away from impact, grounded fabric weight and natural tension folds. 
REDESIGN magic with delicacy and restraint. A small, gracefully sculpted phoenix of glowing gold filaments and countless translucent ember feathers emerges from his casting palm. Its fine beak touches a thin, clear pale blue crystal ice flower shield suspended in front of her extended palm. Faceted refraction and branching frost spreading within the crystal like frozen lace, a handful of glinting shards suspended in time. Magic confined below their eye line. No overexposure. Quiet slate blue-green atmospheric backdrop, receding misty mountain spires, tiny antique palace roofs on floating islands far below in soft focus. Pearly cool dawn light through a break in the storm, soft frontal fill, golden rim on hair, controlled contrast, selective sharpness on BOTH faces and embroidered fabric. Rich fine cinematic surface detail, elegantly restrained film color, no thick strokes, no game UI, no text, no extra characters, no weapons, no borders.
```

### IMG-15 · 霓虹舞团 3 张 · 一版比一版更亮（`neon_v1.webp`）
```text
Key frame from a high-budget modern Japanese anime music video, 21:9 cinematic widescreen. Clean sharp line art, glossy two-tone cel shading with rim lights, painted background with deep perspective, vivid neon colours, sakuga-quality character design.

SCENE: midnight on a rooftop stage high above a neon city. Rain-wet floor reflecting magenta and cyan neon, a giant glowing circular light ring behind the dancers, spotlights sweeping through haze, skyscrapers with glowing windows and a blurred city skyline far below, light particles and confetti floating in the air.

CHARACTERS: an original 5-member all-female adult dance crew (all clearly adults, early twenties), tall with long legs and athletic dancer bodies, stylish matching street-idol stage outfits in black and silver with neon-pink accents: cropped tailored jackets, high-waisted shorts or wide trousers, thigh-high boots or platform sneakers, fingerless gloves. Fashionable, confident and cool, not revealing.
CENTRE - LEAD SINGER RIN: long straight silver-white hair with a neon-pink streak, sharp violet eyes, a small star earring, headset microphone, a long black coat with silver trim flaring open; she stands at the front centre in a powerful pose, one hand pointing at the camera, the other on her hip, a confident smirk.
LEFT AND RIGHT - FOUR BACKUP DANCERS in a V formation behind her, each with a different look so they are easy to tell apart: MAI with a black high ponytail; KAI with a short pink bob; NORA with long wavy dark-blue hair; YUZU with blonde twin buns. All four are mid-move in sharp synchronized dance poses: one leg kicked out, arms snapping at angles, hair flying.

COMPOSITION: low angle from stage-floor level, ultra-wide lens, slight dutch tilt, RIN large on the centre third, the four dancers symmetrical behind her, the light ring framing her head like a halo, neon reflections on the wet floor in the foreground, lens flare. Explosive dance-crew energy, the instant before the beat drops.

No text, no letters, no logos, no signs with words, no watermark. Clean hands with five fingers. Not 3D, not photoreal.
```

### IMG-16 · 霓虹舞团 3 张 · 一版比一版更亮（`neon_v2.webp`）
```text
Key frame from a high-budget modern Japanese anime idol concert music video, 21:9 cinematic widescreen. Clean sharp line art, glossy cel shading with strong neon rim lights, painted background with deep perspective, vivid saturated colours, sakuga-quality character design.

SCENE: a huge arena concert at night. A circular rotating stage with a glowing LED floor in magenta and cyan, a giant neon light ring above, laser beams and moving spotlights cutting through haze, sparkling confetti and light particles in the air, a sea of glowing light sticks from a huge crowd in the dark around the stage, pyro sparks at the stage edge.

CHARACTERS: an original 5-member female idol dance group, all clearly adult women in their early twenties, tall, slim and athletic with very long legs, glamorous and confident, fashionable sexy K-pop / J-pop concert stage outfits that show skin: sparkly sequinned crop tops and bralette-style tops with bare midriffs, very short pleated mini skirts and high-cut hot shorts, sheer glitter tights or bare legs, thigh-high and knee-high glossy boots, cropped jackets slipping off the shoulders, chokers and silver jewellery. Stylish, alluring and powerful, tasteful stage glamour.
CENTRE - LEAD SINGER RIN: long straight silver-white hair with a neon-pink streak, sharp violet eyes, a headset microphone, a silver sequinned crop top, a black mini skirt with a long sheer cape flowing behind her, thigh-high black boots. She stands front centre in a powerful pose, one hand pointing at the camera, hip popped, hair flying, a confident sexy smirk.
BEHIND HER IN A V FORMATION, FOUR DANCERS mid-move in a sharp synchronized dance pose, one leg kicked high, arms snapping at angles, hair whipping: MAI with a black high ponytail in a pink crop top and white hot shorts; KAI with a short pink bob in a black corset top and pleated mini skirt; NORA with long wavy dark-blue hair in a cyan sequinned crop top and shorts; YUZU with blonde twin buns in a white crop top and mini skirt.

COMPOSITION: low angle from the stage-floor level, ultra-wide lens, slight dutch tilt, RIN large on the centre third, the four dancers symmetrical behind her, the neon ring framing her head like a halo, lasers fanning out behind, LED floor reflections and confetti in the foreground, lens flare. Explosive concert energy, the instant the beat drops.

No text, no letters, no logos, no signs with words, no watermark. Clean hands with five fingers. Not 3D, not photoreal.
```

### IMG-17 · 霓虹舞团 3 张 · 一版比一版更亮（`neon_v3.webp`）
```text
Edit image 1: keep the exact same composition, characters, poses, outfits, stage and crowd. Only make the colours much more vivid and saturated, like a bright candy-coloured anime idol concert: hot pink, electric cyan, lemon yellow, violet and lime lasers; the LED floor glowing bright rainbow gradient; stronger glowing neon rim lights on every character; outfits with brighter sparkling colours (Rin's top bright silver with rainbow sparkle, Mai hot pink, Kai magenta and black, Nora electric cyan, Yuzu lemon yellow and white); brighter confetti in many colours; more lens flare and bloom. Less dark navy, more bright colour everywhere. No text, no logos, no watermark.
```

---

## 二、黑白漫画条漫 → 剧场版全彩首尾帧工作流（The Workflow Lab · 11 条）

以下 11 条提示词展示了如何先生成 **3 格黑白日漫横条原稿（Manga Strip）**，再将其中的指定分格一键转化为 **Kling 4.5 剧场版彩色动画首帧/尾帧**：

### IMG-18 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. RAIGA (image 2, same design): short topknot with streaks and shaved sides, a cracked scar on his left cheek, a long gang coat with flame embroidery worn open, a bandage chest wrap, baggy pants, boots. Panel 1 (the opening moment of image 1): extreme close-up of Raiga's snarling open mouth, crash-zoom speed lines. Panel 2: his fist cracking its knuckles as it bursts into flame, impact lines. Panel 3: Raiga roaring at the reader, eyes blazing, a fire aura exploding behind him in a wrecked city street.
```

### IMG-19 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE MAN (image 1 and image 4, same face exactly: full cheeks, eyes, eyebrows, nose, lips, messy black hair, small cross earring), ribbed knit polo, wide jeans, drawn as a manga character. Panel 1 (the opening moment of image 1): low hero angle from knee height, the man standing calm in a wrecked anime street, hands in his pockets, a cool half-smile, the sun behind his head. Panel 2: extreme close-up of his eye, the iris flaring with light. Panel 3: a ring of light rising up his body as he transforms, lightning aura lifting his hair, speed lines bursting outward.
```

### IMG-20 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE HERO (image 3, same face and design): young man, messy black hair, dark eyes, small cross earrings, ribbed knit long-sleeve polo, wide jeans. Panel 1 (the opening moment of image 1): macro of his hand, index and middle fingers twisting around each other into a sign, a glint along them. Panel 2: profile close-up of his lips at the sign, eyes half closed, whispering. Panel 3: full body, deadpan serious face, knees snapped together and crossed in an X like he desperately needs to pee, the other fist clenched and trembling (comedy beat). Raiga (image 2) tiny and shocked far away in the background.
```

### IMG-21 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE HERO (image 3, same face and design): young man, messy black hair, dark eyes, small cross earrings, ribbed knit long-sleeve polo, wide jeans. RAIGA (image 2, same design): short topknot with streaks and shaved sides, a cracked scar on his left cheek, a long gang coat with flame embroidery worn open, a bandage chest wrap, baggy pants, boots. Panel 1 (the opening moment of image 1): a pure white page, the hero small in the centre with fingers in the sign and knees crossed, black ink EXPLODING outward from behind him across the panel. Panel 2: close-up of Raiga's terrified screaming face, pupils shrunk. Panel 3: over Raiga's shoulder, the hero standing calm with a smug grin in an endless black void full of floating glowing glass frames.
```

### IMG-22 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE HERO (image 3, same face and design): young man, messy black hair, dark eyes, small cross earrings, ribbed knit long-sleeve polo, wide jeans. RAIGA (image 2, same design): short topknot with streaks and shaved sides, a cracked scar on his left cheek, a long gang coat with flame embroidery worn open, a bandage chest wrap, baggy pants, boots. Panel 1 (the opening moment of image 1): wide side view in a black void of floating glass frames, Raiga charging in from the right screaming, fire fist raised. Panel 2: the hero flash-steps low and drives a lightning fist into Raiga's jaw, a huge inverted ink impact flash, shock rings. Panel 3: Raiga blasted backward through a shattering black glass wall out into a bright sky high above a city.
```

### IMG-23 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE HERO (image 3, same face and design): young man, messy black hair, dark eyes, small cross earrings, ribbed knit long-sleeve polo, wide jeans. RAIGA (image 2, same design): short topknot with streaks and shaved sides, a cracked scar on his left cheek, a long gang coat with flame embroidery worn open, a bandage chest wrap, baggy pants, boots. Panel 1 (the opening moment of image 1): Raiga slamming down into a city street, a cratered explosion, cars flipping. Panel 2: close-up of Raiga in the smoke wiping blood from his lip, shouting, eyes wide. Panel 3: the hero's lightning fist landing in Raiga's face, inverted ink impact flash, debris bursting.
```

### IMG-24 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE HERO (image 3, same face and design): young man, messy black hair, dark eyes, small cross earrings, ribbed knit long-sleeve polo, wide jeans. RAIGA (image 2, same design): short topknot with streaks and shaved sides, a cracked scar on his left cheek, a long gang coat with flame embroidery worn open, a bandage chest wrap, baggy pants, boots. Panel 1 (the opening moment of image 1): low angle, Raiga bursting out of a collapsed building in a pillar of fire, both arms raised, blazing meteors falling. Panel 2: the hero catching a giant flaming meteor with one bare hand, feet ripping up the road. Panel 3: the hero hurling the meteor back, it explodes on Raiga, a glass tower shattering.
```

### IMG-25 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE HERO (image 3, same face and design): young man, messy black hair, dark eyes, small cross earrings, ribbed knit long-sleeve polo, wide jeans. RAIGA (image 2, same design): short topknot with streaks and shaved sides, a cracked scar on his left cheek, a long gang coat with flame embroidery worn open, a bandage chest wrap, baggy pants, boots. Panel 1 (the opening moment of image 1): low angle on a rooftop, Raiga roaring as he erupts into a huge pillar of fire. Panel 2: the hero diving from the sky, a gigantic lightning aura around his fist, speed lines. Panel 3: side cross-section of an office building, the hero hammering Raiga down through the floors, each slab exploding.
```

### IMG-26 · 黑白日漫三格分镜原稿 (B&W 3-Panel Manga Strip)
```text
A Japanese black-and-white MANGA page strip, landscape, 3 panels side by side separated by clean white gutters, hand-inked by a top shonen manga artist: bold confident brush linework, screentone shading, heavy black fills, dramatic speed lines and focus lines, ink splatter on impacts. Pure black ink on white paper, no colour at all. No speech bubbles, no captions, no sound-effect lettering, no text of any kind, no signature, no watermark. Image 1 is the colour film frame of this scene: copy its composition, camera angle and poses for panel 1. THE MAN (image 1 and image 4, same face exactly: full cheeks, eyes, eyebrows, nose, lips, messy black hair, small cross earring), ribbed knit polo, wide jeans, drawn as a manga character. Panel 1 (the opening moment of image 1): medium shot, the man standing on a wrecked city street grinning at the reader and pointing down. Panel 2: his hand raised to his lips, index and middle fingers twisted into a sign, a smirk. Panel 3: black ink EXPLODING outward from behind him and flooding the whole panel.
```

### IMG-27 · 漫画单格转全彩剧场版动画帧 (Manga Panel → Full-Colour Anime Keyframe)
```text
Turn PANEL 1 (the left-most / first panel) of image 1, a black-and-white manga page, into ONE full-colour frame from a theatrical anime film, SQUARE 1:1, single image, no panels, no borders. Keep the composition, pose and camera angle of panel 1, extended to fill a square frame. Colour it exactly like image 2 (the colour film frame of the same moment): same palette, same cel shading, same lighting, same characters' colours. Characters: image 3 is Raiga's design (red-streaked black topknot, lava-cracked scar, black gang coat with gold flames, white chest wrap, red pants); image 4 is the hero's design (black messy hair, cream ribbed polo, light jeans, lime-green lightning aura). Crisp hand-drawn linework, rich cel shading, bright midday sun. No text, no letters, no speech bubbles, no logos, no watermark.
```

### IMG-28 · 漫画单格转全彩剧场版动画帧 (Manga Panel → Full-Colour Anime Keyframe)
```text
Edit image 1 into ONE square 1:1 frame from a theatrical hand-drawn anime film, same linework, colours and cel shading. Show ONLY Raiga (image 2 is his design: black topknot with red streaks, lava-cracked scar, long black gang coat with gold flames worn open, white bandage chest wrap, red baggy pants, black boots) standing alone at HUMAN size on the flat rooftop of a tall office building, roaring, fists blazing, a column of fire rising around him. Medium-wide shot from a slightly low angle on the same rooftop: the rooftop railing, water tanks and the neighbouring office towers around him are much bigger than him, bright blue daytime sky. NOBODY else in the frame: no hero, no second person. No text, no logos, no watermark.
```

