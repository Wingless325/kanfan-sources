#!/usr/bin/env python3
"""构建 animeflow/index.json 源包。

用法：
  python scripts/build_animeflow_pack.py --refresh   # 先从 GitHub 上游刷新 21 个原始插件
  python scripts/build_animeflow_pack.py             # 只用本地 animeflow/plugins/ 重建索引
  python scripts/build_animeflow_pack.py --assets-dir D:/path/to/plugins --bundled D:/path/xfdmnext.json

只搬运 / 索引上游原始配置，不修改插件规则内容。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AF = ROOT / "animeflow"
PLUGINS = AF / "plugins"
UA = {"User-Agent": "KanFan-SourceBuilder/1.0"}
ASSETS = "https://raw.githubusercontent.com/openAnimeFlow/animeFlow-assets/main/plugins/"
BUNDLED = "https://raw.githubusercontent.com/openAnimeFlow/AnimeFlow/main/assets/plugins/xfdmnext.json"


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--assets-dir", default="")
    ap.add_argument("--bundled", default="")
    ap.add_argument("--bump", action="store_true", help="把版本日期升级到今天")
    args = ap.parse_args()
    PLUGINS.mkdir(parents=True, exist_ok=True)

    old_path = AF / "index.json"
    old = json.loads(old_path.read_text(encoding="utf-8")) if old_path.is_file() else {}
    old_items = {i.get("slug"): i for i in old.get("sources", []) if isinstance(i, dict)}

    files: list[tuple[str, str, str]] = []
    if args.assets_dir:
        ad = Path(args.assets_dir)
        idx = json.loads((ad / "index.json").read_text(encoding="utf-8"))
        for entry in idx:
            f = entry.get("path", "")
            if f.endswith(".json"):
                files.append((f, str(ad / f), ASSETS + f))
        files.append(("xfdmnext.json", args.bundled, BUNDLED))
    elif args.refresh:
        idx = json.loads(get(ASSETS + "index.json").decode("utf-8"))
        for entry in idx:
            f = entry.get("path", "")
            if f.endswith(".json"):
                (PLUGINS / f).write_bytes(get(ASSETS + f))
                files.append((f, str(PLUGINS / f), ASSETS + f))
        (PLUGINS / "xfdmnext.json").write_bytes(get(BUNDLED))
        files.append(("xfdmnext.json", str(PLUGINS / "xfdmnext.json"), BUNDLED))
    else:
        names = sorted(f for f in PLUGINS.glob("*.json"))
        for p in names:
            slug = p.stem
            origin = (old_items.get(slug) or {}).get("origin") or (BUNDLED if slug == "xfdmnext" else ASSETS + p.name)
            files.append((p.name, str(p), origin))
        files.sort(key=lambda x: x[0] != "xfdmnext.json")  # 保持内置源在末尾

    items = []
    for f, path, origin in files:
        cfg = json.loads(Path(path).read_text(encoding="utf-8"))
        slug = f[:-5]
        prev = old_items.get(slug, {})
        items.append({
            "id": "af_" + slug,
            "name": cfg.get("name", slug),
            "slug": slug,
            "version": cfg.get("version", ""),
            "api": str(cfg.get("api", "")),
            "file": "animeflow/plugins/" + f,
            "origin": origin,
            "config": cfg,
        })
    today = dt.date.today().strftime("%Y.%m.%d")
    ver = old.get("version", today + ".2")
    if args.refresh or args.bump:
        ver = today + ".2"
    pack = {
        "schema": 1,
        "name": "AnimeFlow 源包（看番借用）",
        "upstream": "https://github.com/openAnimeFlow/animeFlow-assets",
        "upstream_bundled": "https://github.com/openAnimeFlow/AnimeFlow",
        "description": "运行时借用 AnimeFlow 的源配置：20 个上游远程源 + 1 个 AnimeFlow 内置源 xfdmnext，共 21 个。看番通过 AnimeFlowEngine 兼容其 api1/api3 XPath 与 api2 JSON 规则。",
        "license_note": "插件配置来自 AnimeFlow 上游仓库；AnimeFlow 本体为 AGPL-3.0，上游资源仓库未声明独立许可。看番只做运行时拉取与格式兼容，不复制其程序代码；配置版权归原作者。",
        "version": ver,
        "count": len(items),
        "sources": items,
    }
    old_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    root_path = ROOT / "index.json"
    root = json.loads(root_path.read_text(encoding="utf-8"))
    if args.refresh or args.bump:
        root["version"] = ver
        root["updatedAt"] = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    root["animeflow"] = {
        "path": "animeflow/index.json",
        "count": len(items),
        "upstream": "https://github.com/openAnimeFlow/animeFlow-assets",
        "note": "AnimeFlow 源包：20 个远程源 + 内置 xfdmnext，共 21 个；应用同步后以 af_* 视频源并入源管理。",
    }
    root_path.write_text(json.dumps(root, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"built {len(items)} AnimeFlow sources, version {ver}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
