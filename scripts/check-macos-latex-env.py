#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

REQUIRED_COMMANDS = {
    "xelatex": "MacTeX 未安装，或 /Library/TeX/texbin 尚未加入 PATH。",
    "bibtex": "BibTeX 未安装，通常和 MacTeX 一起提供。",
    "make": "请先安装 Command Line Tools 或其他提供 make 的开发工具。",
    "code": "VS Code 命令行未启用，可在 VS Code 中执行 “Shell Command: Install 'code' command in PATH”。",
}

REQUIRED_FONTS = [
    "Times New Roman",
    "SimSun",
    "SimHei",
    "STXingkai",
    "STKaiti",
]

REQUIRED_ENTRIES = [
    "Makefile",
    ".vscode/settings.json",
    "sample-bachelor.tex",
]

TEX_BIN = Path("/Library/TeX/texbin")


def check_commands() -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []
    for command, hint in REQUIRED_COMMANDS.items():
        path = shutil.which(command)
        results.append((command, path is not None, path or hint))
    return results


def load_installed_fonts() -> tuple[set[str], str | None]:
    try:
        raw = subprocess.check_output(
            ["system_profiler", "SPFontsDataType", "-json"],
            stderr=subprocess.STDOUT,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        return set(), str(exc)

    data = json.loads(raw)
    installed: set[str] = set()
    for item in data.get("SPFontsDataType", []):
        name = item.get("_name")
        if name:
            installed.add(name.lower())
        for typeface in item.get("typefaces", []):
            typeface_name = typeface.get("_name")
            if typeface_name:
                installed.add(typeface_name.lower())
    return installed, None


def check_fonts() -> tuple[list[tuple[str, bool]], str | None]:
    installed, error = load_installed_fonts()
    if error:
        return [], error
    results: list[tuple[str, bool]] = []
    for font in REQUIRED_FONTS:
        present = any(font.lower() in item for item in installed)
        results.append((font, present))
    return results, None


def check_entries(repo_root: Path) -> list[tuple[str, bool]]:
    return [(entry, (repo_root / entry).exists()) for entry in REQUIRED_ENTRIES]


def print_section(title: str) -> None:
    print(f"\n== {title} ==")


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent

    print("BUAAthesis macOS 本地环境检查")
    print(f"仓库路径: {repo_root}")

    command_results = check_commands()
    print_section("命令检查")
    missing_commands = []
    for command, ok, detail in command_results:
        status = "OK" if ok else "MISSING"
        print(f"[{status}] {command}: {detail}")
        if not ok:
            missing_commands.append(command)

    if "xelatex" in missing_commands and TEX_BIN.exists():
        print(f"提示: 检测到 {TEX_BIN} 存在，可将它加入 PATH 后重试。")

    print_section("字体检查")
    font_results, font_error = check_fonts()
    missing_fonts = []
    if font_error:
        print(f"[WARN] 无法读取系统字体信息: {font_error}")
        print("请手动确认 Times New Roman、SimSun、SimHei、STXingkai、STKaiti 是否已安装。")
    else:
        for font, ok in font_results:
            status = "OK" if ok else "MISSING"
            print(f"[{status}] {font}")
            if not ok:
                missing_fonts.append(font)

    print_section("仓库入口检查")
    missing_entries = []
    for entry, ok in check_entries(repo_root):
        status = "OK" if ok else "MISSING"
        print(f"[{status}] {entry}")
        if not ok:
            missing_entries.append(entry)

    print_section("建议")
    if not missing_commands and not missing_fonts and not missing_entries:
        print("环境检查通过，可以先执行 `make bachelor`，再回到 VS Code 验证保存自动编译。")
        return 0

    if missing_commands:
        print("1. 先补齐缺失命令，优先安装 MacTeX，并确认 PATH 已生效。")
    if missing_fonts:
        print("2. 将缺失字体安装到 `~/Library/Fonts`，然后重新打开 VS Code 和终端。")
    if missing_entries:
        print("3. 仓库入口文件缺失，请先确认当前仓库内容是否完整。")

    print("4. 完成后重新运行 `python3 scripts/check-macos-latex-env.py`。")
    return 1


if __name__ == "__main__":
    sys.exit(main())
