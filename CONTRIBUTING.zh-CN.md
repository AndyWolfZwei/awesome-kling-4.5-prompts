> 🌐 **语言切换**: [English](./CONTRIBUTING.md) | **简体中文 (当前)** · [⬅ 返回首页](./README.zh-CN.md)

# 贡献指南 (Contributing Guide)

欢迎向 **`awesome-kling-4.5-prompts`** 提交你在 **Kling 4.5 Preview** 上实测跑通的高质量提示词、分镜方法论或完整短片开源案例！

## 提交原则

1. **必须经过实测验证（Verified Output）**：只收录真实在 Kling 4.5 Preview 跑出成片的提示词，请附带可播放的原视频链接（X / YouTube / Bilibili / GitHub Release）或仓库内 `<4MB` 的轻量 Animated WebP 预览图。
2. **保留未删改完整提示词（Unedited Prompt）**：不要提交残缺的摘要词，请提供可直接复制复现的完整文本（支持自然语言时间轴、结构化分段或 JSON 格式）。
3. **不向 Git 仓库直接提交大体积视频（Zero Heavy Binaries in Git）**：
   - 请勿在 PR 中提交 `.mp4` / `.mov` / `.wav` 原文件（`.gitignore` 已默认拦截）；
   - 预览图请压制为 `.webp`（静态关键帧建议 `<500KB`，动态预览建议 `<4MB`）；高清有声成片请使用外部平台链接或 GitHub Releases Assets。
4. **尊重原创署名**：若收录他人公开分享的优秀提示词，必须清晰标注原作者 Handle 与原帖直链。
5. **严禁包含敏感信息**：严禁在任何脚本或配置中提交 API Key、Bearer Token 或本地隐私目录路径。

## 目录归属

- **通用单条精选提示词**：按主维度归入 `prompts/01-action-combat/` ～ `prompts/05-keyframe-imagegen/` 对应分类文档，并参考 [`CASE_TEMPLATE.zh-CN.md`](./CASE_TEMPLATE.zh-CN.md) 填写参数标头。
- **多镜头完整短片 / 漫剧实战项目**：在 `community/<your-project-slug>/` 下新建独立文件夹，放置分集提示词、导演复盘笔记与轻量预览图。
