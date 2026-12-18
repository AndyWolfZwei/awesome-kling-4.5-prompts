> 🌐 **语言切换**: [English](./README.md) | **简体中文 (当前)** · [⬅ 返回社区专区](../README.zh-CN.md) · [🏠 首页](../../README.zh-CN.md)

# 多场景 30s / 45s / 90s 动漫打戏与长镜头导演实验集 (Codex Action Lab)

本目录开源在多轮 Kling 4.5 Preview 极限测试中打磨出的 **20 段去重原创视频分镜提示词** 与配套首尾帧生图提示词，涵盖**高空立体机动空战、机库黄线标尺对冲、空间换位悲剧救援、以及《酆都天劫》从 4,500 字迭代至 13,000 字标杆母本的完整进化链**。

---

## 目录与实验看点

### 1. [`01-zhangge-aerial-combat-30s/`](./01-zhangge-aerial-combat-30s/) · 《战歌起》双人高空立体机动战巨兽
- 包含 **`6 秒交叉冲击帧试跑版`** + **`30 秒简版`** + **`30 秒细分镜版`** + **`Midjourney 7:3 首尾帧英文 Prompt`**；
- **核心技法**：在 `12.77–13.03s` 双人光轨交成 X 的瞬间显式插入 `0.25s` 白底黑线 → 黑底白线 → 白底墨迹手绘冲击帧（Impact Frames），并让背后高楼“慢半拍倾斜”体现物理体量。

### 2. [`02-hangar-duel-45s/`](./02-hangar-duel-45s/) · 《机库对决》地面黄线位移标尺实验（4 版本）
| 首帧：大步起动对冲 | 尾帧：暗红核心力场过载 |
| :---: | :---: |
| ![Hangar Start](../../assets/community/codex-experiments/hangar_duel_start.webp) | ![Hangar End](../../assets/community/codex-experiments/hangar_duel_end.webp) |

- 包含首尾双帧版、**单首帧 45 秒一条直出版（5,292 字）**、onepass 实验稿与 sakuga 初稿；
- **核心技法**：用机库地面一条始终入画的**贯穿黄线**与背后等距立柱作为摄影机横移的速度标尺。

### 3. [`03-spatial-swap-45s/`](./03-spatial-swap-45s/) · 《彼岸之城·换位》三人救援与巨人压迫（2 版本）
| 首帧：低处抬头压迫 | 尾帧：独自归来 |
| :---: | :---: |
| ![Swap Start](../../assets/community/codex-experiments/spatial_swap_start.webp) | ![Swap End](../../assets/community/codex-experiments/spatial_swap_end.webp) |

- 包含标准版与**窒息感强化版**，演示如何用极简字数控制“多角色交替空间换位 + 终局少一人”的叙事落差。

### 4. [`04-fengdu-tribulation-90s-and-variants/`](./04-fengdu-tribulation-90s-and-variants/) · 《酆都天劫》90 秒上下篇与万字标杆母本进化链（13 段视频 Prompt + 3 条生图 Prompt）
| 上篇首帧：心口夺珠 (`00:00`) | 上篇尾帧兼下篇首帧：黑匣碎裂怨魂缠身 (`00:45`) |
| :---: | :---: |
| ![Fengdu A](../../assets/community/codex-experiments/fengdu_partA_start.webp) | ![Fengdu B](../../assets/community/codex-experiments/fengdu_partB_relay.webp) |

- **必读标杆母本**：[`02-上下篇90s已出片-下篇45s-天劫与死亡播报_标杆母本.txt`](./04-fengdu-tribulation-90s-and-variants/02-上下篇90s已出片-下篇45s-天劫与死亡播报_标杆母本.txt)（12,790 字）——确立了“极近面部银眼特写念『天劫！』→ 硬切 6 秒不切的双人极远景看天地锁定巨物 → 26 秒战后松弛假象 → 捡珠瞬间三首鬼相升起 → 干燥无配乐系统女声念完最后一个字截止”的教科书级叙事范式。
