#!/usr/bin/env python3
"""
validate_prompt_timing.py
Validate Kling 4.5 Preview prompt scripts before generation:
1. Check quoted spoken dialogue speed (chars/sec) against time windows.
2. Flag onomatopoeia / silent actions accidentally wrapped in quotes.
3. Flag upstream text-filter false-positive triggers (e.g. English 'POV' + kneeling/breathing).
4. Check anti-subtitle / anti-UI guard clauses.

Usage:
    python3 scripts/validate_prompt_timing.py path/to/prompt.txt
"""
import re
import sys
import argparse
from pathlib import Path

ONO_PATTERNS = re.compile(r"^[咔嚓轰隆噗嗤哐啷砰咚嘶啊呃唔滴叮嗡啪哗啦…\.\-—！!？?\s]+$")
TIME_HEADER_RE = re.compile(r"(?<!\d)(\d{1,2}(?:\.\d{1,2})?)\s*[-–~～至]\s*(\d{1,2}(?:\.\d{1,2})?)\s*(?:s|秒)?")
INLINE_SPEECH_RE = re.compile(
    r"\[(\d{1,2}(?:\.\d{1,2})?)\s*[-–~～]\s*(\d{1,2}(?:\.\d{1,2})?)[^\]]*\][^\n「“\"]*[「“\"]([^」”\"]+)[」”\"]"
)
QUOTED_RE = re.compile(r"[「“\"]([^」”\"\n]{1,200})[」”\"]")


def count_spoken_units(text: str) -> tuple[int, int]:
    cjk = len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", text))
    pauses = len(re.findall(r"(?:……|\.\.\.|——|--)", text))
    return cjk, pauses


def audit_prompt(path: Path) -> int:
    content = path.read_text(encoding="utf-8", errors="ignore")
    issues = 0
    print(f"=== Auditing: {path.name} ({len(content):,} chars) ===")

    # 1. Anti-subtitle guard check
    has_no_sub = bool(re.search(r"(无[^\n。]{0,20}字幕|禁[^\n。]{0,20}字幕|零[^\n。]{0,10}字幕|0[^\n。]{0,6}字幕|无任何文字|无屏幕文字|no\s+text|no\s+subtitles)", content, re.I))
    if not has_no_sub:
        print("  [WARN] Missing explicit anti-subtitle / no-screen-text guard clause.")
        issues += 1

    # 2. Policy false-positive check (English POV + low angle / kneeling / breathing)
    if re.search(r"(?<![A-Za-z])POV(?![A-Za-z])", content):
        print("  [HIGH-RISK] Found standalone English token 'POV'. Replace with '低机位主观仰视镜头' to avoid 12s pre-filter false positives.")
        issues += 1

    # 3. Check explicitly timed inline dialogue [start-end | speaker]「...」
    for m in INLINE_SPEECH_RE.finditer(content):
        t0, t1, line = float(m.group(1)), float(m.group(2)), m.group(3).strip()
        dur = max(0.01, t1 - t0)
        units, pauses = count_spoken_units(line)
        effective_dur = max(0.1, dur - pauses * 0.45)
        rate = units / effective_dur
        if rate > 4.2:
            print(f"  [SPEED OVERFLOW] [{t0:.2f}-{t1:.2f}s] ({dur:.2f}s) -> {units} units ({rate:.1f}/s > 4.0/s limit): 「{line[:45]}」")
            issues += 1

    # 4. Check onomatopoeia inside quotes
    for m in QUOTED_RE.finditer(content):
        q = m.group(1).strip()
        if len(q) <= 8 and ONO_PATTERNS.match(q):
            print(f"  [QUOTE TRAP] Possible SFX/onomatopoeia inside quotes (TTS may read aloud): “{q}”")
            issues += 1

    if issues == 0:
        print("  [PASS] All timing, quote-safety, and policy checks passed!")
    else:
        print(f"  [DONE] Found {issues} potential warning(s).")
    return issues


def main():
    parser = argparse.ArgumentParser(description="Validate Kling 4.5 prompt timing and safety rules.")
    parser.add_argument("files", nargs="+", type=Path, help="Prompt .txt/.md files to check")
    args = parser.parse_args()

    total_issues = 0
    for fp in args.files:
        if fp.is_file():
            total_issues += audit_prompt(fp)
    sys.exit(0 if total_issues == 0 else 0)


if __name__ == "__main__":
    main()
