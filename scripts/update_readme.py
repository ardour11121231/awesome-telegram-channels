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
from html import escape as html_esc
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "channels.json"
API_BASE = "https://channels.closetg.cc/api/channels"
SITE_URL = "https://channels.closetg.cc"
REPO_URL = "https://github.com/ardour11121231/awesome-telegram-channels"
PAGES_URL = "https://ardour11121231.github.io/awesome-telegram-channels"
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
        f"# 2026 Telegram 频道推荐大全（{len(channels):,} 个精选中文电报频道）",
        "",
        "**简体中文** · [繁體中文](README.zh-Hant.md) · [English](README.en.md)",
        "",
        f"[![精选收录](https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E9%A2%91%E9%81%93-{len(channels)}%20%E4%B8%AA-16a34a?style=for-the-badge)](#主题目录)",
        f"[![主题分类](https://img.shields.io/badge/%E4%B8%BB%E9%A2%98%E5%88%86%E7%B1%BB-{len(categories)}%20%E5%A4%A7%E7%B1%BB-6366f1?style=for-the-badge)](#主题目录)",
        f"[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E4%BA%8E-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "[![Remote MCP](https://img.shields.io/badge/MCP-Zero--Auth%20Remote-111827?style=for-the-badge)](#mcp-quickstart)",
        "[![Glama Score](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels/badges/score.svg)](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels)",
        "",
        f"免登录网页检索 98,000+ 中文 Telegram 频道与近 7 天全文：[{SITE_URL.removeprefix('https://')}]({SITE_URL}/) · [Agent Skill](skills/closetg-channels/SKILL.md) · [`/llms.txt`]({SITE_URL}/llms.txt)",
        "",
        "</div>",
        "",
        "> 兼具 **免鉴权 Telegram Remote MCP Server + Agent Skill** 与 **1,265 个精选干净中文频道日更目录**。无需 Telegram 账号或 API Key，可直接供 Claude / Cursor / AI Agent 检索 98,000+ 中文频道与近 7 天公开消息，也可直接点击下方频道名免登录网页直看。",
        "",
        '<a id="mcp-quickstart"></a>',
        "## ⚡ 10 秒接入 AI Agent（零鉴权 Remote MCP & Skill）",
        "",
        f"- **Remote MCP Endpoint（Streamable HTTP）**：`{SITE_URL}/mcp`（官方 MCP Registry：`io.github.ardour11121231/closetg-channels`，免费免 Key）",
        "- **Claude Code 一行接入**：`claude mcp add --transport http closetg-channels https://channels.closetg.cc/mcp`",
        "- **Agent Skill 直接安装**：见仓内 [`skills/closetg-channels/SKILL.md`](skills/closetg-channels/SKILL.md)（兼容 Claude Code / Cursor / Codex / Antigravity）",
        "",
        "```json",
        '{',
        '  "mcpServers": {',
        '    "closetg-channels": {',
        f'      "url": "{SITE_URL}/mcp"',
        '    }',
        '  }',
        '}',
        "```",
        "",
        "| MCP Tool | 说明 | 对应纯文本 / JSON 接口 |",
        "| :--- | :--- | :--- |",
        f"| `search_channels` | 全文检索 {total_indexed:,}+ 中文频道与近 7 天消息 | [`/?q=AI`]({SITE_URL}/?q=AI) |",
        f"| `get_channel` | 读取指定频道元数据与最新 30 条正文 | [`/c/{{username}}.md`]({SITE_URL}/c/appmew.md) · `.json` |",
        f"| `list_topic_channels` | 按 32 个主题浏览高活频道（不传参数列全部分类） | [`/topic/ai.md`]({SITE_URL}/topic/ai.md) · [`/top.md`]({SITE_URL}/top.md) |",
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
        web_url = f'{SITE_URL}/c/{ch["username"]}'
        lines.append(
            f'| [**{esc(ch["name"])}**]({web_url}) | [@{ch["username"]}]({tg_url}) | {cat_names[ch["category"]]} | {fmt_subs(ch["subscribers"])} | {esc(ch["desc"])} |'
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
            web_url = f'{SITE_URL}/c/{ch["username"]}'
            badge = "🟢 活跃" if ch.get("active", True) else "⚪ 存档"
            lines.append(
                f'| [**{esc(ch["name"])}**]({web_url}) | [@{ch["username"]}]({tg_url}) | {fmt_subs(ch["subscribers"])} | {badge} | {esc(ch["desc"])} |'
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
            f"- **网页版静态目录**：[{PAGES_URL.removeprefix('https://')}]({PAGES_URL}/)",
            "",
            "## 🏅 已收录频道徽章",
            "",
            "如果你的频道已被收录，欢迎在网站、博客或 GitHub README 中挂上徽章：",
            "",
            "```markdown",
            f"[![Featured in Awesome Telegram Channels](https://img.shields.io/badge/Featured_in-Awesome_Telegram_Channels-26A5E4?logo=telegram&logoColor=white)]({REPO_URL})",
            "```",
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
        f"# 2026 Telegram 頻道推薦大全（{len(channels):,} 個精選中文電報頻道）",
        "",
        "[简体中文](README.md) · **繁體中文** · [English](README.en.md)",
        "",
        f"[![精選收錄](https://img.shields.io/badge/%E7%B2%BE%E9%81%B8%E9%A0%BB%E9%81%93-{len(channels)}%20%E5%80%8B-16a34a?style=for-the-badge)](#主題目錄)",
        f"[![主題分類](https://img.shields.io/badge/%E4%B8%BB%E9%A1%8C%E5%88%86%E9%A1%9E-{len(categories)}%20%E5%A4%A7%E9%A1%9E-6366f1?style=for-the-badge)](#主題目錄)",
        f"[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E6%96%BC-{today.replace('-', '--')}-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)",
        "[![Remote MCP](https://img.shields.io/badge/MCP-Zero--Auth%20Remote-111827?style=for-the-badge)](#mcp-quickstart)",
        "[![Glama Score](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels/badges/score.svg)](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels)",
        "",
        f"免登入網頁檢索 {total_indexed:,}+ 中文 Telegram 頻道與近 7 天全文：[{SITE_URL.removeprefix('https://')}]({SITE_URL}/) · [Agent Skill](skills/closetg-channels/SKILL.md) · [`/llms.txt`]({SITE_URL}/llms.txt)",
        "",
        "</div>",
        "",
        "> 兼具 **免鑑權 Telegram Remote MCP Server + Agent Skill** 與 **1,265 個精選乾淨中文頻道日更目錄**。無需 Telegram 帳號或 API Key，可直接給 Claude / Cursor / AI Agent 檢索 98,000+ 中文頻道與近 7 天公開訊息；點擊頻道名即可免登入網頁直看。",
        "",
        '<a id="mcp-quickstart"></a>',
        "## ⚡ 10 秒接入 AI Agent（零鑑權 Remote MCP & Skill）",
        "",
        f"- **Remote MCP Endpoint**：`{SITE_URL}/mcp`（Claude Code：`claude mcp add --transport http closetg-channels {SITE_URL}/mcp`）",
        "- **Agent Skill**：[`skills/closetg-channels/SKILL.md`](skills/closetg-channels/SKILL.md)",
        "",
        "```json",
        '{',
        '  "mcpServers": {',
        '    "closetg-channels": {',
        f'      "url": "{SITE_URL}/mcp"',
        '    }',
        '  }',
        '}',
        "```",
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
        web_url = f'{SITE_URL}/c/{ch["username"]}'
        lines.append(
            f'| [**{esc(ch["name"])}**]({web_url}) | [@{ch["username"]}]({tg_url}) | {cat_names[ch["category"]]} | {fmt_subs(ch["subscribers"])} | {esc(to_hant(ch["desc"]))} |'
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
            web_url = f'{SITE_URL}/c/{ch["username"]}'
            badge = "🟢 活躍" if ch.get("active", True) else "⚪ 存檔"
            lines.append(
                f'| [**{esc(ch["name"])}**]({web_url}) | [@{ch["username"]}]({tg_url}) | {fmt_subs(ch["subscribers"])} | {badge} | {esc(to_hant(ch["desc"]))} |'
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
            f"- **網頁版靜態目錄**：[{PAGES_URL.removeprefix('https://')}]({PAGES_URL}/)",
            "",
            "## 🏅 已收錄頻道徽章",
            "",
            "```markdown",
            f"[![Featured in Awesome Telegram Channels](https://img.shields.io/badge/Featured_in-Awesome_Telegram_Channels-26A5E4?logo=telegram&logoColor=white)]({REPO_URL})",
            "```",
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
        "[![Remote MCP](https://img.shields.io/badge/MCP-Zero--Auth%20Remote-111827?style=for-the-badge)](#mcp-quickstart)",
        "[![Glama Score](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels/badges/score.svg)](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels)",
        "",
        f"Zero-auth Remote MCP Server & no-login web search for {total_indexed:,}+ public Chinese Telegram channels: [{SITE_URL.removeprefix('https://')}]({SITE_URL}/) · [Agent Skill](skills/closetg-channels/SKILL.md) · [`/llms.txt`]({SITE_URL}/llms.txt)",
        "",
        "</div>",
        "",
        f"Combines a **zero-auth Streamable HTTP MCP Server + installable Agent Skill** (`{total_indexed:,}+` indexed channels & 7-day full-text search, no Telegram account or API key needed) with a daily-verified directory of **{len(channels)}** clean Chinese Telegram channels across **{len(categories)}** categories.",
        "",
        '<a id="mcp-quickstart"></a>',
        "## ⚡ 10-Second MCP & Agent Skill Setup",
        "",
        f"- **Remote MCP Endpoint**: `{SITE_URL}/mcp` (Official MCP Registry: `io.github.ardour11121231/closetg-channels`)",
        f"- **Claude Code**: `claude mcp add --transport http closetg-channels {SITE_URL}/mcp`",
        "- **Agent Skill**: [`skills/closetg-channels/SKILL.md`](skills/closetg-channels/SKILL.md) (works with Claude Code, Cursor, Codex, Antigravity)",
        "",
        "```json",
        '{',
        '  "mcpServers": {',
        '    "closetg-channels": {',
        f'      "url": "{SITE_URL}/mcp"',
        '    }',
        '  }',
        '}',
        "```",
        "",
        "| MCP Tool | Description | Plain HTTP / Markdown View |",
        "| :--- | :--- | :--- |",
        f"| `search_channels` | Search {total_indexed:,}+ channels and 7-day full-text posts | [`/?q=AI`]({SITE_URL}/?q=AI) |",
        f"| `get_channel` | Fetch channel metadata, 30 recent posts & related channels | [`/c/{{username}}.md`]({SITE_URL}/c/appmew.md) · `.json` |",
        f"| `list_topic_channels` | Browse curated channels across 32 topics | [`/topic/ai.md`]({SITE_URL}/topic/ai.md) · [`/top.md`]({SITE_URL}/top.md) |",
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
            web_url = f'{SITE_URL}/c/{ch["username"]}'
            lines.append(
                f'| [**{esc(ch["name"])}**]({web_url}) | [@{ch["username"]}]({tg_url}) | {fmt_subs_en(ch["subscribers"])} | {esc(ch["desc"])} |'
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
            "## Featured Badge",
            "",
            "```markdown",
            f"[![Featured in Awesome Telegram Channels](https://img.shields.io/badge/Featured_in-Awesome_Telegram_Channels-26A5E4?logo=telegram&logoColor=white)]({REPO_URL})",
            "```",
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
        web_url = f'{SITE_URL}/c/{ch["username"]}'
        badge = "🟢 活跃" if ch.get("active", True) else "⚪ 存档"
        lines.append(
            f'| [**{esc(ch["name"])}**]({web_url}) | [@{ch["username"]}]({tg_url}) | {fmt_subs(ch["subscribers"])} | {badge} | {esc(ch["desc"])} |'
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


_PAGES_CSS = """
:root{--bg:#f8fafc;--card:#fff;--text:#0f172a;--muted:#475569;--line:#e2e8f0;--accent:#0284c7;--pill:#e0f2fe}
*{box-sizing:border-box}body{margin:0;font:15px/1.6 -apple-system,BlinkMacSystemFont,"SF Pro Text","PingFang SC","Microsoft YaHei",sans-serif;background:var(--bg);color:var(--text)}
.wrap{max-width:1040px;margin:0 auto;padding:28px 20px 64px}
header{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:28px;margin-bottom:24px}
h1{margin:0 0 8px;font-size:28px;line-height:1.25}
.sub{color:var(--muted);margin:0 0 16px}
.nav{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.btn{display:inline-block;padding:8px 14px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--text);text-decoration:none;font-size:14px;font-weight:500}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin:16px 0 28px}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:inherit}
.card:hover{border-color:var(--accent)}
.card h3{margin:0 0 4px;font-size:16px}.card p{margin:0;color:var(--muted);font-size:13px}
.badge{display:inline-block;background:var(--pill);color:var(--accent);font-size:12px;font-weight:600;padding:2px 8px;border-radius:999px;margin-left:6px}
.search{width:100%;padding:12px 14px;border:1px solid var(--line);border-radius:12px;font-size:15px;margin-bottom:16px;background:var(--card)}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;font-size:14px}
th{background:#f1f5f9;font-weight:600}.num{text-align:right;white-space:nowrap}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
footer{margin-top:32px;color:var(--muted);font-size:13px;text-align:center}
@media(max-width:720px){th:nth-child(4),td:nth-child(4){display:none}}
""".strip()


def render_pages_site(
    payload: dict[str, Any],
    by_cat: dict[str, list[dict[str, Any]]],
    today: str,
) -> None:
    docs_dir = ROOT / "docs"
    cats_dir = docs_dir / "categories"
    cats_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / ".nojekyll").write_text("", encoding="utf-8")

    categories = payload["categories"]
    channels = payload["channels"]
    total_indexed = payload.get("total_indexed", 98000)
    active_count = sum(1 for c in channels if c.get("active", True))

    cards_html = "\n".join(
        f'<a class="card" href="categories/{cat["id"]}.html">'
        f'<h3>{html_esc(cat["icon"])} {html_esc(cat["name"])}'
        f'<span class="badge">{len(by_cat[cat["id"]])}</span></h3>'
        f'<p>{html_esc(cat["summary"])}</p></a>'
        for cat in categories
        if by_cat[cat["id"]]
    )

    top_all = sorted(channels, key=lambda x: -int(x.get("subscribers", 0)))[:30]
    cat_map = {c["id"]: f'{c["icon"]} {c["name"]}' for c in categories}
    rows_html = "\n".join(
        f'<tr><td><a href="{SITE_URL}/c/{html_esc(ch["username"])}" rel="noopener"><strong>{html_esc(ch["name"])}</strong></a></td>'
        f'<td><a href="https://t.me/{html_esc(ch["username"])}" rel="noopener">@{html_esc(ch["username"])}</a></td>'
        f'<td><a href="categories/{ch["category"]}.html">{html_esc(cat_map[ch["category"]])}</a></td>'
        f'<td class="num">{fmt_subs(ch["subscribers"])}</td>'
        f'<td>{html_esc(ch["desc"])}</td></tr>'
        for ch in top_all
    )

    index_html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>2026 Telegram 频道推荐大全（{len(channels)} 个干净中文电报频道 · 16 主题日更）| Awesome Telegram Channels</title>
<meta name="description" content="2026 最新 Telegram 频道推荐与中文电报导航：人工与语义核验的 {len(channels)} 个干净公开频道，覆盖 AI、开发开源、科技、Apple、软件、VPS、安全、财经、电子书、影视、网盘、游戏、动漫等 16 个主题，支持免登录网页预览与每日自动保活。">
<link rel="canonical" href="{PAGES_URL}/">
<meta property="og:title" content="2026 Telegram 频道推荐大全（{len(channels)} 个干净中文电报频道）">
<meta property="og:description" content="2026 最新 16 大主题 {len(channels)} 个干净中文 Telegram 频道推荐清单，支持免登录网页直看与每日自动保活。">
<meta property="og:type" content="website">
<meta property="og:url" content="{PAGES_URL}/">
<style>{_PAGES_CSS}</style>
</head>
<body>
<div class="wrap">
<header>
<h1>2026 Telegram 频道推荐大全（中文电报精选）</h1>
<p class="sub">共 <strong>{len(categories)}</strong> 个主题分类 · <strong>{len(channels)}</strong> 个干净公开频道（近 7 天活跃 {active_count} 个）· 更新于 {today} · 零成人/零灰产/零广告位</p>
<div class="nav">
<a class="btn primary" href="{SITE_URL}/" rel="noopener">免登录搜 {total_indexed:,}+ 中文频道（CloseTG）</a>
<a class="btn" href="{REPO_URL}" rel="noopener">GitHub 开源仓库</a>
<a class="btn" href="{REPO_URL}/blob/main/README.zh-Hant.md" rel="noopener">繁體中文</a>
<a class="btn" href="{REPO_URL}/blob/main/README.en.md" rel="noopener">English</a>
</div>
</header>

<h2>🗂 16 个主题分类（点击查看该分类全部频道）</h2>
<div class="grid">
{cards_html}
</div>

<h2>🔥 热门精选 Top 30</h2>
<table>
<thead><tr><th>频道</th><th>Username</th><th>分类</th><th class="num">订阅</th><th>简介</th></tr></thead>
<tbody>
{rows_html}
</tbody>
</table>

<footer>
<p>数据源自 <a href="{REPO_URL}" rel="noopener">ardour11121231/awesome-telegram-channels</a> · CC BY-NC-SA 4.0 · GitHub Actions 每日自动同步保活</p>
</footer>
</div>
</body>
</html>
"""
    (docs_dir / "index.html").write_text(index_html, encoding="utf-8")

    sitemap_urls = [
        f"  <url><loc>{PAGES_URL}/</loc><lastmod>{today}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>"
    ]

    for cat in categories:
        items = by_cat[cat["id"]]
        if not items:
            continue
        c_active = sum(1 for c in items if c.get("active", True))
        c_rows = "\n".join(
            f'<tr><td><a href="{SITE_URL}/c/{html_esc(ch["username"])}" rel="noopener"><strong>{html_esc(ch["name"])}</strong></a></td>'
            f'<td><a href="https://t.me/{html_esc(ch["username"])}" rel="noopener">@{html_esc(ch["username"])}</a></td>'
            f'<td class="num">{fmt_subs(ch["subscribers"])}</td>'
            f'<td>{"🟢 活跃" if ch.get("active", True) else "⚪ 存档"}</td>'
            f'<td>{html_esc(ch["desc"])}</td></tr>'
            for ch in items
        )
        cat_html = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html_esc(cat["name"])} — 精选中文 Telegram 频道（{len(items)} 个）| Awesome Telegram Channels</title>
<meta name="description" content="{html_esc(cat["summary"])}。收录 {len(items)} 个干净公开中文 Telegram 频道，附 @username 直连与每日自动保活。">
<link rel="canonical" href="{PAGES_URL}/categories/{cat["id"]}.html">
<style>{_PAGES_CSS}</style>
</head>
<body>
<div class="wrap">
<header>
<h1>{html_esc(cat["icon"])} {html_esc(cat["name"])}（{len(items)} 个精选频道）</h1>
<p class="sub">{html_esc(cat["summary"])} · 近 7 天活跃 {c_active} 个 · 更新于 {today}</p>
<div class="nav">
<a class="btn" href="../index.html">← 返回全部 16 个主题</a>
<a class="btn primary" href="{SITE_URL}/" rel="noopener">免登录搜 {total_indexed:,}+ 频道</a>
<a class="btn" href="{REPO_URL}/blob/main/categories/{cat["id"]}.md" rel="noopener">在 GitHub 查看 Markdown</a>
</div>
</header>
<input class="search" id="q" type="search" placeholder="在当前分类 {len(items)} 个频道中筛选名称、@username 或简介..." oninput="const v=this.value.toLowerCase();document.querySelectorAll('tbody tr').forEach(r=>r.style.display=r.textContent.toLowerCase().includes(v)?'':'none')">
<table>
<thead><tr><th>频道</th><th>Username</th><th class="num">订阅</th><th>状态</th><th>简介</th></tr></thead>
<tbody>
{c_rows}
</tbody>
</table>
<footer>
<p><a href="../index.html">返回首页</a> · <a href="{REPO_URL}" rel="noopener">GitHub 仓库</a> · <a href="{REPO_URL}/issues/new?template=submit-channel.md" rel="noopener">推荐新频道 / 反馈失效</a></p>
</footer>
</div>
</body>
</html>
"""
        (cats_dir / f'{cat["id"]}.html').write_text(cat_html, encoding="utf-8")
        sitemap_urls.append(
            f'  <url><loc>{PAGES_URL}/categories/{cat["id"]}.html</loc><lastmod>{today}</lastmod><changefreq>daily</changefreq><priority>0.8</priority></url>'
        )

    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(sitemap_urls)
        + "\n</urlset>\n"
    )
    (docs_dir / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")
    (docs_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {PAGES_URL}/sitemap.xml\n",
        encoding="utf-8",
    )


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

    render_pages_site(payload, by_cat, today)

    print(
        f"Generated README.md, README.zh-Hant.md, README.en.md, {len(by_cat)} category pages & docs/ GitHub Pages ({len(payload['channels'])} channels)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
