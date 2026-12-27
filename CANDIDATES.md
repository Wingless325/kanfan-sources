# 候选源与实测记录

## 第三轮扩展（2026-12-28，已加入 v2026.12.29.1）：小说插图源、漫画、海外短剧与分类官方入口

用户要求补上小说源、短剧源、带插图的轻小说和漫画板块，并把正版小说/漫画入口一并加入、分类展示。本轮仓库从 21 个规则源（15 视频 + 5 小说 + 1 短剧）扩到 **26 个规则源**（15 视频 + 6 小说 + 1 漫画 + 4 短剧），官方入口从 31 个扩到 **42 个**（7 动画 + 22 影视 + 7 小说 + 6 漫画）。

### 本轮新增规则源

| id | 类型 | 地址 / 方式 | 实测证据 | 备注 |
| --- | --- | --- | --- | --- |
| `kf_ln_lightnovel` | 小说 | 轻之国度 LightNovel.fun `https://www.lightnovel.fun/`；`kanfan.novel.nuxt.v1`：搜索静态 HTML + 目录读取 Nuxt `__NUXT_DATA__` 的公开 `catalog` + 正文 `.reader-body .reader-text` 保留插图 | 搜索「文学少女」返回 20 条；《文学少女》book/3076 解析 10 章，10 章正文均可读；另测 book/1010（12 章）《序章》正文含 `api.lightnovel.fun` 插图，图片直连可取且在双页阅读器中渲染 | 只取 `locked != true` 且 `accessType == public` 或已解锁的章节；社区公开内容，部分条目可能被删改，目录以页面公开 payload 为准 |
| `kf_mangapill` | 漫画 | MangaPill `https://mangapill.com/`；`kanfan.manga.v1`：搜索 `a[href^="/manga/"]`、目录 `a[href^="/chapters/"]`、图片 `img.js-page` | 搜索 One Piece 返回 50 条；《One Piece》目录 1219 章；第 1 章解析 57 张图片；首图带 Referer 直连 200 `image/jpeg` | 英文站；章节标题为倒序，规则按 `order: oldest` 翻转。版权归原作者与出版方 |
| `kf_dramabox` | 短剧 feed | DramaBox，`kanfan.feed.overseas.v1`（`platform: dramabox`） | 此前链路实测：目录 21 部、搜索 20 部、详情 81 集、15 集免登录可播、首字节 206（MP4） | 经应用内置 `overseas_bridge` 适配；接口偶发 403/人机验证，只请求公开免登录内容 |
| `kf_goodshort` | 短剧 feed | GoodShort，`kanfan.feed.overseas.v1`（`platform: goodshort`） | 此前链路实测：目录 55 部、搜索 18 部、详情 55 集、8 集免登录可播、首字节 206（HLS） | 同上 |
| `kf_netshort` | 短剧 feed | NetShort，`kanfan.feed.overseas.v1`（`platform: netshort`） | 此前链路实测：目录 24 部、搜索 15 部、详情 34 集、8 集免登录可播、首字节 206（MP4） | 同上 |

### 本轮新增正版官方入口（共 11 个，按类别分区显示）

- **小说（5）**：微信读书 `weread.qq.com/web/search/global?keyword=`、七猫免费小说 `qimao.com/search?keyword=`、晋江文学城 `jjwxc.net/search.php?kw=&t=1`、纵横中文网 `zongheng.com` 站内搜索、刺猬猫 `ciweimao.com`（首页直达，站内搜索地址未公开可用）。
- **漫画（6）**：哔哩哔哩漫画 `manga.bilibili.com/search?keyword=`、腾讯动漫 `ac.qq.com/Comic/searchList/search/{keyword}`、快看漫画 `kuaikanmanhua.com/search?keyword=`、MANGA Plus `mangaplus.shueisha.co.jp/search?keyword=`、VIZ Media `viz.com/search?query=`、WEBTOON `webtoons.com/zh-hans/search?keyword=`。
- 探测时不可用或未收录：漫客栈/看漫画（manhuatai.com）首页与搜索 404、看漫（kanman.com）502；未加入列表。官方入口只做跳转，不抓取正版平台内容。

### 本轮未收录的候选

- MangaDex API 返回 Cloudflare 浏览器验证页（200 text/html，需 JS/Cookie）；Copymanga、DMZJ 等 TLS 握手失败/超时；Bato 已关站；MangaPlus 官方接口需 OAuth 或版权区域限制。包子漫画 / 漫画柜虽可访问，但目录与图片需逆向混淆 JS，解析稳定性与反爬风险高，本轮暂未收录。
- DramaWave / ReelShort 触发风控或需要浏览器验证，未收录；`wwzy.tv` 短剧接口返回的是影视资源 HTML 而非 JSON，未收录。

