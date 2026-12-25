# 看番源仓库 · kanfan-sources

> 看番（KanFan）的远程源索引。应用启动后在「源管理 → 从 GitHub 选择源...」读取本仓库的 [`index.json`](index.json)，按需勾选并同步正版平台入口与声明式规则源。

仓库地址：<https://github.com/Wingless325/kanfan-sources>

## 一键接入

在看番 Windows 版的 **源管理** 页点击 **「从 GitHub 选择源...」** 打开源选择器。应用先按以下顺序尝试三个镜像读取 `index.json`，任意一个成功即可：

1. `https://raw.githubusercontent.com/Wingless325/kanfan-sources/main/...`
2. `https://cdn.jsdelivr.net/gh/Wingless325/kanfan-sources@main/...`（国内网络通常更稳）
3. GitHub Contents API（`https://api.github.com/repos/.../contents/...`，Base64 解码）

选择器按「全部 / 视频源 / 小说源 / 短片源」展示每个源的分类、名称和说明；只下载你勾选的规则 JSON，未勾选的本地源不会被改动，新的源需要手动勾选（或点「全选本类」）才会加入。同步时会记录版本号、更新时间与镜像来源；如果你之前手动停用了某个源，再次更新不会擅自把它重新启用。已内置的示例/模板源可以在选择器里取消并删除，也可随时重新勾选。旧版 AnimeFlow 兼容源包（`af_*`）不会出现在选择器中。

## 里面有什么

```text
index.json                    # 总索引：官方入口 + 规则源清单 + 版本号
sources/
  novel/gutenberg.json        # Project Gutenberg（公版/授权作品，以单书为准）
  novel/standardebooks.json   # Standard Ebooks（精校公版英文书）
  novel/wikisource_zh.json    # 中文维基文库（公版/自由许可文本）
  novel/kf_ln_*.json          # 3 个轻小说接口源（Novvera 中继协议，kanfan.novel.v1）
  feed/blender_open_movies.json # Blender 官方 PeerTube 开放短片频道 RSS
  feed/compose_reels.json     # ComposeReels 示例 feed（看番精选 4 条可播）
  feed/kf_hongguo_*.json      # 红果短剧官网公开页（推荐 / 真人剧 / 漫剧 / AI剧）
  video/kf_*.json             # 16 个自研视频规则源（kanfan.video.v1）
feeds/compose_reels.json      # 精选在线短片播放清单（保留逐条署名）
schema/                       # JSON Schema
scripts/validate.py           # 本地/CI 校验脚本
```

### 正版平台入口（31 个，点击后跳到对应官方站内搜索或官网首页）

- **动画平台（7）**：哔哩哔哩、AcFun、木棉花 Muse TW、Ani-One、巴哈姆特動畫瘋、Crunchyroll、Bilibili TV。
- **影视 / 剧集·电影·综艺（22）**：爱奇艺、腾讯视频、优酷、芒果TV、Netflix、Disney+、Max（HBO Max）、Prime Video、Apple TV+、Hulu、Paramount+、Peacock、iQIYI 国际版、WeTV、Viu、ABEMA、U-NEXT、YouTube、央视频、咪咕视频、搜狐视频、乐视视频。
- **小说平台（2）**：起点读书、番茄小说。

这些条目只保存官网地址和搜索 URL 模板；看番在系统浏览器里打开对应站内搜索（没有稳定搜索模板时回退到官网首页），不抓取付费/登录内容。Disney+、Max 等站点对未登录地区/网络会 404 或跳登录页，需要可访问对应站点的网络与账号；Peacock 等有地区限制。搜索模板和备注以 `index.json` 的 `official` 为准。

### 小说源（6 个）与短片源（6 个）

| id | 名称 | 类型 | 许可 / 来源说明 |
| --- | --- | --- | --- |
| `gutenberg` | Project Gutenberg | 小说 | 美国公版或已授权作品，单书版权/条款为准；网站源码 Unlicense。整本在线 HTML 作为单章加载（约 75 万字符/本），仅收录提供 Read online 的书。 |
| `standardebooks` | Standard Ebooks | 小说 | 工具链 GPLv3，电子书与美术贡献 CC0（美国以外以单书说明为准）。以 Read on one page 整本单页单章加载（约 69 万–122 万字符/本）。 |
| `wikisource_zh` | 中文维基文库 | 小说 | MediaWiki GPL-2.0-or-later，文本 CC BY-SA 4.0，仅自由许可/公版底本，逐回目录；不含受版权保护的现代网文。 |
| `blender_open_movies` | Blender 开放短片 | 短片 | Blender 官方 PeerTube 频道 RSS（PeerTube 为 AGPL-3.0）；影片各自许可/署名以官方项目页为准，例如 Wing It!、Singularity 为 CC BY 4.0；频道有 20 条短片/花絮，横屏为主，部分体积较大。 |
| `compose_reels` | ComposeReels 示例短片 | 短片 | 来自开源项目 clown6613/ComposeReels（Apache-2.0）的示例 feed；看番从 6 条中精选 4 条可直连条目（2 MP4 + 2 HLS），剔除 404 和 DASH 条；视频为第三方公开测试素材，Apache-2.0 不自动覆盖，署名写入每条简介。 |

