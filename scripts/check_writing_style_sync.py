#!/usr/bin/env python3
"""Check that the writing skills agree on the writing-style archive format and metadata rules.

Run from the repository root: python3 scripts/check_writing_style_sync.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PLAYBOOKS = ("article", "tweet", "voiceover")
FORMAT_SOURCE = SKILLS / "writing-style-learn" / "references" / "archive-format.md"
FORMAT_COPY = SKILLS / "writing-style-setup" / "references" / "archive-format.md"
CREATED_FILES = [
    "index.md",
    "style.md",
    "genres/article/default.md",
    "genres/tweet/default.md",
    "candidates.md",
]
STYLE_GROUPS = ["作者与读者", "口头习惯", "标点和排版", "讲事和解释", "禁用词表"]
DEFAULT_SECTIONS = ["结构", "讲事和解释", "排版", "固定表达", "类型", "范文"]
USAGE_SECTIONS = STYLE_GROUPS + ["结构", "排版", "固定表达"]
OLD_NAMES = [
    "voice.md",
    "samples.md",
    "pending.md",
    "archive.md",
    "待提炼",
    "体裁卡",
    "篇型",
    "术语表",
    "常用结构",
    "标题括号",
    "history.jsonl",
    "MUST",
    "SHOULD",
    "MAY",
    "## 语气",
    "write-article",
    "write-tweet",
]

errors = []


def skill_text(skill):
    return (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")


def setup_usage():
    match = re.search(r"## 使用说明\n\n(.*?)\n```", skill_text("writing-style-setup"), re.S)
    if not match:
        errors.append("writing-style-setup: index.md template lacks「使用说明」")
        return None
    return match.group(1).strip()


def style_section(skill):
    match = re.search(r"^## 风格档案\n(.*?)(?=^## )", skill_text(skill), re.S | re.M)
    if not match:
        errors.append(f"{skill}: missing「风格档案」section")
        return ""
    return match.group(1)


def check_writer():
    write_dir = SKILLS / "write"
    if not (write_dir / "SKILL.md").exists():
        errors.append("skills/write/SKILL.md: missing")
        return
    section = style_section("write")
    for token in ["index.md", "「使用说明」", "candidates.md", "genres/", "待整理"]:
        if token not in section:
            errors.append(f"write:「风格档案」does not point to {token}")
    if "\n1. " in section:
        errors.append("write:「风格档案」copies the usage steps; point to index.md instead")
    full_text = skill_text("write")
    for pb in PLAYBOOKS:
        pb_path = write_dir / "references" / "playbooks" / f"{pb}.md"
        if not pb_path.exists():
            errors.append(f"{pb_path.relative_to(ROOT)}: missing")
        if f"references/playbooks/{pb}.md" not in full_text:
            errors.append(f"write/SKILL.md: does not link to references/playbooks/{pb}.md")
        if f"genres/{pb}/" not in full_text:
            errors.append(f"write/SKILL.md: does not mention genres/{pb}/")


def check_setup():
    setup = skill_text("writing-style-setup")
    step3 = setup.split("## 3. 建档案", 1)[-1].split("## 4.", 1)[0]
    for name in CREATED_FILES:
        if name not in step3:
            errors.append(f"writing-style-setup: step 3 does not create {name}")
    if "references/archive-format.md" not in step3:
        errors.append("writing-style-setup: step 3 does not point to references/archive-format.md")
    for heading in ("## 留观", "## 待整理"):
        if heading not in step3:
            errors.append(f"writing-style-setup: step 3 does not mention {heading}")


def check_format():
    for path in (FORMAT_SOURCE, FORMAT_COPY):
        if not path.exists():
            errors.append(f"{path.relative_to(ROOT)}: missing")
            return
    source = FORMAT_SOURCE.read_text(encoding="utf-8")
    if FORMAT_COPY.read_text(encoding="utf-8") != source:
        errors.append(
            f"{FORMAT_COPY.relative_to(ROOT)} differs from {FORMAT_SOURCE.relative_to(ROOT)}; "
            "edit the learn copy, then copy it to setup"
        )
    for name in STYLE_GROUPS + DEFAULT_SECTIONS + ["candidates.md"]:
        if f"## {name}" not in source:
            errors.append(f"archive-format.md: lacks「## {name}」")

    code_blocks = re.findall(r"```markdown\n(.*?)\n```", source, re.S)
    for block in code_blocks:
        for name in USAGE_SECTIONS:
            for m in re.finditer(rf"^## {re.escape(name)}[ \t]*$", block, re.M):
                tail = block[m.end():]
                if not tail.startswith("\n\n用法："):
                    errors.append(f"archive-format.md: skeleton「## {name}」must be followed by a blank line and「用法：」")

    pos_watch = source.find("## 留观")
    pos_todo = source.find("## 待整理")
    if pos_watch == -1 or pos_todo == -1:
        errors.append("archive-format.md: candidates.md skeleton lacks「## 留观」or「## 待整理」")
    elif pos_watch > pos_todo:
        errors.append("archive-format.md:「## 留观」must come before「## 待整理」so appends land in 待整理")


def check_learn():
    learn = skill_text("writing-style-learn")
    for name in ["references/archive-format.md", "candidates.md", "examples/", "## 留观", "## 待整理"]:
        if name not in learn:
            errors.append(f"writing-style-learn: does not mention「{name}」")


def check_old_names():
    for skill in ("write", "writing-style-setup", "writing-style-learn", "writing-ai-check"):
        skill_dir = SKILLS / skill
        if not skill_dir.exists():
            continue
        paths = [skill_dir / "SKILL.md", *skill_dir.rglob("references/**/*.md")]
        for path in paths:
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            for name in OLD_NAMES:
                if name in text:
                    errors.append(f"{path.relative_to(ROOT)}: still uses old name「{name}」")


def check_frontmatter_and_policy():
    for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
        skill_dir = skill_md.parent
        text = skill_md.read_text(encoding="utf-8")
        m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"{skill_md.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        fm = m.group(1)
        for field in ("name:", "description:", "license:", "author:", "version:"):
            if field not in fm:
                errors.append(f"{skill_md.relative_to(ROOT)}: frontmatter missing {field}")
        if not re.search(r'version:\s*"[^"]+"', fm):
            errors.append(f"{skill_md.relative_to(ROOT)}: metadata.version must be a quoted string")
        disable_implicit = bool(re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M))
        openai_yaml = skill_dir / "agents" / "openai.yaml"
        if openai_yaml.exists():
            yaml_text = openai_yaml.read_text(encoding="utf-8")
            allow_match = re.search(r"allow_implicit_invocation:\s*(true|false)", yaml_text)
            if allow_match:
                allow_implicit = allow_match.group(1) == "true"
                if disable_implicit == allow_implicit:
                    errors.append(
                        f"{skill_dir.name}: SKILL.md disable-model-invocation ({disable_implicit}) "
                        f"conflicts with openai.yaml allow_implicit_invocation ({allow_implicit})"
                    )


usage = setup_usage()
if usage and "「用法」" not in usage:
    errors.append("writing-style-setup:「使用说明」does not point to the「用法」line of each section")
check_writer()
check_setup()
check_format()
check_learn()
check_old_names()
check_frontmatter_and_policy()

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("writing style format in sync")
