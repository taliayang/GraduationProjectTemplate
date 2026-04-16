#!/usr/bin/env bash

set -euo pipefail

FONT_DIR="${HOME}/Library/Fonts"
TMP_DIR="$(mktemp -d)"

cleanup() {
    rm -rf "${TMP_DIR}"
}

trap cleanup EXIT

mkdir -p "${FONT_DIR}"

download_font() {
    local url="$1"
    local filename="$2"
    curl -L --fail --output "${TMP_DIR}/${filename}" "${url}"
    cp "${TMP_DIR}/${filename}" "${FONT_DIR}/${filename}"
    echo "installed ${filename}"
}

# download_font "https://github.com/dolbydu/font/raw/master/unicode/SimSun.ttc" "SimSun.ttc"
# download_font "https://github.com/dolbydu/font/raw/master/unicode/SimHei.ttf" "SimHei.ttf"
download_font "https://github.com/dolbydu/font/raw/master/unicode/STXingkai.TTF" "STXingkai.TTF"
download_font "https://github.com/dolbydu/font/raw/master/unicode/STKaiti.TTF" "STKaiti.TTF"

echo "字体已复制到 ${FONT_DIR}"
echo "请重新打开 VS Code 和终端后，再运行环境检查脚本。"