## 第二轮扩展（2026-12-28 03:55–04:10，已加入 v2026.12.28.13）

用户反馈源不够，要求再找可用源并整合。方法：从上一轮候选失败清单、`maccms-source-checker` 数据（18 个 `status=ok` 的采集站，含 `vod_time` 与线路名）以及 AppleCMS 源清单重新取候选（共约 60 个，覆盖 360、淘片这类因「线路名不含 m3u8」被上一轮淘汰的站），逐一实测：`ac=videolist&wd={关键词}&pg=1` 搜索 5 个关键词（海贼王、庆余年、流浪地球2、哪吒之魔童闹海、三体）→ 检查结果是否为相关主流影视、是否含成人/混杂内容 → 取详情 → **按实际选集 URL 是否为 `.m3u8` 选路**（不再只按线路名是否含 `m3u8`）→ 取 master/variant 及首个分片（Range 0–2047，200/206 且非 HTML 才算通过）。测试输出在 `_src_research/`（不在本仓库）。

### 本轮加入

| id | 名称 | 接口基址 / 线路 | 实测证据 | 备注 / 已知问题 |
| --- | --- | --- | --- | --- |
| `kf_ruyi` | 如意资源 | `https://cj.rycjapi.com/api.php/provide/vod/`；`rym3u8` | 5/5 关键词命中相关条目（海贼王 20、庆余年、流浪地球2、哪吒、三体）；海贼王 id=19129（1180 集、380 段）与庆余年之风起沧州 id=28052（74 集）均 master 200、首分片 206、无加密 | 从 `optional/` 移回（12-26 曾直连超时），`optional/README.md` 已更新 |
| `kf_changzhang` | 厂长资源 | `https://api.changzhang.tv/api.php/provide/vod/`；`changzhangm3u8` | 5/5 关键词命中相关条目（海贼王 20、庆余年 9、流浪地球2 2、哪吒 1、三体 8）；海贼王 id=1384（1180 集、380 段）与庆余年之风起沧州 id=26790（74 集）均 master 200、首分片 206、无加密 | 本轮最干净的独立源 |
| `kf_360` | 360资源 | `https://360zy.com/api.php/provide/vod/`；`360zy` | 5/5 关键词命中相关条目（海贼王 6、庆余年 3、流浪地球2 2、哪吒 3、三体 7）；线路名仅 `360zy`（无 `m3u8` 字样），规则用 `roadFilter: "360zy"`。可播：海贼王（1180 集、758 段，AES-128 HLS，`vod1.maowushi.com`）、庆余年第二季（36 集、970 段，AES-128 HLS，`vod2.maowushi.com`，key `/20240516/zN7aNzzK/955kb/hls/key.key`）、三体（53 集、47 段，无加密）、流浪地球2（1 集、5223 段，无加密），首分片均 206 | 部分条目 HTTP 504：哪吒之魔童闹海、哪吒幕后纪录片、海贼王(真人版)第二季、三体短篇集；上一轮因线路名被排除，本轮按 URL 选路后可用。接口 Content-Type 为 text/html，正文是合法 JSON |
| `kf_taopian` | 淘片采集 | `https://taopianapi.com/cjapi/mc/vod/json.html`；`tpm3u8`（另有 `tpiframe`，无需） | 5/5 关键词命中相关条目（海贼王 18、庆余年 2、流浪地球2 2、哪吒 2、三体 7，无成人混杂）；6 个条目 master 200、首分片 206、无加密：哪吒之魔童闹海（1082 段）、哪吒 2025 TC 版（1037 段）、流浪地球2（1297 段）、流浪地球2：再次冒险（764 段）、庆余年第一季（335 段）、海贼王特别篇：空岛之章（785 段），媒体 `sd8/m1.taopianplay1.com:43333` | 旧条目 HTTP 404：海贼王主条目（1176 集）、三体第一季、我的三体第四季、庆余年第二季；需换条目或换源 |

以上均为协议层直连实测（与规则相同的 JSON 接口字段），未在 App 内做长测；上线后再跑 `python scripts/validate.py --online`，如某源持续不可用，按惯例回退并更新记录。

### 本轮排除

