#!/bin/bash
# 用法: download.sh <公开链接> —— 下载最佳音频到 <输出目录>
exec <本地venv> -f bestaudio --extract-audio --audio-format mp3 --audio-quality 0 \
  --embed-metadata --embed-thumbnail \
  -o <输出目录>)s.%(ext)s" "$1"
