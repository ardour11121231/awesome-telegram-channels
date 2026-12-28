#!/usr/bin/env python3
"""
Refresh live subscriber counts and active status from channels.closetg.cc
for the curated whitelist in data/channels.json, then regenerate README.md
and README.en.md. Zero third-party dependencies (Python 3.11+ stdlib only).
"""

from __future__ import annotations

import concurrent.futures
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "channels.json"
API_BASE = "https://channels.closetg.cc/api/channels"
SITE_URL = "https://channels.closetg.cc"
USER_AGENT = "Mozilla/5.0 (compatible; AwesomeTelegramChannelsBot/1.0)"


def fetch_json(url: str) -> tuple[int, dict[str, Any] | None]:
    """Fetch JSON via curl (handles Cloudflare TLS cleanly on GitHub runners)."""
    cmd = [
        "curl",
        "-sS",
        "-A",
        USER_AGENT,
        "--max-time",
        "15",
        "-w",
        "\n%{http_code}",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return 0, None
    body, _, code_str = res.stdout.rpartition("\n")
    try:
        code = int(code_str.strip())
    except ValueError:
        return 0, None
    if code != 200:
        return code, None
    try:
        return code, json.loads(body)
    except json.JSONDecodeError:
        return code, None


def fetch_total_indexed() -> int | None:
    code, data = fetch_json(f"{API_BASE}/list-channels?offset=0")
    if code == 200 and data and isinstance(data.get("total_count"), int):
        return data["total_count"]
    return None


def refresh_channel(entry: dict[str, Any]) -> tuple[dict[str, Any], str]:
    cid = entry["channel_id"]
    code, live = fetch_json(f"{API_BASE}/get-channel?channel_id={cid}")
    if code in (403, 404):
        return entry, "removed"
    if code != 200 or not live:
        return entry, "unchanged"
    if live.get("is_adult"):
        return entry, "removed"

    updated = dict(entry)
    if isinstance(live.get("subscriber_count"), int) and live["subscriber_count"] > 0:
        updated["subscribers"] = live["subscriber_count"]
    if isinstance(live.get("has_recent_posts"), bool):
        updated["active"] = live["has_recent_posts"]
    if live.get("username"):
        updated["username"] = live["username"]
    return updated, "updated"


def fmt_subs(n: int) -> str:
    if n >= 10000:
        return f"{n / 10000:.1f}w"
    return f"{n:,}"


def fmt_subs_en(n: int) -> str:
    if n >= 1000:
        return f"{n / 1000:.1f}k"
    return f"{n:,}"


def esc(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def render_zh(payload: dict[str, Any], today: str) -> str:
    categories = payload["categories"]
    channels = payload["channels"]
    total_indexed = payload.get("total_indexed", 98000)

    by_cat: dict[str, list[dict[str, Any]]] = {c["id"]: [] for c in categories}
    for ch in channels:
        if ch["category"] in by_cat:
            by_cat[ch["category"]].append(ch)
    for items in by_cat.values():
        items.sort(key=lambda x: (-int(x.get("subscribers", 0)), x["name"]))

    top_all = sorted(channels, key=lambda x: -int(x.get("subscribers", 0)))[:15]
    active_count = sum(1 for c in channels if c.get("active", True))

    lines: list[str] = [
        '<div align="center">',
        "",
        "# 精选中文 Telegram 频道大全",
        "",
        "**简体中文** · [English](README.en.md)",
        "",
        f"[![在线搜索](https://img.shields.io/badge/%E5%9C%A8%E7%BA%BF%E6%90%9C%E7%B4%A2-{total_indexed:,}+%20%E9%A2%91%E9%81%93-2AABEE?style=for-the-badge&logo=telegram&logoColor=white)]({SITE_URL}/)",
        f"[![精选收录](https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E9%A2%91%E9%81%93-{len(channels)}%20%E4%B8%AA-16a34a?style=for-the-badge)](#主题目录)",
        f"[![主题分类](https://img.shields.io/badge/%E4%B8%BB%E9%A2%98%E5%88%86%E7%B1%BB-{len(categories)}%20%E5%A4%A7%E7%B1%BB-6366f1?style=for-the-badge)](#主题目录)",
        f"[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E4%BA%8E-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"### 👉 [打开网页版：免登录直看频道内容 · 搜索 {total_indexed:,}+ 中文频道与 7 天消息正文]({SITE_URL}/) 👈",
        "",
        "</div>",
        "",
        "> **这份清单有什么不同？**",
        "> - **点开即看，免装客户端**：下方每一个频道名都直连 [Telegram 中文频道站](https://channels.closetg.cc/) 对应页面，浏览器里直接看图文与历史消息，无需登录 Telegram。",
        f"> - **不止这 {len(channels)} 个**：这里只列人工核验、干净无广告的精选频道；想找更小众的频道或按关键词搜消息正文，直接到 [网页版搜索]({SITE_URL}/) 检索全部 **{total_indexed:,}+** 中文频道。",
        "> - **每日自动保活**：GitHub Actions 每天同步真实订阅数与活跃状态，已封禁、注销或违规的频道自动下架。",
        "",
        "---",
        "",
        '<a id="主题目录"></a>',
        "## 🗂 主题目录",
        "",
        f"共 **{len(categories)}** 个主题分类 · **{len(channels)}** 个干净精选频道（近 7 天活跃 **{active_count}** 个）",
        "",
        "| 分类 | 数量 | 涵盖方向 |",
        "| :--- | :---: | :--- |",
    ]

    for cat in categories:
        cnt = len(by_cat[cat["id"]])
        if cnt == 0:
            continue
        lines.append(
            f'| [{cat["icon"]} {cat["name"]}](#cat-{cat["id"]}) | {cnt} | {esc(cat["summary"])} |'
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 🔥 热门精选 Top 15",
            "",
            "| 频道（点开直接看） | 分类 | 订阅 | 简介 |",
            "| :--- | :--- | ---: | :--- |",
        ]
    )

    cat_names = {c["id"]: f'{c["icon"]} {c["name"]}' for c in categories}
    for ch in top_all:
        url = f'{SITE_URL}/#{ch["channel_id"]}'
        lines.append(
            f'| **[{esc(ch["name"])}]({url})** | {cat_names[ch["category"]]} | {fmt_subs(ch["subscribers"])} | {esc(ch["desc"])} |'
        )

    for cat in categories:
        items = by_cat[cat["id"]]
        if not items:
            continue
        lines.extend(
            [
                "",
                "---",
                "",
                f'<a id="cat-{cat["id"]}"></a>',
                f'## {cat["icon"]} {cat["name"]}（{len(items)}）',
                "",
                f'> {cat["summary"]} · [🔍 在全站搜索更多「{cat["name"]}」频道与消息]({SITE_URL}/)',
                "",
                "| 频道（点开直接看） | 订阅 | 状态 | 简介 |",
                "| :--- | ---: | :---: | :--- |",
            ]
        )
        for ch in items:
            url = f'{SITE_URL}/#{ch["channel_id"]}'
            badge = "🟢 活跃" if ch.get("active", True) else "⚪ 存档"
            lines.append(
                f'| **[{esc(ch["name"])}]({url})** | {fmt_subs(ch["subscribers"])} | {badge} | {esc(ch["desc"])} |'
            )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 📮 收录标准与推荐",
            "",
            "- **收录原则**：只收公开、内容干净、有持续信息增量的中文频道；拒绝色情、赌博、灰产、引流广告与搬运垃圾号。",
            "- **推荐新频道 / 反馈失效**：欢迎直接 [提交 Issue](../../issues/new?template=submit-channel.md)，核验通过后并入白名单。",
            f"- **搜索全量频道**：本页仅保留人工精选；需要按关键词搜全部 **{total_indexed:,}+** 中文频道与消息正文，请直接访问 [channels.closetg.cc]({SITE_URL}/)。",
            "",
            "## 📄 License",
            "",
            "本仓库文档与目录清单采用 [CC BY-NC-SA 4.0](LICENSE) 协议发布。",
            "",
        ]
    )
    return "\n".join(lines)


