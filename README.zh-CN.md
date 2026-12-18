<div align="center">

# Awesome Kling 4.5 Preview Prompts

**可灵 Kling 4.5 Preview 结构化导演级提示词图鉴 · 动作作画与声画同步工程手册 · 开源漫剧实战库**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Model: Kling 4.5 Preview](https://img.shields.io/badge/Model-Kling%204.5%20Preview-00c853.svg)](https://klingai.com)
[![Curated Prompts](https://img.shields.io/badge/Verified%20Prompts-122%20Full%20Scripts-ff6f00.svg)](#matrix)
[![Community Catalog](https://img.shields.io/badge/Indexed%20Cases-760%20Videos-7c4dff.svg)](./index/community_cases_catalog.csv)

[![English](https://img.shields.io/badge/🌐_Language-English-2ea043?style=for-the-badge)](./README.md)
[![简体中文](https://img.shields.io/badge/🌐_语言-简体中文_(当前)-1f6feb?style=for-the-badge)](./README.zh-CN.md)


[![GitHub Stars](https://img.shields.io/github/stars/AndyWolfZwei/awesome-kling-4.5-prompts?style=for-the-badge&logo=github&label=%E2%AD%90%20Star%20Repo&color=f59e0b)](https://github.com/AndyWolfZwei/awesome-kling-4.5-prompts/stargazers)

### 🎬 实测动态画面速览（点击任意画面直达对应万字完整 Prompt）

| [🔥 45s 32镜纯手绘《蚊子突袭》(`#A18`)](./prompts/01-action-combat/README.zh-CN.md#a18) | [⚔️ 45s 神社巫女战恶鬼 JSON (`#A05`)](./prompts/01-action-combat/README.zh-CN.md#a05) | [🌧️ 45s 东京雨夜走廊一镜到底 (`#C01`)](./prompts/02-camera-choreography/README.zh-CN.md#c01) |
| :---: | :---: | :---: |
| [![A18](./assets/cases/previews/a18_mosquito_32cuts.webp)](./prompts/01-action-combat/README.zh-CN.md#a18) | [![A05](./assets/cases/previews/a05_shrine_sakuga.webp)](./prompts/01-action-combat/README.zh-CN.md#a05) | [![C01](./assets/cases/previews/c01_tokyo_rain_onetake.webp)](./prompts/02-camera-choreography/README.zh-CN.md#c01) |
| [**🤖 45s 科幻装甲动态穿戴猎兽 (`#A20`)**](./prompts/01-action-combat/README.zh-CN.md#a20) | [**🎭 45s 韩剧情侣争吵一镜到底 (`#D08`)**](./prompts/04-acting-dialogue-music/README.zh-CN.md#d08) | [**🎞️ 164s 1080p《全球死考》连续漫剧 (`Community`)**](./community/global-exam-ch521-522-164s/README.zh-CN.md) |
| [![A20](./assets/cases/previews/a20_scifi_exo_armor.webp)](./prompts/01-action-combat/README.zh-CN.md#a20) | [![D08](./assets/cases/previews/d08_seoul_couple_drama.webp)](./prompts/04-acting-dialogue-music/README.zh-CN.md#d08) | [![Ch521](./assets/community/ch521-522/preview_01_onetake_counterattack.webp)](./community/global-exam-ch521-522-164s/README.zh-CN.md) |

</div>

面向 **可灵 Kling 4.5 Preview**（单次原生 **3–45 秒**、最高 **52,000 英文字符 / 22,000 中文字符** 导演级长剧本、原生 **44.1 kHz 立体声对白/唱跳/拟音**、**480p 草稿确定性升 1080p**）的结构化开源提示词图鉴与实战工程仓库。

本仓库聚焦解决一个最实际的问题：
> **「我想拍某种特定打戏动作、特定一镜到底/快切运镜、或特定动漫/电影画风时，到底该用什么提示词结构、怎么选首尾帧、有哪些现成实测过的完整案例可以直接复用？」**

---

## 目录导航

- [一、四维速查检索矩阵（按动作 / 运镜 / 画风 / 声画秒查案例）](#matrix)
- [二、Kling 4.5 提示词结构公式与五大分类图鉴](#categories)
- [三、导演工法与避坑手册（1:1 声画秒表 · 0 白字幕 · 风控排雷 · 无缝精剪）](#playbooks)
- [四、社区开源长片与实战项目专区 (`community/`)](#community)
- [五、自动化校验与后期工具链 (`scripts/` & `index/`)](#tooling)
- [六、贡献指南与版权声明](#contributing)

---

<a id="matrix"></a>
## 一、四维速查检索矩阵（按需求直达模板与完整案例）

### 1. 按「动作与打戏类型」检索 → [`prompts/01-action-combat/`](./prompts/01-action-combat/README.zh-CN.md)

| 你想拍的动作 / 打戏场景 | 核心控制技法 | 可直接复制的实测模板 / 完整案例 |
| :--- | :--- | :--- |
| **双人冷兵器近战交锋（刀剑 / 枪矛）** | **4-Beat 物理解剖节拍**（蓄力→突进碰撞→变招闪避→滑步收势）+ 左右屏幕锚定 | [通用 4-Beat 动漫打戏公式](./prompts/01-action-combat/README.zh-CN.md#tpl-4beat) · [暴雨古石桥武侠决战 (`@zhouluobo`)](./prompts/01-action-combat/README.zh-CN.md#a03) · [街头少女 30s 演武 (`@aiIgnatius`)](./prompts/01-action-combat/README.zh-CN.md#a07) |
| **多人同场混战（不丢人、不串脸）** | **单首帧全员提前入画**，首帧明确每个人站位，写明秒级谁击中谁触发冲击帧 | [客栈六人武侠大乱斗 45s (`AI追光`)](./prompts/01-action-combat/README.zh-CN.md#a01) |
| **日式 2D 作画（Sakuga）冲击帧与拖影** | 显式写出 `impact frames`（黑白反色 0.25s 交点不动）与 `motion smears` | [暗室盥洗间肉搏 (`@axultan`)](./prompts/01-action-combat/README.zh-CN.md#a06) · [神社巫女战恶鬼 JSON (`@IamEmily2050`)](./prompts/01-action-combat/README.zh-CN.md#a05) · [高空双人 X 交叉冲击帧 (`community/`)](./community/codex-action-experiments/01-zhangge-aerial-combat-30s/战歌起-6s试跑与30s分镜及MJ首尾帧.txt) |
| **高频快切武打 / 32 分镜极限手绘作画** | 单条 45s 内按 `1.5–2s` 切分多机位 + 原画铅笔草稿冲击帧 | [《蚊子终极突袭战》45s 32 分镜 (`@nima2qisi2`)](./prompts/01-action-combat/README.zh-CN.md#a18) · [荒漠四幕忍战 (`@liyue_ai`)](./prompts/01-action-combat/README.zh-CN.md#a19) · [忍者 18 快切 (`@towya_aillust`)](./prompts/01-action-combat/README.zh-CN.md#a04) |
| **科幻动力机甲 / 重型机械猎兽大战** | 双图锁角色与胸甲徽章 + 液压蒸汽与沉重踏地物理声效 | [废墟城市装甲猎兽 45s (`@Goodmanprotocol`)](./prompts/01-action-combat/README.zh-CN.md#a20) · [暴雨废车场重型机甲](./prompts/01-action-combat/README.zh-CN.md#a22) |
| **拔枪对峙升级超能爆破 / 破楼坠城** | 首尾双帧锁起点与弹坑终点；对比剧场版快节奏 vs `PACING: unhurried` 番剧节奏 | [锈火镇废土对决 45s](./prompts/01-action-combat/README.zh-CN.md#a02) · [漫画转打戏 9 组双节拍对照 (`The Workflow Lab`)](./prompts/01-action-combat/README.zh-CN.md#a09-a17) · [天台文戏转超能战 (`@jerrod_lew`)](./prompts/01-action-combat/README.zh-CN.md#a08) |

| 空泛形容词 vs. 4-Beat 物理节拍同首帧对比 | 单首帧锁定 6 人客栈混战 (`45s`) | 漫画首尾帧转剧场版破窗坠城 (`K05`) |
| :---: | :---: | :---: |
| ![4-Beat Compare](./assets/cases/blubiu_4beat_vs_vague.webp) | ![6 Fighters](./assets/cases/zhui_inn_6fighters.webp) | ![Manga Fight](./assets/cases/workflow_01_window_fall.webp) |

---

### 2. 按「动画与镜头调度」检索 → [`prompts/02-camera-choreography/`](./prompts/02-camera-choreography/README.zh-CN.md)

| 你想要的镜头调度 / 运镜方式 | 核心控制技法 | 可直接复制的实测模板 / 完整案例 |
| :--- | :--- | :--- |
| **15–45s 真·一镜到底（Single Continuous Take）** | 每 `2.5–4s` 给一个具象物理空间地标，全程单一连续摄影机轨迹，声明 `no jump cuts` | [5–45s 连续长镜头公式](./prompts/02-camera-choreography/README.zh-CN.md#tpl-longtake) · [东京雨夜走廊 45s (`@IamEmily2050`)](./prompts/02-camera-choreography/README.zh-CN.md#c01) · [外骨骼助行 45s (`@CurieuxExplorer`)](./prompts/02-camera-choreography/README.zh-CN.md#c02) |
| **极限鱼眼透视畸变 + 挤压拉伸变形** | 选择带几何线条（如泳池/走廊）背景，搭配 `extreme fisheye` 与 `squash-and-stretch` | [泳池手绘墨线平涂变身 (`@IamEmily2050`)](./prompts/02-camera-choreography/README.zh-CN.md#c03) |
| **高速跑酷 / FPV 穿越机俯冲 / 海岸列车滑行** | 首尾双帧锁跑酷落点；FPV 垂直俯冲转贴河穿桥单一连续轨迹 | [高山悬崖穿石桥 FPV 12s](./prompts/02-camera-choreography/README.zh-CN.md#c09) · [海岸列车 1080p 直链 (`Blubiu`)](./prompts/02-camera-choreography/README.zh-CN.md#c08) · [屋顶跑酷 45s](./prompts/02-camera-choreography/README.zh-CN.md#c04) · [45s 机甲锁扣穿戴](./prompts/02-camera-choreography/README.zh-CN.md#c10) |
| **手持摇晃硬切（Smash Cuts）/ 跨画风无缝合流** | 显式声明 `Multishot, fast smash cuts` 或以运动主体承接四种媒介无缝过渡 | [斗牛多镜头快切 (`@gillesguerraz`)](./prompts/02-camera-choreography/README.zh-CN.md#c05) · [大片预告 A/B 跨风格合流 (`AI追光`)](./prompts/02-camera-choreography/README.zh-CN.md#c06) |
| **希区柯克空间逆向急拉 / 120° 黑白慢动作环绕** | 伪曙光推进接逆向变焦抽离；高潮瞬间抽干色彩与配乐做 `120°` 空间环绕 | [黄泉路 2D 剧场版 Seg03–04 (`community/`)](./community/global-exam-huangquan-98s/prompts/2d-theatrical-95s/huangquan_2d_sakuga_5_prompts_95s.md) |

---

### 3. 按「画风与视觉媒介」检索 → [`prompts/03-visual-styles/`](./prompts/03-visual-styles/README.zh-CN.md)

| 目标画风风格 | 关键材质与光线锚定词 | 可直接复制的完整案例 |
| :--- | :--- | :--- |
| **中国传统水墨动画（Shuimo）** | 宣纸吸水晕染、枯笔飞白、人物间大面积留白给墨迹运动 | [水墨比剑 45s (`AI追光`)](./prompts/03-visual-styles/README.zh-CN.md#s01) |
| **高规格 3D 国漫 / 3D 仙侠 CG** | 先将 2D 构图重绘为高精度 3D 电影静帧（体积雾光、金属甲片、细腻发丝，去 2D 黑描边） | [玄幻对决 3D 仙侠 45s](./prompts/03-visual-styles/README.zh-CN.md#s02) · [暗黑写实 3D 国漫长片集 (`community/`)](./community/README.zh-CN.md) |
| **日式 TV 夸张搞笑颜艺 / 纯平涂粗墨线** | 明确五官弹性崩坏变形（先去首帧车标 Logo）；或 `100% flat solid color fills, zero gradients` | [午夜快递搞笑颜艺 45s](./prompts/03-visual-styles/README.zh-CN.md#s03) · [粗墨线纯平涂 (`@IamEmily2050`)](./prompts/02-camera-choreography/README.zh-CN.md#c03) |
| **16mm 复古伪纪录片 / 克苏鲁科幻 / 诗意光影** | `Found footage, 16mm grain, gate weave` / 地底巨物比例参照 | [16mm 塞勒姆女巫 (`@techhalla`)](./prompts/03-visual-styles/README.zh-CN.md#s04) · [异星巨物宇航员 (`@Alin_Reaper05`)](./prompts/03-visual-styles/README.zh-CN.md#s05) · [孩童剪枝与巨树影 (`@umesh_ai`)](./prompts/03-visual-styles/README.zh-CN.md#s06) |
| **黑白漫画分格直接转彩色打戏动画** | 三格黑白日漫条漫 → 提取单格上色为剧场版首帧 → Kling 4.5 动画化 | [镜中舞者 (`@madmadhere`)](./prompts/03-visual-styles/README.zh-CN.md#s07) · [水光法师 (`@axultan`)](./prompts/03-visual-styles/README.zh-CN.md#s08) · [11 条漫画转彩帧生图词](./prompts/05-keyframe-imagegen/README.zh-CN.md) |
| **商业奢品微距广告 / iPhone 竖屏 AI UGC 带货** | 双图锁网红与商品包装字样不畸变；静止商品纯扫光反射控制 | [15s iPhone AI UGC 带货 (`@heyitskevinai`)](./prompts/03-visual-styles/README.zh-CN.md#s09) · [360° 琥珀香水+开盒卡扣音+模特口型](./prompts/03-visual-styles/README.zh-CN.md#s10) · [滑板帆布鞋广告](./prompts/03-visual-styles/README.zh-CN.md#s11) · [磨砂精华水珠滑落](./prompts/03-visual-styles/README.zh-CN.md#s12) |

| 中国传统水墨比剑 (`45s`) | 日式搞笑颜艺追车 (`45s`) | 3×3 九宫格故事板前置生图 |
| :---: | :---: | :---: |
| ![Shuimo](./assets/cases/zhui_shuimo_ink.webp) | ![Gag](./assets/cases/zhui_gag_start.webp) | ![Storyboard](./assets/cases/zhui_grid_storyboard_2.webp) |

---

### 4. 按「口型对白、微演技与原生唱跳」检索 → [`prompts/04-acting-dialogue-music/`](./prompts/04-acting-dialogue-music/README.zh-CN.md)

| 声音与表演需求 | 核心避坑要点 | 可直接复制的实测模板 / 完整案例 |
| :--- | :--- | :--- |
| **单镜头锁脸说话（严防乱切手部特写）** | 说话窗口内**省去手部/道具操作描写**（防 Cutaway Trap），末尾加 `Audio: ..., no background music` | [4s 锁脸动漫口型对白公式](./prompts/04-acting-dialogue-music/README.zh-CN.md#tpl-dialogue) |
| **45s 写实韩剧情侣争吵一镜到底 / 电影感情戏** | 首尾帧锁走位 + 秒级情绪转折（克制→爆发→哭转笑→平静离场） | [首尔豪宅午夜情侣吵架 45s JSON (`@IamEmily2050`)](./prompts/04-acting-dialogue-music/README.zh-CN.md#d08) · [修车铺兄弟 45s](./prompts/04-acting-dialogue-music/README.zh-CN.md#d01) · [1888 伦敦客厅喜剧 1.3万字完整 JSON](./prompts/04-acting-dialogue-music/README.zh-CN.md#d02) · [深夜便利店女孩落泪 45s](./prompts/04-acting-dialogue-music/README.zh-CN.md#d11) |
| **不喂音频！纯提示词驱动女团唱跳 / 说唱 Beatbox** | 在 Prompt 中直接写入曲风、BPM 与分段歌词，模型自动自唱自跳并对准唇齿口型 | [霓虹舞团动漫偶像 MV 45s](./prompts/04-acting-dialogue-music/README.zh-CN.md#d03) · [地下隧道 45s 口技说唱 (`@plasm0`)](./prompts/04-acting-dialogue-music/README.zh-CN.md#d04) |
| **多角色中文漫剧配音秒表 1:1 咬合** | 急吼 `≤4.0字/秒`、慢叙 `2.9–3.7字/秒`、濒死 `1.45字/秒`；**拟声词严禁加引号** | [声画 1:1 秒表工程手册](./docs/02-audio-visual-1to1-timeline.zh-CN.md) |

---

<a id="categories"></a>
## 二、五大分类提示词库总览 (`prompts/`)

1. **[`prompts/01-action-combat/`](./prompts/01-action-combat/README.zh-CN.md)**：1 套 4-Beat 通用打戏公式 + 17 条完整打戏/混战/漫画转动画实测 Prompt。
2. **[`prompts/02-camera-choreography/`](./prompts/02-camera-choreography/README.zh-CN.md)**：1 套 5–45s 连续长镜头公式 + 7 条一镜到底、极限鱼眼、跑酷双帧锁落点与跨风格转场 Prompt。
3. **[`prompts/03-visual-styles/`](./prompts/03-visual-styles/README.zh-CN.md)**：8 条涵盖中国水墨、3D 仙侠、搞笑颜艺、16mm 伪纪录片、克苏鲁科幻与漫改动画的代表性风格 Prompt。
4. **[`prompts/04-acting-dialogue-music/`](./prompts/04-acting-dialogue-music/README.zh-CN.md)**：1 套锁脸口型对白公式 + 7 条写实对手戏、年代戏剧、原生女团唱跳 MV 与 Beatbox 说唱案例。
5. **[`prompts/05-keyframe-imagegen/`](./prompts/05-keyframe-imagegen/README.zh-CN.md)**：28 条配套前置首尾帧、无损去车标改图、3×3 九宫格分镜与黑白漫画转全彩剧场版关键帧生图 Prompt（Nano Banana 3 / Seedream 5.5）。

---

<a id="playbooks"></a>
## 三、独家导演工法与避坑实战手册 (`docs/`)

将大量真金白银抽卡与长片交付踩出的坑浓缩为 4 篇工程文档：

- 📘 **[`01 · 动作作画与长镜头调度语法`](./docs/01-sakuga-and-camera-grammar.zh-CN.md)**：首尾帧设计五铁律、地面位移标尺、冲击帧/拖影帧显式触发词、以及 **480p 草稿先行 → 一键确定性升 1080p 省 60% 预算** 的计算公式。
- 📘 **[`02 · 声画 1:1 秒表咬合、0 白字幕与口型语速工程学`](./docs/02-audio-visual-1to1-timeline.zh-CN.md)**：单一分镜台词闭环法则、中文各情绪语速红线表、引号禁区（防 TTS 误读拟声词）、全频静音抽空反差法与 0 烧录白字幕抑制指令。
- 📘 **[`03 · 单首帧直驱破局与内容风控避坑实录`](./docs/03-policy-bypass-and-single-frame.zh-CN.md)**：尾帧卡静态审核时的“前段终帧超分单首帧接力法”，以及**英文缩写 `POV` 触发 12 秒前置成人标签误杀**的实测排雷表与东方奇幻电影化替代词表。
- 📘 **[`04 · 多段长片无缝缝合、J/L-Cut 声音搭桥与 1080p 超分混音管线`](./docs/04-post-production-seamless-cutting.zh-CN.md)**：量化裁除 AI 视频开头 `3–11 帧` 启动微冻结、脉冲叠化、0.38s 闭眼沉黑 + J-Cut 呼吸先行、以及毫秒包络闪避混音标准。

---

<a id="community"></a>
## 四、社区开源长片与实战项目专区 (`community/`)

[`community/`](./community/README.zh-CN.md) 收录完整开源的多镜头连续短片与漫剧实战全案（含**全套万字分镜脚本、导演审片纠偏演进、风控拦截正反对照稿、轻量动图预览及 GitHub Release 1080p 高清成片**）：

| 开源实战项目 | 时长 / 画风 | 核心开源内容与预览 |
| :--- | :--- | :--- |
| **[《全球死考》第 521–522 章 · 双门与麦克](./community/global-exam-ch521-522-164s/README.zh-CN.md)** | `164.33s` · `1080p`<br>暗黑写实 3D 国漫 | 12 条导演第一性原理纠偏全记录 + 5 段定稿万字 Prompt（49,909 字）+ `POV` 风控误杀对照原稿 + 方案 A 精剪对比图 + Release 1080p 母带 |
| **[《全球死考》黄泉路逃杀与巨棺战（3D/2D 双版）](./community/global-exam-huangquan-98s/README.zh-CN.md)** | `98s 3D` + `95s 2D`<br>同题双画风对照 | 4 段黑版 3D 实切定稿（53,033 字）+ 5 段 2D 剧场版一镜到底（含 120° 黑白万索慢环绕）+ 10 关键帧生图词 + Release 1080p 母带 |
| **[Codex 多场景 30s/45s/90s 动作实验集](./community/codex-action-experiments/README.zh-CN.md)** | `30s–90s`<br>2D 作画 / 3D 国漫 | 20 段去重原创实战 Prompt：《战歌起》高空交叉冲击帧、《机库对决》黄线标尺、《彼岸之城·换位》、《酆都天劫》90s 上下篇及万字标杆母本 |

| 45s 一镜到底双门反杀 (`ch521-522 Seg01`) | 紧迫夺珠与裂隙断声一刀 (`ch521-522 Seg02`) | 一人一棺镇压百万阴差 (`huangquan 98s`) |
| :---: | :---: | :---: |
| ![Seg01](./assets/community/ch521-522/preview_01_onetake_counterattack.webp) | ![Seg02](./assets/community/ch521-522/preview_02_rift_betrayal_cut.webp) | ![Huangquan](./assets/community/huangquan/preview_huangquan_coffin_climax.webp) |

---

<a id="tooling"></a>
## 五、AI Agent 专属 Skill 与自动化工具链 (`skills/` · `scripts/` · `index/`)

### 🤖 一键安装 `kling-4-5-prompt-director` Skill（支持 Antigravity / Claude Code / Codex）

本仓库内置了专门编写与审计 **Kling 4.5 Preview** 导演级提示词的 Agent Skill [`skills/kling-4-5-prompt-director/`](./skills/kling-4-5-prompt-director/SKILL.md)（内含 4-Beat 作画打戏、5–45s 长镜头空间地标、1:1 声画秒表语速公式、0 白字幕抑制、`POV` 风控排雷表及自动语速校验器）：

```bash
# 安装到 Antigravity 全局 Skills 目录
cp -R skills/kling-4-5-prompt-director ~/.gemini/config/skills/

# 或安装到通用 .agents / Claude Code Skills 目录
mkdir -p ~/.agents/skills && cp -R skills/kling-4-5-prompt-director ~/.agents/skills/
```

### 🛠️ 自动化脚本与机器索引

- **[`scripts/validate_prompt_timing.py`](./scripts/validate_prompt_timing.py)**：生成前一键预检提示词——自动核算每个时间窗内引号台词字数/秒是否超速、揪出误加引号的拟声词、检测 `POV` 误杀词与防白字幕条款。
- **[`scripts/seamless_cuts_j_l_cut.py`](./scripts/seamless_cuts_j_l_cut.py)**：多段 AI 视频首尾微冻结帧裁切、4 帧微叠化与 J/L-Cut 跨镜声音搭桥参考实现。
- **[`scripts/mix_and_upscale_pipeline.py`](./scripts/mix_and_upscale_pipeline.py)**：多轨配乐毫秒包络闪避混音与 Real-ESRGAN (`realesr-animevideov3`) 断点续跑 1080p 超分管线。
- **[`index/prompts_index.json`](./index/prompts_index.json)**：全仓结构化机器可读 Prompt 索引（方便 Claude Code / Codex / Antigravity 等 AI Agent 按动作、运镜、画风标签检索调用）。
- **[`index/community_cases_catalog.csv`](./index/community_cases_catalog.csv)**：去重汇总的 **760 条**全球社区（附原帖与原片 MP4 预览直链） Kling 4.5 Preview 实测视频目录与原帖链接。

---

<a id="contributing"></a>
## 六、贡献指南与版权致谢

- 欢迎提交经过实测的 Kling 4.5 提示词或完整开源短片案例！请参阅 [`CONTRIBUTING.zh-CN.md`](./CONTRIBUTING.zh-CN.md) 与 [`CASE_TEMPLATE.zh-CN.md`](./CASE_TEMPLATE.zh-CN.md)。
- 特别致谢公开分享实测提示词与评测基准的全球创作者与团队：`@IamEmily2050`、`@axultan`、`@zhouluobo`、`@towya_aillust`、`@CurieuxExplorer`、`@techhalla`、`@aiIgnatius`、`@plasm0`、`@jerrod_lew`、`@Alin_Reaper05`、`@umesh_ai`、`@gillesguerraz`、`@madmadhere`、`@opener_ai`、AI 追光、The Workflow Lab、Blubiu 及 WaytoAGI 社区。第三方收录提示词版权归原作者所有，仓库架构、原创工程手册、工具脚本与 `community/` 开源制片资产采用 [MIT License](./LICENSE) 开源。