- **成人向 / 内容混杂（不收录）**：大X子（`apidanaizi.com`）、乐播（`lbapi9.com`）、鲨鱼（`shayuapi.com`）、155资源（`155api.com`）、玉兔（`apiyutu.com`）、辣椒（`apilj.com`，搜索结果含成人标题）、滴滴（`api.ddapi.cc`）、新极品（`jipinvip1.com`）、精品X（`www.jingpinx.com`，含成人向标题且与番茄/桃花同上游）。
- **同上游 / 重复**：番茄（`fqzy.me`）与桃花（`thzy1.me`）同为 `aim3u8.vip` 上游，集数与 `vod_time` 一致，不重复加入；红牛资源3（`www.hongniuzy3.com`）与现有 `kf_hongniu` 同 `hnm3u8`/`hn.bfvvs.com`（庆余年第二季同为 id=90305）；虎牙 `huyazy.net`、金鹰2 `jyzyapi.com` 与现有 `kf_huya`/`kf_jinying` 同 `hd.kuktxu.com`；魔都新域名 `www.mdzyapi.com` 与现有 `kf_modu` 同源；DD 多线路聚合站在首路失败，且只是聚合他站线路，不再复测。
- **接口 / 媒体失效（实测失败）**：光速（`api.guangsuapi.com` 播放列表 `RemoteDisconnected`）、速播（`subocj.com` 同）、豪华（`hhzyapi.com`/`haohuazy.com` 同）、暴风（`bfzyapi.com` 404）、量子（`lziapi.com`/`lzizy8.com` 404）、极速（`jszyapi.com`/`jisuziyuan.com` 连接重置）、电影天堂（`caiji.dyttzyapi.com` 403）、优质（`api.yyzy-tv.vip` 线路 `1080zyk` 403）、巨量（`api.juliang.live` 403 / 分片 404）、jkun（连接重置/500）、素博、新浪、iKun 等；樱花/奥斯卡/无尽/飘零/猫眼/淘片旧接口等返回 403/500/非 JSON；天涯 `tyyszy.com`、闪电 `sdzyapi.com`、索尼等返回「暂不支持搜索」；卧龙/飞速/魔爪返回 Cloudflare 类挑战页；可可/49zy 证书错误；麒麟 `qilinzyz.com` 提示 IP 未授权（需付费）。
- **星光影库（`xkykmovie.com/api/maccms`）**：搜索、详情 JSON 正常，但绝大多数剧集是 `push://` 网盘（UC/夸克）地址，看番无法直接播放；仅有少量 `极速秒播` 线路，实测 `v.gsuus.com` 连接被重置，不收录。
- **上一轮未加入的 2 光速、3 速播、6 豪华**：2026-12-28 复测媒体连接仍 `RemoteDisconnected`，继续留在候选，不写入索引。

---

## 第一轮（2026-12-26）候选记录（历史，当前索引状态见各表「状态」）

验证时间：2026-12-26 15:30–15:45（Asia/Hong_Kong）；当前网络直连；方法：`ac=videolist&wd={关键词}&pg=1` 搜索 → 取结果中名称包含关键词的条目 → 选 `vod_play_from` 中 m3u8 线路 → 首集 m3u8（若有 master 取 variant）→ 首个分片（本清单均拿到 HTTP 206 可读字节）。原始输出保存在工作目录 `_p2/candidates_cms_probe.json`、`_p2/candidates_cms_probe2.json`。

**状态（2026-12-26 16:50）：用户已选定 1、4、5，现均为活动源。** `kf_baidu`、`kf_feifan`、`kf_uku` 写入 `index.json`（版本 2026.12.26.12）。非凡/U酷曾在 .11 因 403 回退；复查 403 正文为 `The region has been denied`，由代理出口 IP 触发，关闭 VPN 直连后两者播放列表恢复 HTTP 200，已在 .12 恢复并保留说明。下表 2、3、6 仍为候选，未写入索引、不会自动出现。

