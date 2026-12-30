# free-music · 免费音乐

用户说歌名、歌手、心情/场景（如「来首晴天」「适合打球的歌」「睡前轻音乐」），或不想开音乐会员想找免费音乐资源时使用。

## 工具（已装好，只用官方源）

- yt-dlp 2026.12.12（官方仓库 yt-dlp/yt-dlp，约21.8万星，Unlicense；PyPI 官方包 `yt-dlp[default]`）
- venv：`<本地venv>`，命令 `<本地venv>`
- ffmpeg 系统已装（转 mp3 用）
- spotDL（约2.7万星，MIT）**未装**：依赖太重（fastapi/uvicorn/spotipy 等一串），且核心也是 yt-dlp 匹配 YouTube，yt-dlp 已够用；用户明确要 Spotify 歌单导入时再装。

## 用法

搜索（只查元数据，不下载）：
```sh
~/workspace/custom-skills/free-music/scripts/search.sh "周杰伦 晴天 official audio" 5
# 等价于 yt-dlp --flat-playlist --print ... "ytsearch5:<关键词>"
```
B站源：`yt-dlp --flat-playlist "bilisearch5:<关键词>"`（偶有超时，重试一次；flat 模式标题可能为 NA，需再查单个链接元数据）。

下载音频（用户明确要下载/离线听时才下）：
```sh
~/workspace/custom-skills/free-music/scripts/download.sh <公开链接>
# 输出到 <输出目录>，mp3 + 封面 + 元数据，交付时发文件链接
```

## 规则

- 只用公开免费源（YouTube/B站等公开视频、官方频道优先，搜时加 official audio/MV）。
- 不绕付费墙、不抓会员曲库、不破解 DRM、不下盗版站资源。
- 默认先给可播放链接让用户点开听；下载只在用户要求时做，不批量下整张专辑/歌单。
- 心情/场景请求：先把心情翻成搜索词（如 lofi、workout playlist），给 3–5 首带链接，说明来源。
- 找不到或源站拦截时如实说，换关键词或换源（YouTube↔B站）再试，不编造链接。

## 限制（先说清）

- 音质、曲库不如会员：个别歌只有 MV/歌词版/翻唱，时长可能对不上原曲。
- YouTube 在国内网络需代理，用户手机点开链接可能打不开；这时优先给 B站源或下载音频交付。
- 本机出口代理的 CA 已并入 venv 的 certifi（`<本地venv>` 备份）；yt-dlp 升级重装后若报 CERTIFICATE_VERIFY_FAILED，把该文件覆盖回 venv 的 certifi/cacert.pem。
- 升级：`<本地venv> install -U "yt-dlp[default]"` 后重做上一条 CA 覆盖。

## 实测记录

- 2026-12-24 安装 yt-dlp 2026.12.12，搜索「周杰伦 晴天 official audio」返回官方 MV 等 3 条（时长/频道/链接齐全），未下载整首；「lofi hip hop radio」搜索正常；B站 bilisearch 首次超时、重试可返回链接。
