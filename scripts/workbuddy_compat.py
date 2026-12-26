#!/usr/bin/env python3
"""Render the canonical Agent Skills sources for WorkBuddy."""

from __future__ import annotations

import json
import re


AUTHOR = "YUYESHEJI"

WORKBUDDY_METADATA = {
    "liuyao": {
        "display_name": "六爻",
        "display_name_en": "Liuyao Divination",
        "description_zh": "六爻起卦、排盘核盘与断卦。",
        "description_en": (
            "Cast, verify, and interpret Liuyao hexagram charts."
        ),
    },
    "bazi": {
        "display_name": "八字",
        "display_name_en": "BaZi Four Pillars",
        "description_zh": "四柱八字排盘、格局与运势主线判断。",
        "description_en": (
            "Build Four Pillars charts and assess structure and luck cycles."
        ),
    },
    "ziwei": {
        "display_name": "紫微",
        "display_name_en": "Zi Wei Dou Shu",
        "description_zh": "紫微斗数排盘、星曜格局与流年四化。",
        "description_en": (
            "Build Zi Wei charts and read star patterns and annual transformations."
        ),
    },
    "qimen": {
        "display_name": "奇门",
        "display_name_en": "Qi Men Dun Jia",
        "description_zh": "奇门遁甲起局、盘面要素与用神判断。",
        "description_en": (
            "Cast Qi Men charts and evaluate palaces, stems, and question focus."
        ),
    },
}

FRONTMATTER = re.compile(r"\A---\n(?P<header>[\s\S]*?)\n---\n(?P<body>[\s\S]*)\Z")
REFERENCE_LINK = re.compile(r"\[[^\]]+\]\((references/[^)]+)\)")


def yaml_string(value: str) -> str:
    """Return a JSON string, which is also a valid YAML scalar."""
    return json.dumps(value, ensure_ascii=False)


def frontmatter_value(header: str, field: str) -> str:
    match = re.search(rf"^{re.escape(field)}:\s*(.+)$", header, flags=re.MULTILINE)
    if not match:
        raise ValueError(f"canonical SKILL.md is missing {field}")
    return match.group(1).strip()


def render_workbuddy_skill(skill_name: str, canonical: str, version: str) -> str:
    """Add WorkBuddy metadata and its explicit @references syntax."""
    if skill_name not in WORKBUDDY_METADATA:
        raise ValueError(f"unsupported WorkBuddy skill: {skill_name}")

    parsed = FRONTMATTER.fullmatch(canonical)
    if not parsed:
        raise ValueError(f"{skill_name}: malformed SKILL.md frontmatter")

    header = parsed.group("header")
    if frontmatter_value(header, "name") != skill_name:
        raise ValueError(f"{skill_name}: frontmatter name does not match directory")

    description = frontmatter_value(header, "description")
    metadata = WORKBUDDY_METADATA[skill_name]
    body = REFERENCE_LINK.sub(lambda match: f"@{match.group(1)}", parsed.group("body"))

    fields = (
        ("name", skill_name),
        ("display_name", metadata["display_name"]),
        ("display_name_en", metadata["display_name_en"]),
        ("description", description),
        ("description_zh", metadata["description_zh"]),
        ("description_en", metadata["description_en"]),
        ("version", version),
        ("author", AUTHOR),
        ("allowed-tools", "Read, Bash"),
    )
    rendered_header = "\n".join(f"{key}: {yaml_string(value)}" for key, value in fields)
    return f"---\n{rendered_header}\n---\n{body}"
