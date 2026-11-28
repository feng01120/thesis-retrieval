#!/usr/bin/env python3
"""把 PubScholar 结果页的页面文本解析成题录 CSV。

用法:
    python parse_records.py input.txt output.csv

input.txt 为 bu.get_page_text() 抓到的结果页原始文本（UTF-8）。
输出列：序号, 题名, 作者, 来源, 年份, 关键词, 摘要, 原文链接
解析失败的条目会保留题名并把原文链接标为“仅题录”。
"""
from __future__ import annotations

import csv
import re
import sys

NOISE = {"引用", "翻译", "展开"}
YEAR = re.compile(r"(19|20)\d{2}")


def split_blocks(text: str) -> list[list[str]]:
    blocks: list[list[str]] = []
    cur: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if re.fullmatch(r"\d+\.", line):
            if cur:
                blocks.append(cur)
            cur = [line]
        elif cur:
            cur.append(line)
    if cur:
        blocks.append(cur)
    return blocks


def parse_block(lines: list[str]) -> dict | None:
    idx = lines[0].rstrip(".")
    body = [x for x in lines[1:] if x and x not in NOISE]
    if not body:
        return None

    title = body[0].lstrip("、").strip()
    title = re.sub(r"\s*展开$", "", title)

    authors = ""
    source = ""
    abstract = ""
    keywords: list[str] = []
    link = ""
    year = ""

    # 来源行：含《…》且含年份
    src_i = None
    for i, line in enumerate(body):
        if "《" in line and "》" in line and YEAR.search(line):
            src_i = i
            break

    if src_i is not None:
        if src_i >= 2:
            authors = body[1]
        source = body[src_i]
        m = YEAR.search(source)
        year = m.group(0) if m else ""
        rest = body[src_i + 1 :]
    else:
        if len(body) >= 2 and "《" not in body[1]:
            authors = body[1]
        rest = body[1:]

    # 摘要 → 关键词 → 原文链接 三段式
    state = "abstract"
    abstract_parts: list[str] = []
    for line in rest:
        if line.startswith("关键词"):
            state = "kw"
            continue
        if line.startswith("原文链接"):
            state = "link"
            continue
        if state == "kw":
            keywords.append(line)
        elif state == "link":
            if not link:
                link = line
        else:
            abstract_parts.append(re.sub(r"\s*展开$", "", line))
    abstract = " ".join(p for p in abstract_parts if p).strip()

    if not link:
        link = "仅题录"

    return {
        "序号": idx,
        "题名": title,
        "作者": authors,
        "来源": source,
        "年份": year,
        "关键词": "；".join(keywords),
        "摘要": abstract,
        "原文链接": link,
    }


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        text = f.read()

    rows = [r for r in (parse_block(b) for b in split_blocks(text)) if r]
    fields = ["序号", "题名", "作者", "来源", "年份", "关键词", "摘要", "原文链接"]
    with open(dst, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} 条题录 -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
