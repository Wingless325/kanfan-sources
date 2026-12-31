# 看番源仓库 · kanfan-sources

> 看番（KanFan）的远程源索引。应用在「源管理 → 从 GitHub 选择源...」读取本仓库的 [`index.json`](index.json)，按需勾选并同步正版平台入口与声明式规则源。

仓库地址：<https://github.com/Wingless325/kanfan-sources>

当前索引版本：**2026.12.31.2**。收录：**28 个规则源**（15 视频 + 6 小说 + 3 漫画 + 4 短剧）以及 **42 个正版平台入口**（7 动画 / 22 影视 / 7 小说 / 6 漫画）。2026-12-31 健康复检后，包子漫画因站点启用 JS 风控移入 `optional/`（见下文）。

## 一键接入

在看番 Windows 版的 **源管理** 页点击 **「从 GitHub 选择源...」** 打开源选择器。应用按以下顺序尝试三个镜像读取 `index.json`，任意一个成功即可：

1. `https://raw.githubusercontent.com/Wingless325/kanfan-sources/main/...`
2. `https://cdn.jsdelivr.net/gh/Wingless325/kanfan-sources@main/...`（国内网络通常更稳）
3. GitHub Contents API（`https://api.github.com/repos/.../contents/...`，Base64 解码）

选择器按「全部 / 视频源 / 小说源 / 漫画源 / 短片源」分类展示，只下载你勾选的规则 JSON；未勾选的本地源不会被改动。旧版示例短片、演示源、已下架的 `kf_*` 源会在同步时自动清理；旧版 AnimeFlow 兼容源包（`af_*`）不再提供。**新增候选源不会自动加入**，需要你确认后再写入索引。

## 目录

```text
index.json                    # 总索引：官方入口 + 活动规则源 + 版本号
sources/
  video/kf_*.json             # 15 个活动视频规则源
  novel/kf_ln_*.json          # 4 个轻小说源：3 个 Novvera 中继（kanfan.novel.v1）+ 轻之国度网页 Nuxt 源（kanfan.novel.nuxt.v1）
  novel/gutenberg.json        # Project Gutenberg（公版/授权作品）
  novel/standardebooks.json   # Standard Ebooks（精校公版英文书）
  manga/kf_mangapill.json     # MangaPill（英文）：搜索/目录/章节图片（kanfan.manga.v1）
  manga/kf_copymanga.json     # 拷贝漫画（中文）：公开 API 适配器源（engine: copymanga）
  manga/kf_comizy.json        # Comizy（英文）：公开 API 适配器源（engine: comizy）
  feed/kf_hongguo.json        # 红果短剧：推荐/真人/漫剧/AI/榜单/搜索整合为一个源
  feed/kf_dramabox.json       # DramaBox 海外短剧（overseas_bridge）
  feed/kf_goodshort.json      # GoodShort 海外短剧（overseas_bridge）
  feed/kf_netshort.json       # NetShort 海外短剧（overseas_bridge）
optional/                     # 暂不进入索引的可选配置（网络可达/站点恢复时可手动导入），含 kf_baozimh.json
feeds/compose_reels.json      # 历史示例数据（仅保留署名，不再作为源暴露）
schema/                       # JSON Schema
scripts/validate.py           # 本地/CI 校验脚本
CANDIDATES.md                 # 候选源的实测与加入/回退记录
```

### 正版平台入口（42 个，只跳转官方站内搜索或官网首页）

- **动画（7）**：哔哩哔哩、AcFun、木棉花 Muse TW、Ani-One、巴哈姆特動畫瘋、Crunchyroll、Bilibili TV。
- **影视（22，含剧集 / 电影 / 综艺）**：爱奇艺、腾讯视频、优酷、芒果TV、Netflix、Disney+、Max（HBO Max）、Prime Video、Apple TV+、Hulu、Paramount+、Peacock、iQIYI 国际版、WeTV、Viu、ABEMA、U-NEXT、YouTube、央视频、咪咕视频、搜狐视频、乐视视频。
- **小说（7）**：起点读书、番茄小说、微信读书、七猫免费小说、晋江文学城、纵横中文网、刺猬猫（站内搜索请打开官网首页）。
- **漫画（6）**：哔哩哔哩漫画、腾讯动漫、快看漫画、MANGA Plus、VIZ Media、WEBTOON。

