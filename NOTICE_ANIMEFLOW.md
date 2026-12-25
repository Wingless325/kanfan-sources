# AnimeFlow 兼容源说明

`animeflow/` 目录是看番（KanFan，MIT）的**运行时插件包**，用于兼容第三方开源项目 AnimeFlow 的源配置格式。

- 上游资源仓库：<https://github.com/openAnimeFlow/animeFlow-assets>（20 个远程源，`plugins/*.json`）
- 上游程序仓库：<https://github.com/openAnimeFlow/AnimeFlow>（内置源 `assets/plugins/xfdmnext.json`）
- AnimeFlow 本体以 **AGPL-3.0** 许可发布；资源仓库中的插件配置没有单独声明开源许可，版权归各原作者。看番没有复制 AnimeFlow 的程序代码，只按运行时需要拉取、保存与解析其公开插件配置；如需再分发这些配置，请自行确认是否符合上游许可。
- `animeflow/plugins/*.json` 保持原始文件内容；`animeflow/index.json` 只是在外层增加 `id/name/api/version/file/origin` 等索引字段。
- 看番不绕过付费、登录、DRM 或验证码，不代理或托管视频。源站内容与服务由对应站点负责，可用性会随站点改版、风控和地区网络变化。

如上游权利方希望看番移除对应配置，删除 `animeflow/` 下相关条目并重新同步即可。
