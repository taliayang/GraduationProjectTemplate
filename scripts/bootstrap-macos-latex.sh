#!/usr/bin/env bash

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ZPROFILE="${HOME}/.zprofile"
TEXBIN_LINE='export PATH="/Library/TeX/texbin:$PATH"'

require_command() {
    local command="$1"
    local hint="$2"
    if ! command -v "${command}" >/dev/null 2>&1; then
        echo "${hint}" >&2
        exit 1
    fi
}

append_texbin_path() {
    touch "${ZPROFILE}"
    if ! grep -Fq "${TEXBIN_LINE}" "${ZPROFILE}"; then
        printf '\n%s\n' "${TEXBIN_LINE}" >> "${ZPROFILE}"
        echo "已写入 ${ZPROFILE}"
    else
        echo "${ZPROFILE} 已包含 TeX PATH"
    fi
}

install_mactex() {
    if command -v xelatex >/dev/null 2>&1; then
        echo "检测到 xelatex，跳过 MacTeX 安装"
        return
    fi

    require_command "brew" "未检测到 Homebrew，请先安装 Homebrew 后再运行此脚本。"
    brew install --cask mactex-no-gui
}

install_fonts() {
    bash "${REPO_ROOT}/scripts/install-macos-required-fonts.sh"
}

main() {
    install_mactex
    append_texbin_path

    if [[ "${1:-}" == "--with-fonts" ]]; then
        install_fonts
    else
        echo "如需自动安装中文字体，请运行："
        echo "bash scripts/bootstrap-macos-latex.sh --with-fonts"
    fi

    echo "请重新打开终端后运行："
    echo "python3 scripts/check-macos-latex-env.py"
}

main "$@"
