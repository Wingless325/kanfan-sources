#!/usr/bin/env python3
"""看番源仓库校验脚本：python scripts/validate.py [--online]

零第三方依赖，直接用于本地与 GitHub Actions。
"""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"novel", "video", "feed"}
ID_RE = re.compile(r"^[a-z0-9_]+$")
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def load_json(rel: str):
    path = ROOT / rel
    if not path.is_file():
        fail(f"缺少文件: {rel}")
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"JSON 解析失败 {rel}: {exc}")
        return None


def https_url(value, where: str, required: bool = True) -> None:
    if not isinstance(value, str) or not value:
        if required or (value not in (None, "")):
            fail(f"{where}: 需要 https URL")
        return
    if value.startswith("https://"):
        return
    if value.startswith("//"):
        return
    fail(f"{where}: 必须使用 https（收到 {value[:40]}）")


def check_source(rel: str, entry: dict, index: dict) -> None:
    src = load_json(rel)
    if not isinstance(src, dict):
        fail(f"{rel}: 必须是 JSON 对象")
        return
    sid = src.get("id")
    if not isinstance(sid, str) or not ID_RE.match(sid):
        fail(f"{rel}: 非法 id")
    if sid != entry.get("id"):
        fail(f"{rel}: id={sid} 与 index 中的 {entry.get('id')} 不一致")
    if src.get("kind") != entry.get("kind") or src.get("kind") not in KINDS:
        fail(f"{rel}: kind 与 index 不一致或非法")
    if not isinstance(src.get("name"), str) or not src["name"].strip():
        fail(f"{rel}: name 不能为空")
    if not isinstance(src.get("enabled"), bool):
        fail(f"{rel}: enabled 必须是布尔值")
    if "description" not in src:
        fail(f"{rel}: 缺少 description")
    https_url(src.get("baseUrl"), f"{rel}.baseUrl")
    kind = src.get("kind")
    if kind == "novel":
        search, detail, chapter = src.get("search") or {}, src.get("detail") or {}, src.get("chapter") or {}
        if not all(isinstance(search.get(k), str) and search.get(k) for k in ("url", "list", "title")):
            fail(f"{rel}: novel search 需要 url/list/title")
        if "{keyword}" not in (search.get("url") or ""):
            fail(f"{rel}: novel search.url 必须含 {{keyword}}")
        if not detail.get("toc"):
            fail(f"{rel}: novel detail.toc 不能为空")
        if not chapter.get("content"):
            fail(f"{rel}: novel chapter.content 不能为空")
    elif kind == "video":
        search, detail, play = src.get("search") or {}, src.get("detail") or {}, src.get("play") or {}
        if not all(isinstance(search.get(k), str) and search.get(k) for k in ("url", "list", "title")):
            fail(f"{rel}: video search 需要 url/list/title")
        if not detail.get("episodes"):
            fail(f"{rel}: video detail.episodes 不能为空")
        if not (play.get("selector") or play.get("regex")):
            fail(f"{rel}: video play 需要 selector 或 regex")
    elif kind == "feed":
        feed = src.get("feed") or {}
        for key in ("url", "list", "play"):
            if not isinstance(feed.get(key), str) or not feed.get(key):
                fail(f"{rel}: feed.{key} 不能为空")
        if feed.get("format", "json") not in ("json", "html"):
            fail(f"{rel}: feed.format 只能是 json 或 html")
        https_url(src.get("baseUrl"), f"{rel}.baseUrl")
        if not str(src.get("baseUrl", "")).endswith("/"):
            fail(f"{rel}: feed baseUrl 建议以 / 结尾")
    bad_words = ["破解", "绕过付费", "盗版", "付费墙", "drm removal"]
    if any(word in json.dumps(src, ensure_ascii=False).lower() for word in bad_words):
        fail(f"{rel}: 描述或规则含高风险词，请人工审核合规性")
    if not src.get("enabled") and entry.get("enabled"):
        fail(f"{rel}: enabled={src.get('enabled')} 与 index 中 enabled=true 矛盾")


def validate_online(index: dict) -> None:
    raw = f"https://raw.githubusercontent.com/{index['repo']}/{index['branch']}/"
    probes = [raw + "index.json", raw + "feeds/showcase.json"]
    sources = index.get("sources") or []
    for entry in sources[:2]:
        probes.append(raw + str(entry.get("path")))
    feed_rel = "feeds/showcase.json"
    feed = load_json(feed_rel)
    for idx, item in enumerate((feed or {}).get("items", []), 1):
        play = item.get("play", "")
        https_url(play, f"feeds/showcase.json items[{idx}].play")
    for url in probes:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "KanFan-Validator/1.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                if resp.status != 200:
                    fail(f"在线校验失败 {url}: HTTP {resp.status}")
        except Exception as exc:  # noqa: BLE001
            fail(f"在线校验失败 {url}: {exc}")