| `kf_ln_wenku8` | 轻小说文库 Wenku8 | 轻小说 | 通过开源项目 Novvera（GPL-3.0）的公开中继协议（`https://novrelay.gal.icu/api`）搜索、读取目录与正文；只做协议兼容、未复制 Novvera 源代码。日系轻小说与文库为主，第三方中继需要网络可达。 |
| `kf_ln_linovelib` | 哔哩轻小说 Linovelib | 轻小说 | 同上，Novvera 中继的 linovelib 书源；收录日系轻小说与文库作品，部分章节可能因来源站审核或权限不可读。 |
| `kf_ln_huanmeng` | 幻梦轻小说 Huanmeng | 轻小说 | 同上，Novvera 中继的 huanmeng 书源；主要收录日系轻小说与轻文学。 |
| `kf_hongguo_home` | 红果短剧 · 推荐 | 短片 | 红果短剧官网（hongguoduanju.com）公开 SSR 首页：剧集卡片 → 剧集页 → 官网公开的 MP4；不调用需签名的 App 接口，不处理加密内容，只展示官网公开可播的剧集。 |
| `kf_hongguo_real` | 红果短剧 · 真人剧 | 短片 | 红果官网公开分类页 `real-drama`（支持翻页），其余同上。 |
| `kf_hongguo_comic` | 红果短剧 · 漫剧 | 短片 | 红果官网公开分类页 `comic-drama`（支持翻页），其余同上。 |
| `kf_hongguo_ai` | 红果短剧 · AI剧 | 短片 | 红果官网公开分类页 `ai-drama`（支持翻页），其余同上。 |

未收录：Mixkit（非开源且条款限制竞争性产品/批量抓取）、`F:\短视频` 中来源不明的预编译二进制文件；红果短剧改为看番自研的官网公开页直连源（`kf_hongguo_*`），实现思路参考 `zhenyong97/hongguo-downloader` 的网页兜底链路（GPL-3.0，仅借鉴协议，未复制代码，也不使用其 App 签名接口）。抖音（douyin.com）网页搜索与热榜需要登录 Cookie 与 `a_bogus` 签名，未包含在源仓库中；仅保留官方正版入口。现代中文网文如《三体》《雪中悍刀行》不在合法免费公版范围，因此不提供对应源。

### 自研视频源（16 个，`schema: kanfan.video.v1`）

所有视频源都由看番自己的 `VideoEngine` 执行，三种能力：

- **网页 XPath**：`search{url,list,name,link}` → `episodes{lineNames,lines,items}` → 公开播放页解析；或由本机 Chromium 嗅探真实媒体请求。
- **JSON 接口**：`api.search` / `api.episodes`，用 JSONPath 子集（`$`、`.a.b`、`[*]`、`[0]`）读取搜索与剧集列表；支持 `delimited` 与 `nested` 两种选集格式。
- **直链播放与嗅探**：`play.sniff: false` 只用静态解析；`true` 优先嗅探；省略时先静态解析，拿不到再嗅探。2.2.0 起嗅探器按响应判定：只接受 HTTP 200/206 且响应体以 `#EXTM3U` 开头（或真实视频响应）的流，POST 返回的 m3u8 会落地为本地播放列表。

#### 公共接口源（9 个，搜索与选集均走 JSON 接口，剧集 URL 为 m3u8 直链）

| id | 名称 | 接口基址 |
| --- | --- | --- |
| `kf_wujin` | 无尽资源 | `https://api.wujinapi.com/api.php/provide/vod/` |
| `kf_zui` | 最大资源 | `https://api.zuidapi.com/api.php/provide/vod/` |
| `kf_modu` | 魔都资源 | `https://caiji.moduapi.cc/api.php/provide/vod/` |
| `kf_ruyi` | 如意资源 | `https://cj.rycjapi.com/api.php/provide/vod/` |
| `kf_hongniu` | 红牛资源 | `https://hongniuzy2.com/api.php/provide/vod/from/hnm3u8/` |
| `kf_iqiyi` | 爱奇艺资源 | `https://iqiyizyapi.com/api.php/provide/vod/` |
| `kf_jinying` | 金鹰资源 | `https://jinyingzy.com/api.php/provide/vod/` |
| `kf_huya` | 虎牙资源 | `https://www.huyaapi.com/api.php/provide/vod/` |
| `kf_dz` | DZ资源 | `https://cdn.dzzyapi.com/api.php/provide/vod/` |

