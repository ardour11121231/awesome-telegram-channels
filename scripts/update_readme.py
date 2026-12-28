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
        f"[![精选收录](https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E9%A2%91%E9%81%93-{len(channels)}%20%E4%B8%AA-16a34a?style=for-the-badge)](#主题目录)",
        f"[![主题分类](https://img.shields.io/badge/%E4%B8%BB%E9%A2%98%E5%88%86%E7%B1%BB-{len(categories)}%20%E5%A4%A7%E7%B1%BB-6366f1?style=for-the-badge)](#主题目录)",
        f"[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E4%BA%8E-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"网页版搜索：[{SITE_URL.removeprefix('https://')}]({SITE_URL}/)（免登录浏览与全文检索 {total_indexed:,}+ 中文频道）",
        "",
        "</div>",
        "",
        "> 收录人工核验、内容干净的中文 Telegram 公开频道，按 16 个主题整理。GitHub Actions 每日同步订阅数与活跃状态，失效或违规频道自动下架。",
        "",
        "---",
        "",
        '<a id="主题目录"></a>',
        "## 🗂 主题目录",
        "",
        f"共 **{len(categories)}** 个主题分类 · **{len(channels)}** 个精选频道（近 7 天活跃 **{active_count}** 个）",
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
            "| 频道 | Username | 分类 | 订阅 | 简介 |",
            "| :--- | :--- | :--- | ---: | :--- |",
        ]
    )

    cat_names = {c["id"]: f'{c["icon"]} {c["name"]}' for c in categories}
    for ch in top_all:
        tg_url = f'https://t.me/{ch["username"]}'
        lines.append(
            f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {cat_names[ch["category"]]} | {fmt_subs(ch["subscribers"])} | {esc(ch["desc"])} |'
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
                f'> {cat["summary"]}',
                "",
                "| 频道 | Username | 订阅 | 状态 | 简介 |",
                "| :--- | :--- | ---: | :---: | :--- |",
            ]
        )
        for ch in items:
            tg_url = f'https://t.me/{ch["username"]}'
            badge = "🟢 活跃" if ch.get("active", True) else "⚪ 存档"
            lines.append(
                f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {fmt_subs(ch["subscribers"])} | {badge} | {esc(ch["desc"])} |'
            )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 📮 收录标准与推荐",
            "",
            "- **收录原则**：只收公开、内容干净、有持续信息增量的中文频道；拒绝色情、赌博、灰产、引流广告与搬运垃圾号。",
            "- **推荐新频道 / 反馈失效**：欢迎 [提交 Issue](../../issues/new?template=submit-channel.md)，核验通过后并入白名单。",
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
        f"[![Curated](https://img.shields.io/badge/Curated-{len(channels)}%20Channels-16a34a?style=for-the-badge)](#categories)",
        f"[![Categories](https://img.shields.io/badge/Categories-{len(categories)}-6366f1?style=for-the-badge)](#categories)",
        f"[![Updated](https://img.shields.io/badge/Updated-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"Web search: [{SITE_URL.removeprefix('https://')}]({SITE_URL}/) (browse & full-text search {total_indexed:,}+ Chinese channels without login)",
        "",
        "</div>",
        "",
        f"A clean, human-curated, daily-verified directory of **{len(channels)}** high-signal Chinese Telegram channels across **{len(categories)}** categories. Subscriber counts and availability are refreshed daily via GitHub Actions.",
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
            f'[{esc(ch["name"])}](https://t.me/{ch["username"]})'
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
                "| Channel | Username | Subscribers | Description |",
                "| :--- | :--- | ---: | :--- |",
            ]
        )
        for ch in items:
            tg_url = f'https://t.me/{ch["username"]}'
            lines.append(
                f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {fmt_subs_en(ch["subscribers"])} | {esc(ch["desc"])} |'
            )

    lines.extend(
        [
            "",
            "---",
            "",
            "Licensed under [CC BY-NC-SA 4.0](LICENSE). Suggestions and dead-link reports are welcome via [Issues](../../issues/new?template=submit-channel.md).",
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