这些条目仅保存官网地址和搜索 URL 模板，看番在系统浏览器里打开对应站内搜索，不抓取付费/登录内容。部分海外站对未登录地区/网络会 404 或跳登录页，需对应网络与账号；模板与备注以 `index.json` 的 `official` 为准。

## 活动源清单（28 个）

### 视频接口源（12 个，JSON API → m3u8 直链）

| id | 名称 | 接口基址（实测） |
| --- | --- | --- |
| `kf_modu` | 魔都资源 | `https://caiji.moduapi.cc/api.php/provide/vod/` |
| `kf_hongniu` | 红牛资源 | `https://hongniuzy2.com/api.php/provide/vod/from/hnm3u8/` |
| `kf_jinying` | 金鹰资源 | `https://jinyingzy.com/api.php/provide/vod/` |
| `kf_huya` | 虎牙资源 | `https://www.huyaapi.com/api.php/provide/vod/` |
| `kf_dz` | DZ资源 | `https://cdn.dzzyapi.com/api.php/provide/vod/` |
| `kf_baidu` | 百度资源 | `https://api.apibdzy.com/api.php/provide/vod/`（App 内实测播放《名侦探柯南》第1160集成功并自动续播到第1161集） |
| `kf_feifan` | 非凡资源 | `https://api.ffzyapi.com/api.php/provide/vod/`（App 内实测播放成功；媒体 CDN 有地区/IP 限制，部分地区或代理节点返回 403） |
| `kf_uku` | U酷影视 | `https://api.ukuapi88.com/api.php/provide/vod/`（App 内实测《名侦探柯南》第001集播放成功；媒体 CDN 有地区/IP 限制） |
| `kf_ruyi` | 如意资源 | `https://cj.rytvapi.com/api.php/provide/vod/`（2026-12-31 健康复检：主域名 `cj.rycjapi.com` 直连超时，按官网帮助改用备用 1 域名；备用 2：`bycj.rytvapi.com`；实测搜索 20 条） |
| `kf_changzhang` | 厂长资源 | `https://api.changzhang.tv/api.php/provide/vod/`（2026-12-28 新增，5 个关键词均命中相关条目） |
| `kf_360` | 360资源 | `https://360zy.com/api.php/provide/vod/`（2026-12-28 新增，线路名 `360zy`，用 `roadFilter: 360zy`；部分条目 HTTP 504） |
| `kf_taopian` | 淘片采集 | `https://taopianapi.com/cjapi/mc/vod/json.html`（2026-12-28 新增，`tpm3u8` 直链；部分旧条目 HTTP 404） |

规则：`ac=videolist&wd={keyword}&pg=1` 搜索，`ac=videolist&ids={source}` 取剧集，`roadFilter: m3u8`。**注**：`kf_360` 的线路名不含 `m3u8`，改用 `roadFilter: 360zy` 按线路名匹配（选集 URL 本身仍是 `.m3u8`）；`kf_huya` 与 `kf_jinying` 实测指向同一 upstream（`hd.kuktxu.com`），可互为备用但并非两个独立内容库；`kf_hongniu` 与 `hongniuzy3.com` 同为 `hnm3u8`/`hn.bfvvs.com`，只保留前者；`kf_dz`、`kf_360` 的 HLS 分片可能带 `EXT-X-KEY`（标准 AES-128 HLS 播放，非 DRM 绕过）。

### 视频网页 / 站点源（3 个）

| id | 名称 | 方式 | 说明 |
| --- | --- | --- | --- |
| `kf_akianime` | AK动漫 | 网页 XPath + 嗅探 | 搜索、选集正常；部分旧条目失效，换条目即可；流需要源站 Referer |
| `kf_fantuan` | Fantuan 饭团动漫 | 网页 XPath，静态 | 搜索、选集正常；部分旧线路 403，部分流需 Referer |
| `kf_girigiri` | girigiri爱动漫 | JSON 搜索 + 明细，静态 | `Vod/get_list` / `Vod/get_detail`；mp4 直链，实测可访问 |

### 小说源（6 个）