规则：`api.search.request` 使用 `ac=videolist&wd={keyword}&pg=1`，`list: $.list[*]`、`name: $.vod_name`、`source: $.vod_id`；`api.episodes.request` 使用 `ac=videolist&ids={source}`，`format: delimited`，`roadFilter: m3u8`。这些接口返回的条目里常有不同语言/地区的同名或相关版本，实际名称与线路以源站返回为准。`kf_iqiyi` 的 HLS 分片使用 `.png` / `.jpeg` 等伪装扩展名（内容仍为 MPEG-TS），播放列表还可能以 `zstd` 压缩返回；看番 v2.2 起使用内置 FFmpeg 8 的新版 libmpv，并为 libavformat 设置 `allowed_extensions=ALL,allowed_segment_extensions=ALL,extension_picky=0` 后再打开。

#### 网页 / JSON 站点源（7 个，保留原站可用线路并改写为看番自研规则）

| id | 名称 | 方式 | 说明 |
| --- | --- | --- | --- |
| `kf_akianime` | AK动漫 | 网页 XPath + 嗅探 | 搜索 → 选集 → 公开播放页捕获 m3u8/mp4；部分早期线路分片已失效 |
| `kf_fantuan` | Fantuan 饭团动漫 | 网页 XPath，静态 | 搜索 → 选集 → 公开播放页解析 m3u8；线路一/三较稳定，部分旧线路 403 |
| `kf_girigiri` | girigiri爱动漫 | JSON 搜索/明细，静态 | 搜索接口 `Vod/get_list` + 明细 `Vod/get_detail`，mp4 直链 |
| `kf_dmbus` | 动漫巴士 | 网页 XPath + 嗅探 | 播放页 iframe 内 worker 请求带鉴权参数的 m3u8，Chromium 读取响应体 `#EXTM3U` 后播放；`dmbus.cc` 在部分网络不可直连（握手被重置），需要网络可达或代理 |
| `kf_moonci` | 月之祠 | 网页 XPath + 嗅探 | 播放页加载后得到带 `sign`/`t` 的 mp4 |
| `kf_neosek` | NeoSekai | JSON 搜索 + 网页 XPath 选集 + 嗅探 | 搜索 API 取条目，详情页加载后捕获 m3u8 |
| `kf_xfdmnext` | xfdmnext | JSON API + 网页 XPath 选集 + 嗅探 | 搜索/明细走公开接口，播放页由 Chromium 捕获带签名的 mp4 直链；`api.xifanacg.com` 在部分网络不可直连（请求超时），需要网络可达或代理 |

#### 实测结果（2026-12-26，在可访问各源站的代理网络下，看番 `VideoEngine` 探测 + ffprobe 逐条验证，关键词「海贼王」）

| 组别 | 源数 | 搜索 | 选集 | 至少一条流通过 ffprobe（h264+aac） | 说明 |
| --- | --- | --- | --- | --- | --- |
| 公共接口源 | 9 | 9/9 | 9/9 | 9/9 | 9 条首个结果首集全部可解码；`kf_iqiyi` 需在播放器放宽 HLS 分片扩展名并支持 zstd 压缩的播放列表（看番 v2.2 已内置） |
| 原站在用源 | 7 | 7/7 | 7/7 | 7/7 | `dmbus` / `girigiri` / `moonci` / `neosek` / `xfdmnext` 首个结果首集即通过；`akianime` 首个旧条目失效，换「海贼王 鱼人岛篇特别编辑版」可播；`fantuan` 首部电影线路失效，换「航海王：鱼人岛篇特别编辑版」线路一/三可播 |
| **合计** | **16** | **16/16** | **16/16** | **16/16** | 16 个源都至少有一条经过 ffprobe 验证的真实可播流。`akianime`、`fantuan` 仍有失效的旧条目/旧线路，遇到「这条片源没能播放」请换一条线路或换一个条目 |

