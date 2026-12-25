# 投稿与审核指南

## 可以投稿的源

- 公有领域、自由许可（CC0 / CC BY / MIT 等）或你自己拥有版权的作品；
- 官方公开 API / RSS / 开放目录，不需要登录、不绕过付费墙、不破解 DRM；
- 合法视频平台的正版搜索入口（只保存搜索模板，不抓取视频地址）。

## 不接受

盗版采集站、付费章节/视频抓取、DRM 或签名破解、验证码绕过、批量登录态爬取、在规则中嵌入 token/cookie、真人隐私内容。

## 提交步骤

1. 复制 `sources/<kind>/template_<kind>.json` 为 `sources/<kind>/<你的源 id>.json`，`id` 只用小写字母、数字、下划线。
2. 修改 `baseUrl` 与选择器；URL 必须 `https://`。默认把 `enabled` 设为 `false`，在 PR 中说明来源授权方式，审核通过后再开启。
3. 在 `index.json` 的 `sources` 中登记 `id / name / kind / description / path / enabled`，并递增 `version`、更新 `updatedAt`。
4. 本地运行：

```bash
python scripts/validate.py
```

5. 提交 PR；GitHub Actions 会再次校验。合并到 `main` 后，看番 App 的「从 GitHub 更新源」即可拉到更新。

## 规则字段速查

选择器写法：`CSS选择器` 或 `CSS选择器@属性`。`@href` / `@src` 表示当前元素的属性。

| 类型 | 必填 |
| --- | --- |
| novel | `baseUrl` `search{url,list,title}`（url 含 `{keyword}`）、`detail.toc`、`chapter.content` |
| video | `baseUrl` `search{url,list,title}`、`detail.episodes`、`play.selector` 或 `play.regex` |
| feed | `baseUrl`（以 `/` 结尾）、`feed.url`、`feed.list`、`feed.play`；`feed.format` 为 `json` 或 `html` |

`search.url` / `feed.url` 可使用 `{keyword}`（仅 search）与 `{page}`。
