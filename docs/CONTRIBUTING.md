# 投稿与审核指南

## 可以投稿的源

- 公开可访问、无需登录的网页或 JSON 接口的声明式解析规则；
- 公有领域、自由许可（CC0 / CC BY / MIT 等）或你自己拥有版权的作品来源；
- 正版平台搜索入口（只保存搜索模板与官网地址）。

## 不接受

在规则中嵌入 token / Cookie / 账号凭据、绕过验证码/付费/DRM、批量抓取登录态内容、真人隐私内容、或包含违法/成人内容的来源。

## 自研视频源 `kanfan.video.v1`

一份规则可以是网页型、接口型或混合型，顶层字段：

```json
{
  "schema": "kanfan.video.v1",
  "id": "kf_example",
  "name": "示例视频源",
  "kind": "video",
  "enabled": true,
  "description": "一句话说明来源与方式",
  "baseUrl": "https://example.com/",
  "play": { "sniff": false }
}
```

- 网页型：`search{url,list,name,link}` + `episodes{lineNames,lines,items}`，选择器为 XPath；`search.url` 必须含 `{keyword}`。
- 接口型：`api.search{request,list,name,source}` 与/或 `api.episodes{request,format,...}`；JSONPath 只支持 `$`、`.a.b`、`[*]`、`[0]`。`format=delimited` 使用 `roadNamesPath` / `roadEpisodesPath` / `roadSeparator` / `episodeSeparator` / `fieldSeparator`，可用 `roadFilter` 只保留名字包含某子串的线路；`format=nested` 使用 `roadsPath` / `episodesPath` / `episodeNamePath` / `episodeUrlPath`，可选 `episodePage` 二次请求。
- 混合型可以同时写 `api.search` 与顶层 `episodes`（例如 JSON 搜索 + 网页选集）。
- `play.sniff`：`false` 仅静态解析；`true` 优先用本机 Chrome / Edge 嗅探公开播放页加载出的真实媒体请求；省略时先静态再嗅探。`play.headers` / `play.referer` 会随返回的流一起交给播放器。

## 提交步骤

1. 在 `sources/<kind>/` 新建 `<id>.json`（`id` 只用小写字母、数字、下划线；视频建议以 `kf_` 开头），在 `index.json` 的 `sources` 登记，并递增 `version`、更新 `updatedAt`。
2. `baseUrl` 必须为 `https://`；默认 `enabled: false` 便于审核，确认后再启用。
3. 运行：

```bash
python scripts/validate.py
```

4. 提交 PR；GitHub Actions 会校验 JSON、索引、路径与规则字段。合并到 `main` 后，App 的「从 GitHub 更新源」即可拉到更新。

## 其他类型字段速查

| 类型 | 必填 |
| --- | --- |
| novel | `baseUrl` `search{url,list,title}`（url 含 `{keyword}`）、`detail.toc`、`chapter.content` |
| feed | `baseUrl`（以 `/` 结尾）、`feed.url`、`feed.list`、`feed.play`；`feed.format` 为 `json` 或 `html` |
| video（旧版，仅兼容模板） | `baseUrl` `search{url,list,title}`、`detail.episodes`、`play.selector` 或 `play.regex` |
