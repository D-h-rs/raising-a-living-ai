#!/usr/bin/env python3
"""检查记忆文件的小毛病：重复行、过长文件、禁令式措辞。

用法: python3 check-memory.py MEMORY.md [更多文件...]
"""
import sys
from pathlib import Path

BAN_WORDS = ["禁止", "不许", "绝对不能", "永远不要", "严禁"]


def check(path: Path) -> list[str]:
    issues = []
    lines = path.read_text(encoding="utf-8").splitlines()
    seen: dict[str, int] = {}
    for i, line in enumerate(lines, 1):
        text = line.strip()
        if len(text) > 20:
            if text in seen:
                issues.append(f"{path}:{i} 与第 {seen[text]} 行重复")
            seen[text] = i
        for word in BAN_WORDS:
            if word in text:
                issues.append(f"{path}:{i} 出现禁令式措辞「{word}」，考虑改记方法")
                break
    if len(lines) > 300:
        issues.append(f"{path} 共 {len(lines)} 行，太长了，考虑拆分")
    return issues


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    all_issues: list[str] = []
    for name in sys.argv[1:]:
        all_issues += check(Path(name))
    print("\n".join(all_issues) if all_issues else "没发现问题。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