| id | 名称 | 来源 / 许可 | 实测 |
| --- | --- | --- | --- |
| `gutenberg` | Project Gutenberg | 美国公版或已授权作品，单书条款为准；网站源码 Unlicense | 搜索、目录、正文通过 |
| `standardebooks` | Standard Ebooks | 工具链 GPLv3，电子书与美术贡献 CC0（美国以外以单书说明为准） | 搜索、目录、正文通过 |
| `kf_ln_wenku8` | 轻小说文库 Wenku8 | Novvera（GPL-3.0）公开中继协议 `https://novrelay.gal.icu/api`，仅协议兼容 | 搜索/目录/正文通过（《文学少女》213 章） |
| `kf_ln_linovelib` | 哔哩轻小说 Linovelib | 同上，Novvera 中继的 linovelib 书源 | 搜索/目录/正文通过（228 章，首章「插图」为图片短章） |
| `kf_ln_huanmeng` | 幻梦轻小说 Huanmeng | 同上，Novvera 中继的 huanmeng 书源 | 搜索/目录/正文通过（227 章） |
| `kf_ln_lightnovel` | 轻之国度 LightNovel.fun | 社区公开网页书源（Nuxt 公开数据，`kanfan.novel.nuxt.v1`），仅取标记为公开/已解锁的章节 | 搜索「文学少女」返回 20 条；《文学少女》目录 10 个公开章节、10 章正文均可读；另抽测一本带插图作品（12 章，首屏只渲染当前卷，完整目录从 `__NUXT_DATA__` 读取），正文含 `api.lightnovel.fun` 插图且图片可直连，可在双页阅读器中直接显示 |

未收录现代中文网文（如《三体》《雪中悍刀行》等仍需付费/授权的内容）。公版书以单书版权为准；轻小说中继为第三方服务，可用性受网络影响。

### 漫画源（3 个）

| id | 名称 | 说明 |
| --- | --- | --- |
| `kf_mangapill` | MangaPill | 公开网页漫画源（`kanfan.manga.v1`），英文站；搜索结果、作品目录、章节页图片均为静态 HTML：搜索 `a[href^="/manga/"]`，目录 `a[href^="/chapters/"]`，章节图片 `img.js-page`。实测《One Piece》目录 1219 话，章节页 57 张图片，CDN 直连 200 image/jpeg。漫画版权归原作者与出版方，请在有权阅读的地区/条件下使用。 |
| `kf_copymanga` | 拷贝漫画（中文） | 应用内置适配器漫画源（`kanfan.manga.v1`, `engine: copymanga`），通过公开 JSON 接口读取搜索、作品目录与章节图片；支持简体/繁体关键词搜索，过滤限制级标题。实测搜索「海贼王」返回 20 条；《海贼王》解析 407 话，首话「1卷」209 页，封面与首图 CDN 带 `User-Agent` 直连 200 `image/jpeg`。仅展示一般向公开作品，版权归原作者与出版方。 |
| `kf_comizy` | Comizy（英文） | 应用内置适配器漫画源（`kanfan.manga.v1`, `engine: comizy`），使用 `comizy.io` 的公开 JSON 接口与 SSR 章节页；过滤成人内容。实测搜索「One Piece」返回 16 条；《One Piece》解析 1318 话（从 Chapter 0 到 Chapter 1203）；第 1203 话 3 页，图片 CDN 带 `User-Agent` 与 `Referer` 直连 200 `image/webp`。版权归原作者与出版方，请在有权阅读的地区/条件下使用。 |

> 2026-12-31 健康复检：`kf_baozimh` 的 `twmanga.com` 现会 302 到 `cn.dzmanga.com` 并返回 HTTP 403（`challenge_required`，需 JS 验证）；`cn.bzmanga.com` 超时，`tw.baozimh.com` 403，`www.baozimh.com` 302 到 `cn.bzmgcn.com` 后 403，`cn.dzmanga.com` 403。规则源无法在无浏览器会话下通过，故移至 `optional/kf_baozimh.json` 留档，并从活动索引和 App 内置漫画源中移除；旧版已安装用户同步时会被清理。中文漫画推荐「拷贝漫画」，英文推荐「Comizy / MangaPill」。

### 短片源（4 个）