def main() -> int:
    index = load_json("index.json")
    if not isinstance(index, dict):
        print("\n".join(errors) or "index.json 格式错误")
        return 1
    for key in ("repo", "branch", "version", "updatedAt"):
        if not index.get(key):
            fail(f"index.{key} 不能为空")
    official = index.get("official") or []
    seen_official = set()
    for idx, item in enumerate(official):
        where = f"official[{idx}] ({item.get('id')})"
        oid = item.get("id")
        if not isinstance(oid, str) or not ID_RE.match(oid):
            fail(f"{where}: 非法 id")
        if oid in seen_official:
            fail(f"{where}: id 重复")
        seen_official.add(oid)
        if item.get("category") not in ("anime", "novel"):
            fail(f"{where}: category 只能是 anime 或 novel")
        if not isinstance(item.get("color"), str) or not HEX_RE.match(item["color"]):
            fail(f"{where}: color 非法")
        https_url(item.get("homepage"), f"{where}.homepage")
        search = item.get("searchUrl", "")
        https_url(search, f"{where}.searchUrl")
        if "{keyword}" not in search:
            fail(f"{where}: searchUrl 必须包含 {{keyword}}")
        if not item.get("name") or not item.get("note"):
            fail(f"{where}: name/note 不能为空")
    sources = index.get("sources") or []
    seen_sources = set()
    if not sources:
        fail("index.sources 不能为空")
    for idx, entry in enumerate(sources):
        sid = entry.get("id")
        where = f"sources[{idx}] ({sid})"
        if not isinstance(sid, str) or not ID_RE.match(sid):
            fail(f"{where}: 非法 id")
        if sid in seen_sources:
            fail(f"{where}: id 重复")
        seen_sources.add(sid)
        rel = entry.get("path", "")
        if not isinstance(rel, str) or not re.match(r"^sources/(novel|video|feed)/[a-z0-9_]+\.json$", rel):
            fail(f"{where}: path 非法")
            continue
        if not (ROOT / rel).is_file():
            fail(f"{where}: 文件不存在 {rel}")
            continue
        if entry.get("kind") not in KINDS:
            fail(f"{where}: kind 非法")
        check_source(rel, entry, index)
    feed = load_json("feeds/showcase.json")
    # AnimeFlow 兼容源包（可选）：一份索引携带多份原始插件配置。
    af_pointer = index.get("animeflow")
    if isinstance(af_pointer, dict):
        af_rel = af_pointer.get("path", "")
        af = load_json(af_rel) if isinstance(af_rel, str) and af_rel else None
        if isinstance(af, dict):
            af_sources = af.get("sources") or []
            if not af_sources:
                fail(f"{af_rel}: sources 为空")
            if af_pointer.get("count") not in (None, len(af_sources)):
                fail(f"{af_rel}: count 与 sources 数量不一致")
            for i, item in enumerate(af_sources):
                where = f"{af_rel}.sources[{i}] ({item.get('id')})"
                aid = item.get("id", "")
                if not isinstance(aid, str) or not re.match(r"^af_[a-z0-9_]+$", aid):
                    fail(f"{where}: 非法 id")
                    continue
                if aid in seen_sources:
                    fail(f"{where}: id 与主索引重复")
                cfg = item.get("config")
                if not isinstance(cfg, dict) or not cfg.get("name") or cfg.get("api") is None:
                    fail(f"{where}: config 缺少 name/api")
                    continue
                if str(cfg.get("api")) not in ("1", "2", "3"):
                    fail(f"{where}: 仅支持 AnimeFlow api 1/2/3（收到 {cfg.get('api')}）")
                rel = item.get("file", "")
                if not isinstance(rel, str) or not rel.startswith("animeflow/plugins/") or not (ROOT / rel).is_file():
                    fail(f"{where}: 原始插件文件不存在 {rel}")
                else:
                    raw_cfg = load_json(rel)
                    if raw_cfg != cfg:
                        fail(f"{where}: config 与 {rel} 原始文件不一致")
    if isinstance(feed, dict):
        items = feed.get("items") or []
        if not items:
            fail("feeds/showcase.json: items 为空")
        for i, item in enumerate(items, 1):
            for key in ("id", "title", "author", "desc", "play"):
                if not item.get(key):
                    fail(f"feeds/showcase.json items[{i}]: 缺少 {key}")
            https_url(item.get("play"), f"feeds/showcase.json items[{i}].play")
    if "--online" in sys.argv:
        validate_online(index)
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for err in errors:
            print(" -", err)
        return 1
    enabled = sum(1 for s in sources if s.get("enabled"))
    print(f"OK: {len(official)} official entries, {len(sources)} sources ({enabled} enabled), {len((feed or {}).get('items', []))} feed items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
