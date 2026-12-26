# optional · 暂不进入索引的留档配置

这里的 JSON **不在 `index.json` 中**，看番不会自动同步，也不能当作"当前可用源"宣传。保留它们是为了在源站恢复、换域名或网络可达时方便手动导入与复测。

| 文件 | 原 id / 名称 | 原因 | 状态 |
| --- | --- | --- | --- |
| `kf_wujin.json` | 无尽资源 | 搜索忽略 `wd` 关键词返回最新无关内容；首分片连接被源站中断 | 不推荐 |
| `kf_zui.json` | 最大资源 | 搜索忽略关键词、结果与请求无关 | 不推荐 |
| `kf_neosek.json` | NeoSekai | 旧域名 `neosek.ai` 已跳转/被劫持；新域名 `neosekai.net` 当前 403 | 失效留档 |
| `kf_ruyi.json` | 如意资源 | 2026-12-26 本轮直连 `cj.rycjapi.com` 超时（此前代理网络可用） | 网络依赖 |
| `kf_moonci.json` | 月之祠 | 本轮本机 DNS 解析失败；公共 DNS 显示站点可访问 | 网络依赖 |
| `wikisource_zh.json` | 中文维基文库 | 本轮直连 16s 超时（此前可用） | 网络依赖 |

复测记录（2026-12-26 15:17–15:36，看番 `VideoEngine` / `RuleEngine` 真实搜索、选集、解析；小说逐章抓取）：

- `kf_ruyi` / `kf_moonci` / `wikisource_zh` 不是被判定永久失效，而是**在本机直连网络下不可用**；如你的网络可访问，可以自行导入并实测后再提 PR 放回索引。
- 恢复某个源前，请确认搜索关键字、选集、首条线路媒体可达（HTTP 200/206 或可播放 mp4），再改 `index.json` 并跑 `python scripts/validate.py`。