| id | 名称 | 说明 |
| --- | --- | --- |
| `kf_hongguo` | 红果短剧 | 官方目录整合源：真人剧、漫剧、AI剧、新剧榜、系列剧、搜索同一页。通过开源 library openhongguo 0.4.2（Apache-2.0）读取公开匿名接口与播放地址；只播当前权限可见内容，登录为可选、不绕过付费。原「推荐/真人/漫剧/AI」4 个重复源已合并删除。 |
| `kf_dramabox` | DramaBox | 海外短剧（`kanfan.feed.overseas.v1`，`platform: dramabox`）：通过应用内置 `overseas_bridge` 适配器读取官方公开目录与播放地址。此前链路实测：目录 21 部、搜索 20 部、详情 81 集、15 集免登录可播、首字节 206（MP4）。 |
| `kf_goodshort` | GoodShort | 海外短剧（`platform: goodshort`）：通过内置 `overseas_bridge` 读取公开目录与播放地址。此前链路实测：目录 55 部、搜索 18 部、详情 55 集、8 集免登录可播、首字节 206（HLS）。 |
| `kf_netshort` | NetShort | 海外短剧（`platform: netshort`）：通过内置 `overseas_bridge` 读取公开目录与播放地址。此前链路实测：目录 24 部、搜索 15 部、详情 34 集、8 集免登录可播、首字节 206（MP4）。 |

说明：DramaBox / GoodShort / NetShort 的接口在部分网络或高频访问时会返回 403 或人机验证，遇到失败可稍后重试或切换网络；只请求当前无需登录即可访问的公开剧集，不绕过登录或付费限制。ReelShort / DramaWave 当前协议触发风控或需要浏览器验证，未收录；Mixkit 条款限制竞争性产品/批量抓取；`F:\短视频` 中来源不明的预编译二进制不采用。抖音仅保留正版入口。

## 实测结果（2026-12-28 03:55–04:10，第二轮扩展，当前网络直连）

方法：`ac=videolist&wd={关键词}&pg=1` 搜索（关键词：海贼王、庆余年、流浪地球2、哪吒之魔童闹海、三体）→ 选名称包含关键词的条目 → 按 `vod_play_from` 线路名选路（`kf_360` 按实际 `.m3u8` URL 选路）→ 取首集 master/variant → 请求首个分片。本轮为**协议层直连实测**（规则写入用同一套 JSON 接口与字段），尚未在 App 内做长测。

| 源 | 搜索命中相关条目 | 选集 / 线路 | 媒体可达性 | 结论 |
| --- | --- | --- | --- | --- |
| `kf_changzhang` 厂长资源（新增） | 5/5 关键词 | `changzhangm3u8`；海贼王 1180 集、庆余年之风起沧州 74 集 | master 200、首分片 206（海贼王、庆余年），无加密 | 新增 |
| `kf_ruyi` 如意资源（恢复） | 5/5 关键词 | `rym3u8`；海贼王 1180 集、庆余年之风起沧州 74 集 | master 200、首分片 206（海贼王、庆余年），无加密 | 2026-12-28 复测通过，从 `optional/` 移回 |
| `kf_360` 360资源（新增） | 5/5 关键词 | 仅 `360zy` 线路；海贼王 1180 集、庆余年第二季 36 集、三体 53 集、流浪地球2 1 集 | 4 个条目首分片 206（庆余年第二季、海贼王为标准 AES-128 HLS）；哪吒之魔童闹海、哪吒幕后纪录片、海贼王真人版第二季、三体短篇集 4 个条目 HTTP 504 | 新增；部分条目失效/超时，换条目或换源 |
| `kf_taopian` 淘片采集（新增） | 5/5 关键词 | `tpm3u8` 与 `tpiframe` 集数一致；哪吒之魔童闹海 1082 集、流浪地球2（2023）1297 集、庆余年第一季 335 集、流浪地球2：再次冒险 764 集、海贼王特别篇 785 集、哪吒 TC 版 1037 集 | 6 个条目首分片 206，无加密；海贼王主条目、三体第一季、我的三体第四季、庆余年第二季 4 个旧条目 HTTP 404 | 新增；旧条目 404 较多，换条目或换源 |

本轮排除（完整记录见 [`CANDIDATES.md`](CANDIDATES.md)）：内容混杂/成人向（辣椒、滴滴、新极品、精品X、大X子、乐播、鲨鱼、155、玉兔）；同上游重复（番茄与桃花、红牛3、虎牙/金鹰2）；接口或媒体失效（光速、速播、豪华、量子、暴风、极速、电影天堂、优质等 `RemoteDisconnected`/403/404/504）；星光影库以网盘 `push://` 为主，无法直接播放。**采集站改域名、换线路、限流很常见，遇到单个条目失败请先换条目或换源。**

## 实测结果（2026-12-26 15:17–15:36，当前网络直连，不是代理历史数据）

