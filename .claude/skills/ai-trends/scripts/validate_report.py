#!/usr/bin/env python3
"""报告结构回归校验：固定栏目、表头与概念条目字段不得被性能优化改动。

只校验结构契约，不校验事实内容；事实真实性由 evidence.jsonl 与链接检查负责。

用法：
    python3 validate_report.py --file ai-trends/2026-11-30.md
"""

from __future__ import annotations

import argparse
import re
import sys

# 固定 H2 栏目，顺序即模板顺序。
REQUIRED_H2 = [
    "摘要",
    "本期最值得关注",
    "概念与研究",
    "开发范式",
    "社区热点",
    "方法与技术",
    "产品与应用",
    "行业与生态",
    "AI 安全与合规",
    "政策与监管",
    "硬件与基础设施",
    "基础模型",
    "新发现的数据源",
    "主要数据来源",
]

# 固定 H3 子栏目：父栏目 -> 子栏目列表。
REQUIRED_H3 = {
    "开发范式": ["GitHub Trending AI 项目", "Agent Skills 生态"],
    "产品与应用": ["重大模型发布", "产品动态"],
    "行业与生态": ["重大收购与合作", "安全事件与争议"],
    "AI 安全与合规": ["安全研究", "治理动态"],
    "基础模型": ["开放模型生态", "封闭模型动态"],
}

# 固定表头：栏目名 -> 列名列表（按模板顺序）。
TABLE_SCHEMAS = {
    "概念与研究": ["术语", "成熟度", "来源", "核心摘要"],
    "GitHub Trending AI 项目": ["项目", "总 Stars", "本周新增", "核心特性"],
    "Agent Skills 生态": ["技能", "描述", "来源"],
    "社区热点": ["标题", "来源", "日期", "摘要"],
    "方法与技术": ["类型", "标题", "来源", "领域", "摘要"],
    "重大模型发布": ["模型", "机构", "日期", "亮点", "来源"],
    "产品动态": ["产品/功能", "公司", "摘要", "来源"],
    "重大收购与合作": ["事件", "公司", "摘要", "来源"],
    "安全事件与争议": ["事件", "涉及方", "摘要", "来源"],
    "安全研究": ["研究/事件", "机构", "摘要", "来源"],
    "治理动态": ["动态", "地区", "摘要", "来源"],
    "政策与监管": ["政策/报告", "机构", "摘要", "来源"],
    "硬件与基础设施": ["发布", "公司", "摘要", "来源"],
    "开放模型生态": ["模型", "Stars", "机构", "备注", "来源"],
    "封闭模型动态": ["模型", "公司", "动态", "来源"],
}

# 概念条目的固定字段。
CONCEPT_FIELDS = ["定义", "起源追溯", "提出背景", "使用场景", "交叉验证", "争议与质疑", "相关链接"]

EMPTY_PLACEHOLDER = "本期无可靠新增"


def parse_headings(lines: list[str]) -> list[tuple[int, int, str]]:
    """返回 (行号, 级别, 标题文本)。"""
    headings = []
    in_fence = False
    for index, line in enumerate(lines):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            headings.append((index, len(match.group(1)), match.group(2)))
    return headings


def section_end(headings: list[tuple[int, int, str]], position: int, total_lines: int) -> int:
    """当前标题作用域的结束行：下一个同级或更高级标题。"""
    line_no, level, _ = headings[position]
    for next_line, next_level, _ in headings[position + 1 :]:
        if next_level <= level:
            return next_line
    return total_lines


def table_columns(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def main() -> int:
    parser = argparse.ArgumentParser(description="校验 ai-trends 报告的固定结构契约")
    parser.add_argument("--file", required=True)
    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8") as handle:
        lines = handle.read().splitlines()

    headings = parse_headings(lines)
    problems: list[str] = []

    h2_titles = [title for _, level, title in headings if level == 2]
    for required in REQUIRED_H2:
        if required not in h2_titles:
            problems.append(f"缺少固定栏目：## {required}")

    for parent, children in REQUIRED_H3.items():
        for position, (line_no, level, title) in enumerate(headings):
            if level != 2 or title != parent:
                continue
            end = section_end(headings, position, len(lines))
            present = [
                child_title
                for child_line, child_level, child_title in headings
                if line_no < child_line < end and child_level == 3
            ]
            for child in children:
                if child not in present:
                    problems.append(f"## {parent} 下缺少固定子栏目：### {child}")

    for position, (line_no, level, title) in enumerate(headings):
        if title not in TABLE_SCHEMAS:
            continue
        end = section_end(headings, position, len(lines))
        body = lines[line_no + 1 : end]
        table_header = next((row for row in body if row.lstrip().startswith("|")), None)
        if table_header is None:
            problems.append(f"栏目「{title}」缺少表格")
            continue
        actual = table_columns(table_header)
        expected = TABLE_SCHEMAS[title]
        if actual != expected:
            problems.append(f"栏目「{title}」表头被改动：期望 {expected}，实际 {actual}")
        data_rows = [
            row
            for row in body
            if row.lstrip().startswith("|") and not re.match(r"^\s*\|[\s:\-|]+\|\s*$", row)
        ][1:]
        if not data_rows and EMPTY_PLACEHOLDER not in "\n".join(body):
            problems.append(f"栏目「{title}」无条目时必须写“{EMPTY_PLACEHOLDER}”")

    # 概念条目字段校验：概念与研究下的每个 H3 都是一个概念。
    for position, (line_no, level, title) in enumerate(headings):
        if level != 2 or title != "概念与研究":
            continue
        end = section_end(headings, position, len(lines))
        for concept_line, concept_level, concept_title in headings:
            if not (line_no < concept_line < end and concept_level == 3):
                continue
            concept_position = next(
                i for i, item in enumerate(headings) if item[0] == concept_line
            )
            concept_end = section_end(headings, concept_position, len(lines))
            body = "\n".join(lines[concept_line + 1 : concept_end])
            for field in CONCEPT_FIELDS:
                if f"**{field}**" not in body:
                    problems.append(f"概念「{concept_title}」缺少固定字段：{field}")

    if problems:
        for problem in problems:
            print(f"INVALID {problem}")
        return 1
    print(f"OK {args.file}：固定栏目、表头与概念条目字段均符合模板契约")
    return 0


if __name__ == "__main__":
    sys.exit(main())
