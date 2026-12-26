# 候选源（尚未加入 index.json，等用户选择）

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
- **360 资源**（`360zy.com`/`360zyzz.com`）：搜索有结果，但 `vod_play_from` 仅 `360zy` 非 m3u8 线路，当前看番 `roadFilter: m3u8` 用不了。
- 其余本轮失败（HTTP 0/超时/非 JSON/不支持搜索）：天空资源、飞速资源、麻花资源、极速资源、量子资源、卧龙、新浪、豆瓣、索尼、暴雪/暴风、电影天堂、黑木耳、猫眼、茅台、鱼乐、天涯、丫丫、速博、牛牛、1080、优质、快车、闪电、樱花、iKun、最大点播/最大资源（返回无关）、旺旺、飘零、酷点、快播、乐活、淘片、39、八戒、CK（空）等。多为站群域名失效、被拦截或只在代理网络可用，未进入候选。
- 候选并非永久保证：MacCMS 站群改域名/换线路很常见，上线前应再跑一次 `python scripts/validate.py --online` 与真实播放验证。

## 候选加入方式（1/4/5 已按此执行；2/3/6 后续同样处理）

1. 在 `sources/video/` 按上表 id 写 `kanfan.video.v1` JSON（参考 `sources/video/kf_modu.json` 的 `api.search`/`api.episodes`，`roadFilter: m3u8`）。
2. 在 `index.json` 的 `sources` 登记；递增 `version`/更新 `updatedAt`；README 更新计数。
3. `python scripts/validate.py`（可加 `--online`），commit + push；看番在「源管理 → 从 GitHub 选择源」里手动勾选新增候选后同步。