| 组别 | 源数 | 搜索 | 选集 | 媒体可达性（HTTP/分片） |
| --- | --- | --- | --- | --- |
| 视频接口源（原有 5 个） | 5 | 5/5 | 5/5 | m3u8 均返回 200，变体与首分片可访问（`kf_dz` 需解析 HLS key） |
| 视频网页源 | 3 | 3/3 | 3/3 | `akianime` m3u8+分片 206；`fantuan` m3u8 200 + 分片 206；`girigiri` mp4 200 |
| 小说源 | 5 | 5/5 | 5/5 | 首章正文成功抓取（中继/公版站均返回文本） |
| 红果短片 | 1 | 搜索/详情/准备 | — | search 命中《闪婚老公动了心》，detail 84 集，720p 解密输出成功（约 6.0 MB） |
| `kf_baidu` App 实测（16:03–16:05） | 1 | ✅ 20 条级结果页正常 | ✅ | 搜索选百度资源 →《名侦探柯南》`dbm3u8` 第1160集在 mpv 真实出画面，并自动续播到第1161集 |

说明：前 14 个源验证于 2026-12-26 15:17–15:36；百度资源、非凡资源、U酷影视在 App 内实测可真实播放。16:05 非凡/U酷曾出现 **HTTP 403**，实测 403 正文为 `The region has been denied`，当前出口 IP 为 `77.93.89.253`（代理/VPN 出口），属于媒体 CDN 按出口 IP 地区拒绝，而非防盗链或解析问题；关闭 VPN 后直连复测，两者的 master m3u8 与子播放列表均恢复 HTTP 200（非凡 `vod.feifei-kan.com/.../2000k/hls/mixed.m3u8`、U酷 `ukzy.ukubf3.com/.../2000kb/hls/index.m3u8`）；App 内实测：非凡《航海王鱼人岛篇特别编辑版》第01集、U酷《名侦探柯南》第01集均真实出画面播放成功。因此 v2026.12.26.12 恢复 `kf_feifan`、`kf_uku` 进活动索引。**已知差异：** U酷的部分新条目（如《航海王鱼人岛篇特别编辑版》《航海王：狂热行动（普通话）》）指向 `ukzy.ukubf4.com`，本轮直连测试连接被对端关闭（VPN 开启时返回 403 region denied），该 CDN 节点暂不可用；同源 `ubf3` 的旧条目可正常播放，遇到单条失败请换条目或换源。**若使用 VPN/代理节点播放这两个源出现 403，请切换为直连或未被地区限制的节点。**实际播放仍受源站线路、区域网络与时间影响。

**搜索注意**：`kf_girigiri` 输入「海贼王」首个相关结果是《海贼王女》，并非《海贼王》；`kf_akianime`、`kf_fantuan` 的部分旧条目/旧线路已失效，遇到失败请换线路或换条目。`kf_modu` 等接口同名不同语言/地区的版本以源站返回为准。

本轮已从索引移走（可复现原因）：

| id / 名称 | 原因 | 去向 |
| --- | --- | --- |
| `kf_wujin` 无尽资源 | 搜索接口忽略关键词、返回无关最新内容；首分片连接被源站中断 | `optional/kf_wujin.json`（不推荐，仅留档） |
| `kf_zui` 最大资源 | 搜索接口忽略关键词、返回无关内容 | `optional/kf_zui.json`（不推荐，仅留档） |
| `kf_neosek` NeoSekai | 旧域名 `neosek.ai` 被跳转/劫持；新域名 `neosekai.net` 当前 403 | `optional/kf_neosek.json`（失效留档） |
| `kf_moonci` 月之祠 | 本轮本机 DNS 解析失败；公共 DNS 可见站点 200，属网络依赖 | `optional/kf_moonci.json`（网络可达时可试） |
| `wikisource_zh` 中文维基文库 | 本轮直连 16s 超时（此前可用），属网络/站点可达性问题 | `optional/wikisource_zh.json`（网络可达时可试） |
| `kf_baozimh` 包子漫画 | 2026-12-31 复检：`twmanga.com` 302 → `cn.dzmanga.com` 返回 403 `challenge_required`（JS gatekeeper）；多个镜像同为 403/超时 | `optional/kf_baozimh.json`（站点风控期间留档；恢复后复测可移回） |

> 说明：`kf_ruyi` 如意资源曾于 2026-12-26 因直连超时移入 `optional/`，已于 2026-12-28 复测通过并恢复到活动索引（见上）。`optional/` 中的配置不在 `index.json`，App 不会自动同步；有需要时可在网络可达的环境自行导入/测试。另有更早移除的 `kf_bdzy`、`kf_mxdm`、`kf_dmbus`、`kf_xfdmnext`、`kf_iqiyi`（第三方采集源，非官方爱奇艺）与 `kf_hongguo_*` 重复源等，不再提供。