def render_en(payload: dict[str, Any], today: str) -> str:
    categories = payload["categories"]
    channels = payload["channels"]
    total_indexed = payload.get("total_indexed", 98000)

    by_cat: dict[str, list[dict[str, Any]]] = {c["id"]: [] for c in categories}
    for ch in channels:
        if ch["category"] in by_cat:
            by_cat[ch["category"]].append(ch)
    for items in by_cat.values():
        items.sort(key=lambda x: (-int(x.get("subscribers", 0)), x["name"]))

    lines: list[str] = [
        '<div align="center">',
        "",
        "# Awesome Chinese Telegram Channels",
        "",
        "[简体中文](README.md) · **English**",
        "",
        f"[![Search Online](https://img.shields.io/badge/Search%20Online-{total_indexed:,}+%20Channels-2AABEE?style=for-the-badge&logo=telegram&logoColor=white)]({SITE_URL}/)",
        f"[![Curated](https://img.shields.io/badge/Curated-{len(channels)}%20Channels-16a34a?style=for-the-badge)](#categories)",
        f"[![Updated](https://img.shields.io/badge/Updated-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"### 👉 [Open Web Reader & Full-Text Search across {total_indexed:,}+ Chinese Telegram Channels]({SITE_URL}/) 👈",
        "",
        "</div>",
        "",
        f"A clean, human-curated, daily-verified directory of **{len(channels)}** high-signal Chinese Telegram channels across **{len(categories)}** categories.",
        "",
        "- **Read in browser without Telegram**: Every channel link opens directly on [channels.closetg.cc](https://channels.closetg.cc/) — browse posts, images, and search message history without logging in.",
        "- **Daily auto-verification**: GitHub Actions refreshes live subscriber counts and removes dead, banned, or NSFW channels automatically.",
        f"- **Full index**: Looking beyond this curated list? Search all **{total_indexed:,}+** Chinese channels and 7-day post text on [channels.closetg.cc]({SITE_URL}/).",
        "",
        '<a id="categories"></a>',
        "## Categories",
        "",
        "| Category | Channels | Highlights |",
        "| :--- | :---: | :--- |",
    ]

    for cat in categories:
        cnt = len(by_cat[cat["id"]])
        if cnt == 0:
            continue
        top3 = " · ".join(
            f'[{esc(ch["name"])}]({SITE_URL}/#{ch["channel_id"]})'
            for ch in by_cat[cat["id"]][:3]
        )
        lines.append(
            f'| [{cat["icon"]} {cat["name_en"]}](#cat-{cat["id"]}) | {cnt} | {top3} |'
        )

    for cat in categories:
        items = by_cat[cat["id"]]
        if not items:
            continue
        lines.extend(
            [
                "",
                f'<a id="cat-{cat["id"]}"></a>',
                f'### {cat["icon"]} {cat["name_en"]} ({len(items)})',
                "",
                "| Channel (Read Online) | Subscribers | Description |",
                "| :--- | ---: | :--- |",
            ]
        )
        for ch in items:
            url = f'{SITE_URL}/#{ch["channel_id"]}'
            lines.append(
                f'| **[{esc(ch["name"])}]({url})** | {fmt_subs_en(ch["subscribers"])} | {esc(ch["desc"])} |'
            )

    lines.extend(
        [
            "",
            "---",
            "",
            f"Want to search full post text or discover more channels? Visit **[channels.closetg.cc]({SITE_URL}/)**.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    skip_live = "--no-fetch" in sys.argv
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    if not skip_live:
        total = fetch_total_indexed()
        if total:
            payload["total_indexed"] = total

        kept: list[dict[str, Any]] = []
        removed = 0
        updated = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for item, status in pool.map(refresh_channel, payload["channels"]):
                if status == "removed":
                    removed += 1
                    continue
                if status == "updated":
                    updated += 1
                kept.append(item)

        if kept:
            payload["channels"] = kept
        print(f"Refreshed: updated={updated}, removed={removed}, kept={len(payload['channels'])}")

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    payload["updated_at"] = today
    DATA_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "README.md").write_text(render_zh(payload, today), encoding="utf-8")
    (ROOT / "README.en.md").write_text(render_en(payload, today), encoding="utf-8")
    print(f"Generated README.md & README.en.md ({len(payload['channels'])} channels)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