| 编号 | 建议 id | 名称 | JSON API 基址 | 实测线路 | 搜索命中示例（实测） | 首片源探测 | 状态 / 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `kf_baidu` | 百度资源 | `https://api.apibdzy.com/api.php/provide/vod/` | `dbm3u8` | 海贼王（3 条）、庆余年第一季特别版、流浪地球2、新神榜：哪吒重生粤语 | 200 → 首分片 206 | **已加入（.10）**；综合内容较全，接口稳定；约 7.1s 完成全链路 |
| 2 | `kf_guangsu` | 光速资源 | `https://api.guangsuapi.com/api.php/provide/vod/` | `gsm3u8`（另有 gsyun 线路不选） | 海贼王（12 条）、庆余年第二季、流浪地球3 预告、莲花童子哪吒 | 200 → 首分片 206 | 候选；约 6.1s；兼顾动漫与国产剧 |
| 3 | `kf_subo` | 速播资源 | `https://subocj.com/api.php/provide/vod/` | `subm3u8`（另有 subyun） | 海贼王（12 条）、庆余年第二季、流浪地球3 预告、莲花童子哪吒 | 200 → 首分片 206 | 候选；约 6.6s；与光速返回条目高度相似，可能是同一上游，二选一即可 |
| 4 | `kf_feifan` | 非凡资源 | `https://api.ffzyapi.com/api.php/provide/vod/` | `ffm3u8`（另有 feifan 线路） | 海贼王（1180 集、日韩动漫）、庆余年第二季粤语、哪吒短剧；master → `2000k/hls/mixed.m3u8` 149 段，首分片 206 | 200 → 首分片 206 | **已加入（.10，.12 恢复）**；App 实测播放《名侦探柯南》成功；媒体 CDN 有地区/IP 限制，代理出口 403 时需直连或换节点；接口 Content-Type 标为 text/html 但正文是合法 JSON |
| 5 | `kf_uku` | U酷影视 | `https://api.ukuapi88.com/api.php/provide/vod/` | `ukm3u8`（另有 ukyun） | 海贼王（17 条，动漫）、庆余年第二季、流浪地球2：再次冒险、哪吒之魔童闹海（动漫电影） | 200 → 首分片 206 | **已加入（.10，.12 恢复）**；App 实测《名侦探柯南》第001集（ubf3）成功；部分新条目走 `ukzy.ukubf4.com` 在当前网络连接被重置/403，暂不可播；媒体 CDN 有地区/IP 限制；约 6.0s |
| 6 | `kf_haohua` | 豪华资源 | `https://hhzyapi.com/api.php/provide/vod/` | `hhm3u8`（另有 hhyun） | 海贼王（12 条、日本动漫、370 段）、庆余年第二季、流浪地球3 预告、莲花童子哪吒 | 200 → 首分片 206 | 候选；与光速/速播返回条目相似，可能同上游；作冗余候选 |

## 未列为候选 / 已排除

- **魔都动漫** `caiji.moduapi.cc`：与现有 `kf_modu`（魔都资源）同一 URL，重复，已剔除。
- **金鹰点播** `jinyingzy.com`：与现有 `kf_jinying` 同一 URL，重复，已剔除。
- **无广 1 线（非凡）** `yonghu.ffzyapi8.com/.../from/ffm3u8/at/json/`：搜索正常，但为非凡资源的镜像/同上游，不单独计入。
- **艾旦影视** `lovedan.net`：搜索与海贼王流可通，但部分关键词返回成人向标题，内容混杂，不建议默认加入（若用户坚持可单独考虑）。
- **360 资源**（`360zy.com`/`360zyzz.com`）：第一轮因 `vod_play_from` 仅 `360zy`（线路名不含 m3u8）而排除；第二轮已确认选集 URL 为标准 `.m3u8`，改用 `roadFilter: "360zy"` 后收录（见上）。
- 其余本轮失败（HTTP 0/超时/非 JSON/不支持搜索）：天空资源、飞速资源、麻花资源、极速资源、量子资源、卧龙、新浪、豆瓣、索尼、暴雪/暴风、电影天堂、黑木耳、猫眼、茅台、鱼乐、天涯、丫丫、速博、牛牛、1080、优质、快车、闪电、樱花、iKun、最大点播/最大资源（返回无关）、旺旺、飘零、酷点、快播、乐活、淘片、39、八戒、CK（空）等。多为站群域名失效、被拦截或只在代理网络可用，未进入候选。
- 候选并非永久保证：MacCMS 站群改域名/换线路很常见，上线前应再跑一次 `python scripts/validate.py --online` 与真实播放验证。

## 候选加入方式（1/4/5 已按此执行；2/3/6 后续同样处理）

1. 在 `sources/video/` 按上表 id 写 `kanfan.video.v1` JSON（参考 `sources/video/kf_modu.json` 的 `api.search`/`api.episodes`，`roadFilter: m3u8`）。
2. 在 `index.json` 的 `sources` 登记；递增 `version`/更新 `updatedAt`；README 更新计数。
3. `python scripts/validate.py`（可加 `--online`），commit + push；看番在「源管理 → 从 GitHub 选择源」里手动勾选新增候选后同步。
