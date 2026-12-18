> 🌐 **Language**: [简体中文](./CONTRIBUTING.md) | **English (Current)** · [⬅ Back to Home](./README.en.md)

# Contributing Guide

Contributions of verified **Kling 4.5 Preview** prompts, directorial techniques, and open-source multi-shot short films are warmly welcome!

## Guidelines

1. **Verified Output Required**: Only submit prompts tested on Kling 4.5 Preview. Include a link to the rendered video (X / YouTube / Bilibili / GitHub Release) or a lightweight `<4 MB` Animated WebP preview.
2. **Complete, Unedited Prompts**: Provide the full copy-ready prompt text (timed prose, multi-beat storyboard, or JSON) rather than truncated summaries.
3. **Zero Heavy Video Binaries in Git**:
   - Do not commit `.mp4`, `.mov`, or `.wav` files directly into the Git repository (`.gitignore` blocks them by default to keep `git clone` instant).
   - Use `.webp` for keyframe thumbnails (`<500 KB`) and animated previews (`<4 MB`); host full 1080p/480p MP4s via external links or GitHub Releases Assets.
4. **Creator Attribution**: When curating public community prompts, always credit the original creator's handle and link directly to the source post.
5. **Zero Secrets or Local Paths**: Never include API keys, Bearer tokens, or machine-local file paths in any file or script.

## Where to Place Submissions

- **Single Curated Prompts**: Add to the matching gallery under `prompts/01-action-combat/` through `prompts/05-keyframe-imagegen/` following [`CASE_TEMPLATE.en.md`](./CASE_TEMPLATE.en.md).
- **Complete Multi-Shot Short Films**: Create a dedicated folder under `community/<your-project-slug>/` containing your segmented scripts, iteration notes, and WebP previews.
