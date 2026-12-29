#!/usr/bin/env python3
"""
Refresh live subscriber counts and active status from channels.closetg.cc
for the curated whitelist in data/channels.json, then regenerate README.md,
README.zh-Hant.md, and README.en.md. Zero third-party dependencies (stdlib only).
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


_S2T_TABLE = str.maketrans(
    "与专世业东严个么义乐习书买了于云互产享仓价众优会体余储像关兴决况冷准几划则创制剧务动助区医华协单卖历参双发变叠台号听吴吸告呓响哲售商哑团固国图圈场址块城域报境声备夺夹奋妇媒学实宠审客室密导尝层屋展属岗峰嵌币带广库应店庙建开异张归当录态总息悦惠态战户扑打执扩扫扬扭抑扰抓投抗折护报担拉拍择挂指挖损捡换据捷授排掘探接控推描提插搜搬摄摊摘播撸攻数断无旧时明易星映暂术机杂权材条极构析果架查标栏核格框案桌档检栈榜槽欧欢毕汇汉江汪沙沟没沧沪河治沿浅法泛注洁洞活派流测济浏浪浮海消涨涵深清温港游湖湾源滚滩漂漏演漫潮灵点烤热焦爱爷牌独猫环现球瓦电画畅界留略盐监盒盖盘目直相看瞬知短码研硬碑确社票私积移稀程稿究立站竞笔简算管籍类粹精系素索累维网繁红约级纪纯纸线组细经绘络统续维综编缺置署罗美群老考者职联聘聚闻肃脑脚腾致节芯苹荐营蓝藏融补覆见观规视览觉解言警计订讨议讯记讲论设评识词译试诗话详语说读课调财货质费资赏赛赞趣跨践踪车转软轻载辑辨过运近进远迭迷追送适选通速逻逼道避配醒里鉴钟铅链长门闪问间闻阅队阶附际降限随隐集雕杂雾需震韩音页顶项顾预领频题颜额风飞食餐馆马验骚鱼鲜鲸",
    "與專世業東嚴個麼義樂習書買了於雲互產享倉價眾優會體餘儲像關興決況冷準幾劃則創製劇務動助區醫華協單賣歷參雙發變疊台號聽吳吸告囈響哲售商啞團固國圖圈場址塊城域報境聲備奪夾奮婦媒學實寵審客室密導嘗層屋展屬崗峰嵌幣帶廣庫應店廟建開異張歸當錄態總息悅惠態戰戶撲打執擴掃揚扭抑擾抓投抗折護報擔拉拍擇掛指挖損撿換據捷授排掘探接控推描提插搜搬攝攤摘播擼攻數斷無舊時明易星映暫術機雜權材條極構析果架查標欄核格框案桌檔檢棧榜槽歐歡畢匯漢江汪沙溝沒滄滬河治沿淺法泛注潔洞活派流測濟瀏浪浮海消漲涵深清溫港游湖灣源滾灘漂漏演漫潮靈點烤熱焦愛爺牌獨貓環現球瓦電畫暢界留略鹽監盒蓋盤目直相看瞬知短碼研硬碑確社票私積移稀程稿究立站競筆簡算管籍類粹精系素索累維網繁紅約級紀純紙線組細經繪絡統續維綜編缺置署羅美群老考者職聯聘聚聞肅腦腳騰致節芯蘋薦營藍藏融補覆見觀規視覽覺解言警計訂討議訊記講論設評識詞譯試詩話詳語說讀課調財貨質費資賞賽讚趣跨踐蹤車轉軟輕載輯辨過運近進遠迭迷追送適選通速邏逼道避配醒裡鑑鐘鉛鏈長門閃問間聞閱隊階附際降限隨隱集雕雜霧需震韓音頁頂項顧預領頻題顏額風飛食餐館馬驗騷魚鮮鯨",
)


def to_hant(text: str) -> str:
    return (
        text.replace("软件", "軟體")
        .replace("硬件", "硬體")
        .replace("网络", "網路")
        .replace("信息", "資訊")
        .replace("视频", "影片")
        .replace("博客", "部落格")
        .replace("社区", "社群")
        .replace("服务器", "伺服器")
        .replace("壁纸", "桌布")
        .replace("网盘", "雲端硬碟")
        .replace("智能体", "智慧體")
        .replace("质量", "品質")
        .replace("项目", "專案")
        .replace("内外", "內外")
        .replace("日志", "日誌")
        .translate(_S2T_TABLE)
    )


README_PER_CAT_LIMIT = 20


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

    top_all = sorted(channels, key=lambda x: -int(x.get("subscribers", 0)))[:20]
    active_count = sum(1 for c in channels if c.get("active", True))

    lines: list[str] = [
        '<div align="center">',
        "",
        "# 精选中文 Telegram 频道大全",
        "",
        "**简体中文** · [繁體中文](README.zh-Hant.md) · [English](README.en.md)",
        "",
        f"[![精选收录](https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E9%A2%91%E9%81%93-{len(channels)}%20%E4%B8%AA-16a34a?style=for-the-badge)](#主题目录)",
        f"[![主题分类](https://img.shields.io/badge/%E4%B8%BB%E9%A2%98%E5%88%86%E7%B1%BB-{len(categories)}%20%E5%A4%A7%E7%B1%BB-6366f1?style=for-the-badge)](#主题目录)",
        f"[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E4%BA%8E-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"Telegram 搜索 / 电报频道免登录网页检索：[{SITE_URL.removeprefix('https://')}]({SITE_URL}/)（覆盖 {total_indexed:,}+ 中文公开频道与近 7 天全文搜索）",
        "",
        "</div>",
        "",
        "> 收录人工核验、内容干净的中文 Telegram 公开频道，按 16 个主题整理，附每个频道 `@username` 直连。GitHub Actions 每日同步订阅数与活跃状态，失效或违规频道自动下架。",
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
            f'| [{cat["icon"]} {cat["name"]}](#cat-{cat["id"]}) | {cnt} | {esc(cat["summary"])} · [独立页](categories/{cat["id"]}.md) |'
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 🔥 热门精选 Top 20",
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
        shown = items[:README_PER_CAT_LIMIT]
        for ch in shown:
            tg_url = f'https://t.me/{ch["username"]}'
            badge = "🟢 活跃" if ch.get("active", True) else "⚪ 存档"
            lines.append(
                f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {fmt_subs(ch["subscribers"])} | {badge} | {esc(ch["desc"])} |'
            )
        if len(items) > README_PER_CAT_LIMIT:
            lines.append("")
            lines.append(
                f'👉 **[查看「{cat["name"]}」全部 {len(items)} 个频道 →](categories/{cat["id"]}.md)**'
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


def render_zh_hant(payload: dict[str, Any], today: str) -> str:
    categories = payload["categories"]
    channels = payload["channels"]
    total_indexed = payload.get("total_indexed", 98000)

    by_cat: dict[str, list[dict[str, Any]]] = {c["id"]: [] for c in categories}
    for ch in channels:
        if ch["category"] in by_cat:
            by_cat[ch["category"]].append(ch)
    for items in by_cat.values():
        items.sort(key=lambda x: (-int(x.get("subscribers", 0)), x["name"]))

    top_all = sorted(channels, key=lambda x: -int(x.get("subscribers", 0)))[:20]
    active_count = sum(1 for c in channels if c.get("active", True))

    lines: list[str] = [
        '<div align="center">',
        "",
        "# 精選中文 Telegram 頻道大全",
        "",
        "[简体中文](README.md) · **繁體中文** · [English](README.en.md)",
        "",
        f"[![精選收錄](https://img.shields.io/badge/%E7%B2%BE%E9%81%B8%E9%A0%BB%E9%81%93-{len(channels)}%20%E5%80%8B-16a34a?style=for-the-badge)](#主題目錄)",
        f"[![主題分類](https://img.shields.io/badge/%E4%B8%BB%E9%A1%8C%E5%88%86%E9%A1%9E-{len(categories)}%20%E5%A4%A7%E9%A1%9E-6366f1?style=for-the-badge)](#主題目錄)",
        f"[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E6%96%BC-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"Telegram 頻道搜尋 / 免登入網頁版檢索：[{SITE_URL.removeprefix('https://')}]({SITE_URL}/)（收錄 {total_indexed:,}+ 中文公開頻道與近 7 天全文搜尋）",
        "",
        "</div>",
        "",
        "> 收錄人工核驗、內容乾淨的中文 Telegram 公開頻道，按 16 個主題整理，每條直連 `@username`。GitHub Actions 每日同步訂閱數與活躍狀態，失效或違規頻道自動下架。",
        "",
        "---",
        "",
        '<a id="主題目錄"></a>',
        "## 🗂 主題目錄",
        "",
        f"共 **{len(categories)}** 個主題分類 · **{len(channels)}** 個精選頻道（近 7 天活躍 **{active_count}** 個）",
        "",
        "| 分類 | 數量 | 涵蓋方向 |",
        "| :--- | :---: | :--- |",
    ]

    for cat in categories:
        cnt = len(by_cat[cat["id"]])
        if cnt == 0:
            continue
        lines.append(
            f'| [{cat["icon"]} {to_hant(cat["name"])}](#cat-{cat["id"]}) | {cnt} | {esc(to_hant(cat["summary"]))} · [完整清單](categories/{cat["id"]}.md) |'
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 🔥 熱門精選 Top 20",
            "",
            "| 頻道 | Username | 分類 | 訂閱 | 簡介 |",
            "| :--- | :--- | :--- | ---: | :--- |",
        ]
    )

    cat_names = {c["id"]: f'{c["icon"]} {to_hant(c["name"])}' for c in categories}
    for ch in top_all:
        tg_url = f'https://t.me/{ch["username"]}'
        lines.append(
            f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {cat_names[ch["category"]]} | {fmt_subs(ch["subscribers"])} | {esc(to_hant(ch["desc"]))} |'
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
                f'## {cat["icon"]} {to_hant(cat["name"])}（{len(items)}）',
                "",
                f'> {to_hant(cat["summary"])}',
                "",
                "| 頻道 | Username | 訂閱 | 狀態 | 簡介 |",
                "| :--- | :--- | ---: | :---: | :--- |",
            ]
        )
        shown = items[:README_PER_CAT_LIMIT]
        for ch in shown:
            tg_url = f'https://t.me/{ch["username"]}'
            badge = "🟢 活躍" if ch.get("active", True) else "⚪ 存檔"
            lines.append(
                f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {fmt_subs(ch["subscribers"])} | {badge} | {esc(to_hant(ch["desc"]))} |'
            )
        if len(items) > README_PER_CAT_LIMIT:
            lines.append("")
            lines.append(
                f'👉 **[查看「{to_hant(cat["name"])}」全部 {len(items)} 個頻道 →](categories/{cat["id"]}.md)**'
            )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 📮 收錄標準與推薦",
            "",
            "- **收錄原則**：只收公開、內容乾淨、有持續資訊增量的中文頻道；拒絕色情、賭博、灰產、引流廣告與搬運垃圾號。",
            "- **推薦新頻道 / 回報失效**：歡迎 [提交 Issue](../../issues/new?template=submit-channel.md)，核驗通過後併入白名單。",
            "",
            "## 📄 License",
            "",
            "本倉庫文件與目錄清單採用 [CC BY-NC-SA 4.0](LICENSE) 授權發布。",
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
        "[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · **English**",
        "",
        f"[![Curated](https://img.shields.io/badge/Curated-{len(channels)}%20Channels-16a34a?style=for-the-badge)](#categories)",
        f"[![Categories](https://img.shields.io/badge/Categories-{len(categories)}-6366f1?style=for-the-badge)](#categories)",
        f"[![Updated](https://img.shields.io/badge/Updated-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "",
        f"Telegram channel search & no-login web directory: [{SITE_URL.removeprefix('https://')}]({SITE_URL}/) (browse & full-text search {total_indexed:,}+ public Chinese channels)",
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
            f'| [{cat["icon"]} {cat["name_en"]}](#cat-{cat["id"]}) | {cnt} | {top3} · [Full list](categories/{cat["id"]}.md) |'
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
        shown = items[:README_PER_CAT_LIMIT]
        for ch in shown:
            tg_url = f'https://t.me/{ch["username"]}'
            lines.append(
                f'| **{esc(ch["name"])}** | [@{ch["username"]}]({tg_url}) | {fmt_subs_en(ch["subscribers"])} | {esc(ch["desc"])} |'
            )
        if len(items) > README_PER_CAT_LIMIT:
            lines.append("")
            lines.append(
                f'👉 **[Browse all {len(items)} channels in {cat["name_en"]} →](categories/{cat["id"]}.md)**'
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


def render_category_page(
    cat: dict[str, Any], items: list[dict[str, Any]], total_indexed: int, today: str
) -> str:
    active_count = sum(1 for c in items if c.get("active", True))
    lines: list[str] = [
        f'# {cat["icon"]} {cat["name"]} — 精选中文 Telegram 频道（{len(items)}）',
        "",
        f'[← 返回总目录](../README.md) · [繁體中文总目录](../README.zh-Hant.md) · [English](../README.en.md)',
        "",
        f'> {cat["summary"]} · 共收录 **{len(items)}** 个干净频道（近 7 天活跃 **{active_count}** 个）· 更新于 `{today}`',
        "",
        f"免登录搜索全部 {total_indexed:,}+ 中文频道：[{SITE_URL.removeprefix('https://')}]({SITE_URL}/)",
        "",
        "| 频道 | Username | 订阅 | 状态 | 简介 |",
        "| :--- | :--- | ---: | :---: | :--- |",
    ]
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
            "[← 返回全部 16 个主题目录](../README.md) · [推荐新频道 / 反馈失效](../../../issues/new?template=submit-channel.md)",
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
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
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
    (ROOT / "README.zh-Hant.md").write_text(
        render_zh_hant(payload, today), encoding="utf-8"
    )
    (ROOT / "README.en.md").write_text(render_en(payload, today), encoding="utf-8")

    cat_dir = ROOT / "categories"
    cat_dir.mkdir(exist_ok=True)
    by_cat: dict[str, list[dict[str, Any]]] = {c["id"]: [] for c in payload["categories"]}
    for ch in payload["channels"]:
        if ch["category"] in by_cat:
            by_cat[ch["category"]].append(ch)
    for items in by_cat.values():
        items.sort(key=lambda x: (-int(x.get("subscribers", 0)), x["name"]))
    total_indexed = payload.get("total_indexed", 98000)
    for cat in payload["categories"]:
        items = by_cat[cat["id"]]
        if items:
            (cat_dir / f'{cat["id"]}.md').write_text(
                render_category_page(cat, items, total_indexed, today),
                encoding="utf-8",
            )

    print(
        f"Generated README.md, README.zh-Hant.md, README.en.md & {len(by_cat)} category pages ({len(payload['channels'])} channels)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
