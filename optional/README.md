# optional · 暂不进入索引的留档配置

这里的 JSON **不在 `index.json` 中**，看番不会自动同步，也不能当作"当前可用源"宣传。保留它们是为了在源站恢复、换域名或网络可达时方便手动导入与复测。

| 文件 | 原 id / 名称 | 原因 | 状态 |
| --- | --- | --- | --- |
| `kf_wujin.json` | 无尽资源 | 搜索忽略 `wd` 关键词返回最新无关内容；首分片连接被源站中断 | 不推荐 |
| `kf_zui.json` | 最大资源 | 搜索忽略关键词、结果与请求无关 | 不推荐 |
| `kf_neosek.json` | NeoSekai | 旧域名 `neosek.ai` 已跳转/被劫持；新域名 `neosekai.net` 当前 403 | 失效留档 |
| `kf_moonci.json` | 月之祠 | 本轮本机 DNS 解析失败；公共 DNS 显示站点可访问 | 网络依赖 |
| `wikisource_zh.json` | 中文维基文库 | 本轮直连 16s 超时（此前可用） | 网络依赖 |
| `kf_baozimh.json` | 包子漫画（`kf_baozimh`） | 2026-12-31 健康复检：`twmanga.com` 302 到 `cn.dzmanga.com` 后返回 403 `challenge_required`（需 JS gatekeeper）；`cn.bzmanga.com` 超时，`tw.baozimh.com`、`www.baozimh.com`、`cn.dzmanga.com` 等入口 403/302→403。规则源无浏览器会话无法通过验证 | 站点风控期间留档；恢复后可复测移回 |

复测记录（2026-12-26 15:17–15:36，看番 `VideoEngine` / `RuleEngine` 真实搜索、选集、解析；小说逐章抓取）：

- `kf_ruyi` 如意资源已于 2026-12-28 直连复测通过（搜索、选集、master m3u8 与首分片 206），已移回 `sources/video/kf_ruyi.json` 并在 `index.json` v2026.12.28.13 恢复。
- 2026-12-31：`kf_ruyi` 主采集域名 `cj.rycjapi.com` 直连超时；按如意官方帮助中心改用备用 1 `https://cj.rytvapi.com/api.php/provide/vod/`（备用 2 `https://bycj.rytvapi.com/api.php/provide/vod/`），已在 `sources/video/kf_ruyi.json` 和 `index.json` v2026.12.31.2 更新。
- 2026-12-31：`kf_baozimh`（包子漫画）移入 `optional/kf_baozimh.json`：`twmanga.com` 现 302 → `cn.dzmanga.com` 403 `challenge_required`，无法用纯规则源通过 JS 风控。`kf_ruyi` 与 `kf_baozimh` 是两种不同处置（前者改官方备用域名恢复，后者因验证码暂离活动索引）。
- `kf_moonci` / `wikisource_zh` 不是被判定永久失效，而是**在本机直连网络下不可用**；如你的网络可访问，可以自行导入并实测后再提 PR 放回索引。
- 恢复某个源前，请确认搜索关键字、选集、首条线路媒体可达（HTTP 200/206 或可播放 mp4），再改 `index.json` 并跑 `python scripts/validate.py`。

## 2026-12-26 16:05 曾回退、16:50 已恢复的两个源（不在本目录）

- `kf_feifan`（非凡资源）与 `kf_uku`（U酷影视）在 .11 曾因 App 播放返回 HTTP 403 回退到本目录。
- 16:41 读取 403 正文确认 `The region has been denied`，当时代理出口 IP `77.93.89.253` 被媒体 CDN 按地区拒绝；关闭 VPN 直连后，master m3u8 与子播放列表均恢复 HTTP 200。
- 16:50 起两者已移回 `sources/video/` 并在 `index.json` v2026.12.26.12 恢复上架。直连下 App 内实测：非凡《航海王鱼人岛篇特别编辑版》第01集、U酷《名侦探柯南》第01集均播放成功。
- 已知差异：U酷部分新条目指向 `ukzy.ukubf4.com`，当前直连连接被重置、代理下 403，这部分条目暂不可播；`ukzy.ukubf3.com` 的条目可播。若使用代理/VPN 节点再次遇到 403，请切换直连或可用节点。

结论：这两家属于同一类采集站群，搜索 API 与媒体 CDN 分离，媒体域名存在短时放行后防盗链/风控 403 的情况；直连且未被地区限制时可播，若再次出现 403 请切换网络，长期稳定性仍需观察。
