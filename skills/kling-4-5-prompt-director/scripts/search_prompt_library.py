#!/usr/bin/env python3
"""
search_prompt_library.py
Search the bundled Kling 4.5 Preview verified prompt catalog by action, camera, style, or keyword.

Usage:
    python3 scripts/search_prompt_library.py "一镜到底"
    python3 scripts/search_prompt_library.py "sakuga" --limit 5
"""
import json
import argparse
from pathlib import Path


def find_index() -> Path:
    here = Path(__file__).resolve().parent
    candidates = [
        here.parent / "resources" / "prompts_index.json",
        here.parent.parent.parent / "index" / "prompts_index.json",
    ]
    for c in candidates:
        if c.is_file():
            return c
    raise FileNotFoundError("Could not locate prompts_index.json")


def main():
    parser = argparse.ArgumentParser(description="Search verified Kling 4.5 Preview prompt catalog.")
    parser.add_argument("query", help="Keyword (e.g., sakuga, fisheye, 一镜到底, 水墨, 对白, 3D)")
    parser.add_argument("--limit", type=int, default=8, help="Max results to display")
    args = parser.parse_args()

    idx_path = find_index()
    data = json.loads(idx_path.read_text(encoding="utf-8"))
    q = args.query.lower()

    hits = []
    for item in data.get("entries", []):
        hay = " ".join([
            item.get("title", ""),
            item.get("category", ""),
            " ".join(item.get("tags", [])),
            item.get("prompt_preview", ""),
        ]).lower()
        if q in hay:
            hits.append(item)

    print(f"Found {len(hits)} match(es) for '{args.query}' (showing top {min(args.limit, len(hits))}):\n")
    for i, h in enumerate(hits[: args.limit], 1):
        print(f"[{i}] {h['title']} ({h['char_length']} chars)")
        print(f"    Category: {h['collection']} / {h['category']} | Tags: {', '.join(h.get('tags', [])) or '-'}")
        print(f"    File:     {h['file']}")
        print(f"    Preview:  {h['prompt_preview'][:140]}...\n")


if __name__ == "__main__":
    main()
