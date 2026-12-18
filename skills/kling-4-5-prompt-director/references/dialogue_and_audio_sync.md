# 1:1 Audio-Visual Timeline, Speech Rates & Sound Architecture

## 1. Speech-Rate Redlines (Mandarin Chinese)

| Acting / Emotional State | Safe Max Rate | Pause & Breathing Rule |
| :--- | :---: | :--- |
| Urgent shout / battle warning | `≤ 4.0 chars/sec` | Crisp plosives; add `0.25s` mouth-close buffer |
| Neutral dialogue / cold system female voice | `3.2 – 3.8 chars/sec` | Read ID numbers digit-by-digit (`按单个数字逐位念清`); zero reverb on system voice |
| Guilt monologue / trembling horror / recall | `2.8 – 3.5 chars/sec` | Every `……` requires **`0.4 – 0.6s`** real physical breath pause |
| Mortal wound / breathless whisper | `1.3 – 1.8 chars/sec` | Keep to 2–6 words max; emphasize throat airflow |

## 2. Standard Timed Dialogue Syntax

Embed spoken lines inside their exact camera beat using square-bracketed timecodes and corner quotes `「...」`:

```text
02.80–06.20　面部大特写锁死眼神
从第 2.80 秒起连续 3.40 秒保持面部大特写，焦点钉死近侧虹膜，不切手部或背景插镜。混乱呼吸骤停，冷银光从瞳孔深处漫出。音乐在唇齿张开前彻底抽空。
[04.95–05.95｜夜林，画面中央近景，青年低沉胸腔共鸣男声]「天劫！」
只念一遍。两字之间短促压气，后字干脆断狠，嘴唇开合与双音节严格同步。收口后保留 0.25 秒冷峻银眼静止，随即直接硬切大远景。
```

## 3. Avoiding the Three Classic Audio Failures
1. **Spillover Mismatch**: Never place a 35-character line inside a `1.20–1.80s` header and explain it over later shots. Expand that single shot to `1.20–11.50s` or split the sentence cleanly across two distinct speaker shots.
2. **The Cutaway Trap**: Do not describe hand/prop manipulation during a face-locked spoken line unless you intentionally want an off-screen voiceover over an insert shot.
3. **Quoted SFX**: Never quote `“咔嚓”`, `“噗嗤”`, `“砰”`, or silent lip movements (`无声做出抱歉的口型，不发出任何声音`).
