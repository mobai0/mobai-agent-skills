#!/bin/bash
# 用法: search.sh "歌名 歌手" [条数]  —— 只搜元数据，不下载
Q="$1"; N="${2:-5}"
exec <本地venv> --no-playlist --flat-playlist \
  --print "%(title)s | %(channel,uploader)s | %(duration_string)s | https://www.youtube.com/watch?v=%(id)s" \
  "ytsearch${N}:${Q}"
