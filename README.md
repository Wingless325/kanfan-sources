# 看番源仓库 · kanfan-sources

> 看番（KanFan）的远程源索引。应用启动后在「源管理 → 从 GitHub 更新源」读取本仓库的 [`index.json`](index.json)，拉取正版平台入口与声明式规则源。

仓库地址：<https://github.com/Wingless325/kanfan-sources>

## 一键接入

在看番 Windows 版的 **源管理** 页点击 **「从 GitHub 更新源」** 即可。应用按以下顺序尝试三个镜像，任意一个成功即可：

1. `https://raw.githubusercontent.com/Wingless325/kanfan-sources/main/...`
2. `https://cdn.jsdelivr.net/gh/Wingless325/kanfan-sources@main/...`（国内网络通常更稳）
3. GitHub Contents API（`https://api.github.com/repos/.../contents/...`，Base64 解码）

同步时会记录版本号、更新时间与镜像来源；如果你之前手动停用了某个源，再次更新不会擅自把它重新启用。

## 里面有什么

```text
index.json                    # 总索引：官方入口 + 规则源清单 + 版本号
sources/
  novel/wikisource_zh.json    # 可直接使用：中文维基文库（公有领域/自由许可）
  feed/kanfan_showcase.json   # 可直接使用：看番原创短片在线源
  novel/template_novel.json   # 编写模板（默认停用）
  video/template_video.json   # 编写模板（默认停用）
  feed/template_feed.json     # 编写模板（默认停用）
feeds/showcase.json           # 在线短片播放清单
videos/demo1.mp4 ~ demo5.mp4  # 原创渐变短片（540×960，6 秒，ffmpeg 本地生成）
schema/                       # JSON Schema
scripts/validate.py           # 本地/CI 校验脚本
```

### 正版平台入口（11 个）

动画：哔哩哔哩、爱奇艺、腾讯视频、优酷、芒果TV、AcFun、木棉花 Muse TW、Ani-One、巴哈姆特動畫瘋。  
小说：起点读书、番茄小说。

这些条目只保存官网地址和搜索 URL 模板；看番在系统浏览器里打开对应站内搜索，不抓取付费/登录内容，也不内置任何盗版片源。

### 规则源

| id | 类型 | 状态 | 说明 |
| --- | --- | --- | --- |
| `wikisource_zh` | novel | 启用 | 中文维基文库：`search` → `detail.toc (.ws-summary ul a)` → `.mw-parser-output` 正文 |
| `kanfan_showcase` | feed | 启用 | 读取本仓库 `feeds/showcase.json`，播放 jsDelivr 上的原创短片 |
| `template_*` | novel/video/feed | 停用 | 最小可用模板，复制后改成自己的规则 |

### AnimeFlow 兼容源包（21 个）

`animeflow/index.json` 是看番为 **AnimeFlow** 插件格式做的运行时源包，全部 21 个源随主索引一次同步进入「源管理」：

- 20 个来自 [openAnimeFlow/animeFlow-assets](https://github.com/openAnimeFlow/animeFlow-assets) 的 `plugins/`，原始文件完整保存在 `animeflow/plugins/`，未经改写。
- 1 个 `af_xfdmnext` 来自 [openAnimeFlow/AnimeFlow](https://github.com/openAnimeFlow/AnimeFlow) 内置的 `assets/plugins/xfdmnext.json`。
- 看番通过 `AnimeFlowEngine` 兼容 API 1/3 的 XPath 规则与 API 2 的 JSON 规则；只读取公开 HTML/JSON，并尝试从播放页提取 m3u8/mp4 直链。
- AnimeFlow 原版对部分源使用内嵌浏览器嗅探视频地址；看番 Windows 桌面端不内置 WebView/无头浏览器，因此这类源可能能搜到、能选到集，但无法直接拿到直链。受验证码、登录、地区限制或站点改版影响的源也会失败并给出提示。
- 第三方插件配置的兼容性不构成对可用性、合法性或内容授权的承诺；只使用你所在地区有权访问的来源。若上游插件更新，重新跑 `scripts/build_animeflow_pack.py` 生成源包；看番端再次「从 GitHub 更新源」即可。

#### 实测结果（2026-12-25，看番 Windows 2.1 AnimeFlowEngine，关键词「海贼王」）

| 阶段 | 通过数 | 说明 |
| --- | --- | --- |
| 同步进入源管理 | 21 / 21 | 看番「从 GitHub 更新源」后出现 21 个 AnimeFlow 兼容视频源 |
| 搜索到结果 | 14 / 21 | 7 个受反爬/验证码/超时/站点改版影响，详见结果表 |
| 解析到选集 | 12 / 21 | 搜索成功的 14 个里有 2 个详情页超时 |
| 解析到可直连的播放地址 | 4 / 12 | `akianime`、`Fantuan`、`girigiri愛動漫`、`MX动漫`；其余播放页依赖 AnimeFlow 原版的内嵌浏览器嗅探或专有播放器 |

桌面端已在 UI 里实测 `MX动漫` 的「搜索 → 选番 → 选集 → 拿到播放直链」全流程；并在 `girigiri愛動漫` 上实测了视频真实起播（《海贼王女》chs · 01，mpv 原生播放器）。

完整逐源结果与失败原因见 [docs/animeflow-sources.md](docs/animeflow-sources.md)。

## 规则源格式

`kind` 只能是 `novel`、`video`、`feed` 之一；顶层就是一份可独立导入看番的 JSON。

- **novel**：`baseUrl` + `search{url,list,title,href,cover,author,intro}` + `detail{toc,chapterTitle,chapterHref}` + `chapter{content}`
- **video**：`baseUrl` + `search{...}` + `detail{episodes,episodeTitle,episodeHref}` + `play{selector,regex}`
- **feed**：`baseUrl` + `feed{url,format,list,id,title,author,description,cover,play}`

选择器支持 `CSS选择器` 与 `CSS选择器@属性`（如 `img@src`、`a@href`、`@href` 表示当前元素属性）；`{keyword}`、`{page}` 为占位符。

## 投稿与审核

1. **只接受** 公有领域、自由许可（CC / MIT / 公有领域）、你拥有版权的作品，或官方公开 API / RSS 且不绕过登录与付费的规则。
2. **不接受** 盗版采集、付费墙绕过、DRM 破解、登录态爬取、真人隐私内容、或会破解验证码的规则。
3. 新源放进 `sources/<kind>/<id>.json`，并在 `index.json` 的 `sources` 中登记；默认 `enabled: false` 便于审核，确认可公开使用后再启用。
4. 本地跑 `python scripts/validate.py` 或提交 PR，由 GitHub Actions 自动校验格式与选择器语法。

## 许可

规则文件、索引、文档与原创短片均以 MIT 许可发布，详见 [LICENSE](LICENSE)。各被指向站点的内容归其原权利人所有。