## 新增候选源

见 [`CANDIDATES.md`](CANDIDATES.md) 与 `optional/README.md`。第一轮用户选择的 1 百度资源、4 非凡资源、5 U酷影视**均已加入活动索引（v2026.12.26.12）**：百度资源 App 实测播放成功；非凡资源与 U酷影视在 App 内实测亦播放成功，但媒体 CDN 按出口 IP 地区限制（代理出口返回 403），直连网络可播放。2 光速资源、3 速播资源、6 豪华资源仍未加入（2026-12-28 复测媒体连接仍被重置/超时）。第二轮（v2026.12.28.13）新增/恢复 **`kf_ruyi` 如意资源、`kf_changzhang` 厂长资源、`kf_360` 360资源、`kf_taopian` 淘片采集**，均为协议层直连实测通过（各源均有部分条目失效，详见上表），尚未做 App 内长测；实际播放仍受源站线路、区域网络与时间影响。

## 规则源格式

`kind` 只能是 `novel`、`video`、`feed`、`manga` 之一；顶层就是一份可独立导入看番的 JSON。

- **novel**：`baseUrl` + `search{url,list,title,href,cover,author,intro}` + `detail{toc,chapterTitle,chapterHref}` + `chapter{content}`
- **novel（`kanfan.novel.v1`，轻小说接口源）**：`baseUrl` + `api{baseUrl,source,searchType}`；看番请求公开中继的 `action=search/detail/catalog/chapter`，正文为纯文本
- **novel（`kanfan.novel.nuxt.v1`，网页 Nuxt 源）**：与普通 novel 相同的 `search`/`detail`/`chapter` 选择器，完整目录从页面 `script#__NUXT_DATA__` 的公开 `catalog` 读取；正文保留 `img` 为插图行，由书本式阅读器加载
- **manga（`kanfan.manga.v1`）**：`baseUrl` + `search{url,list,title,href,cover}` + `detail{title,chapters,chapterTitle,chapterHref,order}` + `chapter{images}`；`search.url` 必须含 `{keyword}`，目录/图片选择器均为 CSS
- **video（`kanfan.video.v1`）**：`schema` + `baseUrl` +（网页 `search`/`episodes` 或 `api.search`/`api.episodes`）+ 可选 `play{sniff,headers,referer}`；`api.search` 含 `request{url,method,query,headers,body}`、`list`、`name`、`source`；`api.episodes` 为 `delimited`（`roadNamesPath`,`roadEpisodesPath`,`roadSeparator`,`episodeSeparator`,`fieldSeparator`,`roadFilter`）或 `nested`
- **feed（`kanfan.feed.hongguo.v1`）**：`baseUrl` 固定 `https://hongguoduanju.com/`，`feed{url,format:"hongguo"}` + 可选 `singlePage`、`pageSize`；由看番 `HongguoEngine` 解析官方目录并支持预解析
- **feed（`kanfan.feed.overseas.v1`）**：`baseUrl` + `feed{url}` + `overseas{platform:"dramabox"|"goodshort"|"netshort",language:"en"}`；由看番内置 `overseas_bridge` 适配公开目录与播放地址
- 网页选择器支持 XPath（视频源）或 CSS / CSS@attr（小说、旧版视频）；`{keyword}`、`{page}` 为占位符

## 投稿与审核

1. 新源放进 `sources/<kind>/<id>.json`，在 `index.json` 的 `sources` 登记 `id / name / kind / description / path / enabled`，递增 `version` 并更新 `updatedAt`。
2. 自研视频源必须写 `schema: "kanfan.video.v1"`，并保证 `search`/`api.search` 与 `episodes`/`api.episodes` 两组规则完整、URL 为 `https://`、不嵌入登录凭据或 Cookie。
3. 本地运行 `python scripts/validate.py` 或提交 PR，由 GitHub Actions 校验。合并到 `main` 后，看番 App 的「从 GitHub 选择源」即可同步。

## 许可

源仓库索引、规则与脚本采用 MIT；各上游站点内容、媒体与网页源码的权利归各自权利人所有，仅为公开可访问入口的声明式规则。规则失效属常态，欢迎 Issue / PR 更正。