网络可达性说明：上表「可播」指**源站可访问时**的引擎解析与 ffprobe 结果，不代表所有网络都能直连。2026-12-26 01:30 在本机**关闭代理/VPN 的直连网络**复测：`kf_iqiyi`（爱奇艺资源）在升级新版 libmpv 后**实播成功**（《学生会也有洞！》第 1 集，HLS 播放列表与 `.jpeg` 分片均正常）；`kf_dmbus`（动漫巴士）搜索出现 `HandshakeException: Connection terminated during handshake`，`curl https://dmbus.cc/` 直连被重置；`kf_xfdmnext`（稀饭动漫 Next）搜索约 24 秒后提示请求超时，`curl https://api.xifanacg.com/` 直连超时。这两个源需要可访问源站的网络（例如开启代理/VPN）再使用；其余源以实际网络与源站状态为准。

说明：第三方站点随时可能改版、换域名、限流或下线，规则失效是常态；可通过 Issue / PR 更新对应 JSON 或停用。嗅探只在用户点播时启动本机 Chrome / Edge 加载公开播放页，不绕过登录、付费、验证码或 DRM。`kf_bdzy`（m3u8 403）与 `kf_mxdm`（m3u8 403、播放页脚本不再产出可播流）已从仓库移除。

## 规则源格式

`kind` 只能是 `novel`、`video`、`feed` 之一；顶层就是一份可独立导入看番的 JSON。

- **novel**：`baseUrl` + `search{url,list,title,href,cover,author,intro}` + `detail{toc,chapterTitle,chapterHref}` + `chapter{content}`
- **novel（自研 `kanfan.novel.v1`，轻小说接口源）**：`baseUrl` + `api{baseUrl,source,searchType}`；看番据此请求公开中继的 `action=search/detail/catalog/chapter`，正文为纯文本；中继为第三方服务，可用性以实际网络为准
- **video（自研 `kanfan.video.v1`）**：`schema` + `baseUrl` +（`search{url,list,name,link}` + `episodes{lineNames,lines,items}` 或 `api{search,episodes}`）+ 可选 `play{sniff,headers,referer}`；`api.search` 字段为 `request{url,method,query,headers,body}`、`list`、`name`、`source`、可选 `sourceTemplate`；`api.episodes` 为 `request` + `format`（`delimited`: `roadNamesPath`,`roadEpisodesPath`,`roadSeparator`,`episodeSeparator`,`fieldSeparator`,`roadFilter`；`nested`: `roadsPath`,`episodesPath`,`episodeNamePath`,`episodeUrlPath`,`episodePage` 等）
- **video（旧版规则，仅保留兼容模板）**：`baseUrl` + `search{...}` + `detail{episodes,episodeTitle,episodeHref}` + `play{selector,regex}`
- **feed**：`baseUrl` + `feed{url,format,id,title,author,description,cover,play}`；JSON 模式再加 `list`（根数组可为空字符串），HTML/RSS 模式加 `item`（条目选择器，支持 `media\:title` 这类带冒号节点名）。
- **feed（自研 `kanfan.feed.hongguo.v1`）**：`baseUrl` 固定 `https://hongguoduanju.com/`，`feed{url,format:"hongguo"}` + 可选 `singlePage`、`pageSize`；由看番 `HongguoEngine` 解析官网 SSR 剧集卡片、剧集页 `vid_list` 与官网公开 MP4 地址。

网页选择器支持 XPath（自定义视频源）或 `CSS选择器` / `CSS选择器@属性`（小说、短片与旧版视频）；`{keyword}`、`{page}` 为占位符。

## 投稿与审核

1. 新源放进 `sources/<kind>/<id>.json`，在 `index.json` 的 `sources` 登记 `id / name / kind / description / path / enabled`，递增 `version` 并更新 `updatedAt`。
2. 自研视频源必须写 `schema: "kanfan.video.v1"`，并保证 `search`/`api.search` 与 `episodes`/`api.episodes` 两组规则完整、URL 为 `https://`、不嵌入任何登录凭据或 Cookie。
3. 本地运行 `python scripts/validate.py` 或提交 PR，由 GitHub Actions 自动校验。合并到 `main` 后，看番 App 的「从 GitHub 更新源」即可同步。

## 许可

规则文件、索引、文档与看番自选 `feeds/compose_reels.json` 编排以 MIT 许可发布，详见 [LICENSE](LICENSE)。各被指向站点的内容归其原权利人所有；规则仅为公开页面/公开接口的解析描述，不包含任何站点内容。Novvera 中继书源只做协议兼容、未包含其 GPL-3.0 代码；红果官网源借鉴 `hongguo-downloader` 的网页兜底链路但未复制代码。公版/自由许可文本、Blender 频道、ComposeReels 示例、轻小说中继与红果官网内容分别按各自页面/权利人的许可与署名要求使用，不由本仓库的 MIT 许可覆盖。
