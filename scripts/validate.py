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
KINDS = {"novel", "video", "feed", "manga"}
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


def check_native_video(rel: str, src: dict) -> None:
    """校验看番自研视频规则 kanfan.video.v1（网页 XPath / JSON API / 嗅探）。"""
    api = src.get("api")
    search = src.get("search")
    episodes = src.get("episodes")
    has_api = isinstance(api, dict)
    if not has_api:
        if not isinstance(search, dict) or not all(isinstance(search.get(k), str) and search.get(k) for k in ("url", "list", "name")):
            fail(f"{rel}: 自研视频源需要网页 search{{url,list,name,link}} 或 api.search")
        if "{keyword}" not in str((search or {}).get("url", "")):
            fail(f"{rel}: search.url 必须含 {{keyword}}")
    else:
        api_search = api.get("search")
        if isinstance(api_search, dict):
            req = api_search.get("request") or {}
            if not isinstance(req, dict) or not str(req.get("url", "")).startswith("https://"):
                fail(f"{rel}: api.search.request.url 需要 https URL")
            for key in ("list", "name", "source"):
                if not isinstance(api_search.get(key), str) or not api_search.get(key):
                    fail(f"{rel}: api.search 缺少 {key}")
        elif not isinstance(search, dict) or not all(isinstance(search.get(k), str) and search.get(k) for k in ("url", "list", "name")):
            fail(f"{rel}: 自研视频源需要 search 或 api.search")
        api_eps = api.get("episodes")
        if api_eps is not None:
            if not isinstance(api_eps, dict):
                fail(f"{rel}: api.episodes 必须是对象")
            else:
                req = api_eps.get("request") or {}
                if not isinstance(req, dict) or not str(req.get("url", "")).startswith("https://"):
                    fail(f"{rel}: api.episodes.request.url 需要 https URL")
                fmt = api_eps.get("format")
                if fmt == "delimited":
                    for key in ("roadNamesPath", "roadEpisodesPath"):
                        if not isinstance(api_eps.get(key), str) or not api_eps.get(key):
                            fail(f"{rel}: api.episodes({fmt}) 缺少 {key}")
                elif fmt == "nested":
                    for key in ("episodesPath", "episodeUrlPath"):
                        if not isinstance(api_eps.get(key), str) or not api_eps.get(key):
                            fail(f"{rel}: api.episodes(nested) 缺少 {key}")
                else:
                    fail(f"{rel}: api.episodes.format 只能是 delimited 或 nested")
    if episodes is None and not (has_api and isinstance(api.get("episodes"), dict)):
        fail(f"{rel}: 自研视频源需要 episodes 或 api.episodes")
    if episodes is not None:
        if not isinstance(episodes, dict):
            fail(f"{rel}: episodes 必须是对象")
        else:
            for key in ("lines", "items"):
                if not isinstance(episodes.get(key), str) or not episodes.get(key):
                    fail(f"{rel}: episodes 缺少 {key}")
    play = src.get("play")
    if play is not None and not isinstance(play, dict):
        fail(f"{rel}: play 必须是对象")
    elif isinstance(play, dict) and "sniff" in play and not isinstance(play["sniff"], bool):
        fail(f"{rel}: play.sniff 必须是布尔值")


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
        if src.get("schema") == "kanfan.novel.v1":
            api = src.get("api") or {}
            https_url(api.get("baseUrl"), f"{rel}.api.baseUrl")
            if not isinstance(api.get("source"), str) or not api.get("source"):
                fail(f"{rel}: 轻小说接口源缺少 api.source")
            return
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
        if src.get("schema") == "kanfan.video.v1":
            check_native_video(rel, src)
        else:
            search, detail, play = src.get("search") or {}, src.get("detail") or {}, src.get("play") or {}
            if not all(isinstance(search.get(k), str) and search.get(k) for k in ("url", "list", "title")):
                fail(f"{rel}: video search 需要 url/list/title")
            if not detail.get("episodes"):
                fail(f"{rel}: video detail.episodes 不能为空")
            if not (play.get("selector") or play.get("regex")):
                fail(f"{rel}: video play 需要 selector 或 regex")
    elif kind == "manga":
        if src.get("schema") != "kanfan.manga.v1":
            fail(f"{rel}: 漫画源 schema 必须是 kanfan.manga.v1")
        engine = src.get("engine")
        if engine in ("copymanga", "comizy"):
            https_url(src.get("baseUrl"), f"{rel}.baseUrl")
        else:
            search, detail, chapter = src.get("search") or {}, src.get("detail") or {}, src.get("chapter") or {}
            if not all(isinstance(search.get(k), str) and search.get(k) for k in ("url", "list", "title")):
                fail(f"{rel}: manga search 需要 url/list/title")
            if "{keyword}" not in (search.get("url") or ""):
                fail(f"{rel}: manga search.url 必须含 {{keyword}}")
            if not isinstance(detail.get("title"), str) or not detail.get("title"):
                fail(f"{rel}: manga detail.title 不能为空")
            if not isinstance(detail.get("chapters"), str) or not detail.get("chapters"):
                fail(f"{rel}: manga detail.chapters 不能为空")
            if not isinstance(chapter.get("images"), str) or not chapter.get("images"):
                fail(f"{rel}: manga chapter.images 不能为空")
    elif kind == "feed":
        if src.get("schema") == "kanfan.feed.hongguo.v1":
            feed = src.get("feed") or {}
            https_url(feed.get("url"), f"{rel}.feed.url")
            if src.get("baseUrl") != "https://hongguoduanju.com/":
                fail(f"{rel}: 红果官网源 baseUrl 必须是 https://hongguoduanju.com/")
            return
        if src.get("schema") == "kanfan.feed.overseas.v1":
            http_ok = src.get("baseUrl") == "https://" + str(src.get("baseUrl", ""))[8:]
            https_url(src.get("baseUrl"), f"{rel}.baseUrl")
            ov = src.get("overseas") or {}
            if ov.get("platform") not in ("dramabox", "goodshort", "netshort"):
                fail(f"{rel}: overseas.platform 必须是 dramabox / goodshort / netshort")
            if not isinstance(ov.get("language"), str) or not ov.get("language"):
                fail(f"{rel}: overseas.language 不能为空")
            feed = src.get("feed") or {}
            https_url(feed.get("url"), f"{rel}.feed.url")
            return
        feed = src.get("feed") or {}
        for key in ("url", "play"):
            if not isinstance(feed.get(key), str) or not feed.get(key):
                fail(f"{rel}: feed.{key} 不能为空")
        fmt = feed.get("format", "json")
        if fmt not in ("json", "html"):
            fail(f"{rel}: feed.format 只能是 json 或 html")
        elif fmt == "html":
            if not isinstance(feed.get("item"), str) or not feed.get("item"):
                fail(f"{rel}: html feed.item 不能为空")
        elif not isinstance(feed.get("list"), str):
            fail(f"{rel}: json feed.list 需为字符串（根数组可为空字符串）")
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
    probes = [raw + "index.json"]
    sources = index.get("sources") or []
    for entry in sources:
        if entry.get("enabled"):
            probes.append(raw + str(entry.get("path")))
    probes.append(raw + "feeds/compose_reels.json")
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
        if item.get("category") not in ("anime", "screen", "novel", "manga"):
            fail(f"{where}: category 只能是 anime、screen（影视）、novel 或 manga")
        if not isinstance(item.get("color"), str) or not HEX_RE.match(item["color"]):
            fail(f"{where}: color 非法")
        https_url(item.get("homepage"), f"{where}.homepage")
        search = item.get("searchUrl", "")
        https_url(search, f"{where}.searchUrl")
        if "{keyword}" not in search and search != item.get("homepage"):
            fail(f"{where}: searchUrl 必须包含 {{keyword}}，或没有搜索模板时退回 homepage")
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
        if not isinstance(rel, str) or not re.match(r"^sources/(novel|video|feed|manga)/[a-z0-9_]+\.json$", rel):
            fail(f"{where}: path 非法")
            continue
        if not (ROOT / rel).is_file():
            fail(f"{where}: 文件不存在 {rel}")
            continue
        if entry.get("kind") not in KINDS:
            fail(f"{where}: kind 非法")
        check_source(rel, entry, index)
    curated = load_json("feeds/compose_reels.json")
    if not isinstance(curated, list) or not curated:
        fail("feeds/compose_reels.json: 需要非空数组")
    else:
        for i, item in enumerate(curated, 1):
            if not isinstance(item, dict):
                fail(f"feeds/compose_reels.json items[{i}]: 需要对象")
                continue
            for key in ("id", "title", "author", "description", "video_url"):
                if not item.get(key):
                    fail(f"feeds/compose_reels.json items[{i}]: 缺少 {key}")
            https_url(item.get("video_url"), f"feeds/compose_reels.json items[{i}].video_url")
    if "--online" in sys.argv:
        validate_online(index)
    if errors:
        print(f"FAILED: {len(errors)} issue(s)")
        for err in errors:
            print(" -", err)
        return 1
    enabled = sum(1 for s in sources if s.get("enabled"))
    kinds = {}
    for s in sources:
        kinds[s.get("kind")] = kinds.get(s.get("kind"), 0) + 1
    print(f"OK: {len(official)} official entries, {len(sources)} sources ({enabled} enabled, {kinds}), {len(curated or [])} curated feed items")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
