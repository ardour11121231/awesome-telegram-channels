<div align="center">

# 2026 Telegram 频道推荐大全（1,265 个精选中文电报频道）

**简体中文** · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

[![精选收录](https://img.shields.io/badge/%E7%B2%BE%E9%80%89%E9%A2%91%E9%81%93-1265%20%E4%B8%AA-16a34a?style=for-the-badge)](#主题目录)
[![主题分类](https://img.shields.io/badge/%E4%B8%BB%E9%A2%98%E5%88%86%E7%B1%BB-16%20%E5%A4%A7%E7%B1%BB-6366f1?style=for-the-badge)](#主题目录)
[![每日更新](https://img.shields.io/badge/%E6%9B%B4%E6%96%B0%E4%BA%8E-2027--01--02-0ea5e9?style=for-the-badge)](.github/workflows/update.yml)
[![Remote MCP](https://img.shields.io/badge/MCP-Zero--Auth%20Remote-111827?style=for-the-badge)](#mcp-quickstart)
[![Glama Score](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels/badges/score.svg)](https://glama.ai/mcp/connectors/cc.closetg.channels/close-tg-channels)

免登录网页检索 98,000+ 中文 Telegram 频道与近 7 天全文：[channels.closetg.cc](https://channels.closetg.cc/) · [Agent Skill](skills/closetg-channels/SKILL.md) · [`/llms.txt`](https://channels.closetg.cc/llms.txt)

</div>

> 兼具 **免鉴权 Telegram Remote MCP Server + Agent Skill** 与 **1,265 个精选干净中文频道日更目录**。无需 Telegram 账号或 API Key，可直接供 Claude / Cursor / AI Agent 检索 98,000+ 中文频道与近 7 天公开消息，也可直接点击下方频道名免登录网页直看。

<a id="mcp-quickstart"></a>
## ⚡ 10 秒接入 AI Agent（零鉴权 Remote MCP & Skill）

- **Remote MCP Endpoint（Streamable HTTP）**：`https://channels.closetg.cc/mcp`（官方 MCP Registry：`io.github.ardour11121231/closetg-channels`，免费免 Key）
- **Claude Code 一行接入**：`claude mcp add --transport http closetg-channels https://channels.closetg.cc/mcp`
- **Agent Skill 直接安装**：见仓内 [`skills/closetg-channels/SKILL.md`](skills/closetg-channels/SKILL.md)（兼容 Claude Code / Cursor / Codex / Antigravity）

```json
{
  "mcpServers": {
    "closetg-channels": {
      "url": "https://channels.closetg.cc/mcp"
    }
  }
}
```

| MCP Tool | 说明 | 对应纯文本 / JSON 接口 |
| :--- | :--- | :--- |
| `search_channels` | 全文检索 101,228+ 中文频道与近 7 天消息 | [`/?q=AI`](https://channels.closetg.cc/?q=AI) |
| `get_channel` | 读取指定频道元数据与最新 30 条正文 | [`/c/{username}.md`](https://channels.closetg.cc/c/appmew.md) · `.json` |
| `list_topic_channels` | 按 32 个主题浏览高活频道（不传参数列全部分类） | [`/topic/ai.md`](https://channels.closetg.cc/topic/ai.md) · [`/top.md`](https://channels.closetg.cc/top.md) |

---

<a id="主题目录"></a>
## 🗂 主题目录

共 **16** 个主题分类 · **1265** 个精选频道（近 7 天活跃 **384** 个）

| 分类 | 数量 | 涵盖方向 |
| :--- | :---: | :--- |
| [🤖 AI 与大模型](#cat-ai) | 24 | AI 前沿动态、Agent 智能体、大模型工具、论文与实战分享 · [独立页](categories/ai.md) |
| [💻 开发编程与开源](#cat-dev) | 62 | GitHub 开源项目精选、Linux 社区、编程语言与开发者日报 · [独立页](categories/dev.md) |
| [📰 科技资讯与极客观察](#cat-tech) | 99 | 科技媒体、消费电子观察、互联网周刊与高质量独立博客 · [独立页](categories/tech.md) |
| [🌍 国内外新闻与深度阅读](#cat-news) | 140 | 即时新闻编译、公共广播媒体、热点追踪与维基百科动态 · [独立页](categories/news.md) |
| [🍎 Apple 与移动数码](#cat-apple) | 48 | iOS / macOS 精品应用、TestFlight 测试、限免情报与移动生态 · [独立页](categories/apple.md) |
| [🛠 效率工具与软件推荐](#cat-software) | 123 | 跨平台实用软件、小众效率工具、自动化脚本与更新日志 · [独立页](categories/software.md) |
| [☁️ 云服务、VPS 与网络硬件](#cat-cloud) | 83 | VPS 测评与补货监控、开源路由固件、NAS 与网络测速 · [独立页](categories/cloud.md) |
| [🔐 信息安全与技术研究](#cat-security) | 14 | 网络安全笔记、GitHub 安全开源项目与隐私通信工具 · [独立页](categories/security.md) |
| [📈 财经投资与商业分析](#cat-finance) | 74 | 7×24 财经快讯、美股/港股/A股、宏观经济与商业媒体 · [独立页](categories/finance.md) |
| [⛓ Web3 与区块链资讯](#cat-web3) | 55 | 区块链一线媒体、链上数据分析、交易所官方公告与行业招聘 · [独立页](categories/web3.md) |
| [📚 电子书、期刊与知识学习](#cat-reading) | 188 | 电子书与外刊杂志、中文播客、学术科普、书单与语言学习 · [独立页](categories/reading.md) |
| [🎨 设计、摄影与高清壁纸](#cat-design) | 35 | 高清壁纸与插画美学、摄影观察、创意灵感与 Telegram 主题 · [独立页](categories/design.md) |
| [🎬 影视、纪录片与网盘精选](#cat-media) | 102 | 4K 蓝光影视、高清纪录片、字幕库与主流网盘资源分享 · [独立页](categories/media.md) |
| [🎮 游戏资讯与主机限免](#cat-gaming) | 49 | Steam / Epic 喜加一折扣、Switch / PlayStation 主机动态 · [独立页](categories/gaming.md) |
| [✨ 动漫、二次元与无损音乐](#cat-acg) | 52 | 高画质动画、轻小说与插画、无损音乐与古典乐鉴赏 · [独立页](categories/acg.md) |
| [🧭 远程工作、生活与实用](#cat-lifestyle) | 117 | 远程工作岗位、RSS 聚合生态、旅行科普、治愈萌宠与群管工具 · [独立页](categories/lifestyle.md) |

---

## 🔥 热门精选 Top 20

| 频道 | Username | 分类 | 订阅 | 简介 |
| :--- | :--- | :--- | ---: | :--- |
| [**阿里/夸克/百度网盘 4K 影视**](https://channels.closetg.cc/c/Aliyun_4K_Movies) | [@Aliyun_4K_Movies](https://t.me/Aliyun_4K_Movies) | 🎬 影视、纪录片与网盘精选 | 22.2w | 专注 4K 画质电影、剧集、纪录片与动画网盘资源 |
| [**阿里云盘发布频道**](https://channels.closetg.cc/c/shareAliyun) | [@shareAliyun](https://t.me/shareAliyun) | 🎬 影视、纪录片与网盘精选 | 20.5w | 大型中文阿里云盘精选影视与学习资源分享频道 |
| [**Toncoin 中文频道**](https://channels.closetg.cc/c/toncoin_cn) | [@toncoin_cn](https://t.me/toncoin_cn) | ⛓ Web3 与区块链资讯 | 18.8w | TON区块链官方中文频道，发布生态动态与项目公告。 |
| [**NEP.Anime / 动画仓库**](https://channels.closetg.cc/c/AnimeNep) | [@AnimeNep](https://t.me/AnimeNep) | ✨ 动漫、二次元与无损音乐 | 17.0w | 自动抓取并发布简繁日新番原档，支持电报内直接播放。 |
| [**APP喵 - 软件资源共享**](https://channels.closetg.cc/c/appmew) | [@appmew](https://t.me/appmew) | 🛠 效率工具与软件推荐 | 16.5w | 发现并分享实用 APP、网站工具、限免与效率教程 |
| [**竹新社**](https://channels.closetg.cc/c/tnews365) | [@tnews365](https://t.me/tnews365) | 🌍 国内外新闻与深度阅读 | 15.4w | 7×24 编译国内外主流媒体即时新闻快讯 |
| [**风向旗参考快讯**](https://channels.closetg.cc/c/xhqcankao) | [@xhqcankao](https://t.me/xhqcankao) | 📰 科技资讯与极客观察 | 14.4w | 互联网科技新闻快讯，涵盖云服务、网盘等业界动态 |
| [**电子书/听书/期刊/课程资源**](https://channels.closetg.cc/c/sharebooks4you) | [@sharebooks4you](https://t.me/sharebooks4you) | 📚 电子书、期刊与知识学习 | 12.6w | 涵盖电子书、有声书、期刊与学习课程的综合阅读频道 |
| [**Telo News 简体中文**](https://channels.closetg.cc/c/telonews_cn) | [@telonews_cn](https://t.me/telonews_cn) | ⛓ Web3 与区块链资讯 | 12.0w | 覆盖加密货币、DeFi 与 Web3 行业新闻与数据分析 |
| [**合租通知｜流媒体合租**](https://channels.closetg.cc/c/hezu2) | [@hezu2](https://t.me/hezu2) | 🧭 远程工作、生活与实用 | 10.5w | Netflix / YouTube / Spotify 等正版流媒体合租信息 |
| [**夸克云盘影视资源**](https://channels.closetg.cc/c/Quark_Movies) | [@Quark_Movies](https://t.me/Quark_Movies) | 🎬 影视、纪录片与网盘精选 | 10.5w | 每日整理高分电影、剧集与纪录片夸克网盘链接 |
| [**Widget 软件工具资源分享**](https://channels.closetg.cc/c/WidgetChannel) | [@WidgetChannel](https://t.me/WidgetChannel) | 🛠 效率工具与软件推荐 | 10.0w | 每日推送实用软件、在线工具、效率网站与科技资讯 |
| [**Legado 开源阅读频道**](https://channels.closetg.cc/c/Legado_Channels) | [@Legado_Channels](https://t.me/Legado_Channels) | 📚 电子书、期刊与知识学习 | 9.3w | 开源阅读软件 Legado 版本更新、书源与排版主题分享 |
| [**Github_2dust**](https://channels.closetg.cc/c/github_2dust) | [@github_2dust](https://t.me/github_2dust) | 💻 开发编程与开源 | 9.0w | 开源跨平台客户端项目更新与发布通知 |
| [**4K 影视屋｜蓝光无损电影**](https://channels.closetg.cc/c/dianying4K) | [@dianying4K](https://t.me/dianying4K) | 🎬 影视、纪录片与网盘精选 | 8.9w | 分享高码率 4K 蓝光原盘与无损电影资源 |
| [**资源分享｜软件/网站/工具**](https://channels.closetg.cc/c/LCGFX) | [@LCGFX](https://t.me/LCGFX) | 🛠 效率工具与软件推荐 | 8.1w | 分享免费实用软件、开源工具与在线效率网站 |
| [**Telegram 中文**](https://channels.closetg.cc/c/Tele_zh_TW) | [@Tele_zh_TW](https://t.me/Tele_zh_TW) | 🛠 效率工具与软件推荐 | 7.8w | 提供 Telegram 繁体中文化语言包与使用入口指南 |
| [**每日消费电子观察**](https://channels.closetg.cc/c/CE_Observe) | [@CE_Observe](https://t.me/CE_Observe) | 📰 科技资讯与极客观察 | 7.5w | 聚焦手机、PC、芯片与消费电子硬件行业观察 |
| [**方程式新闻 EquationNews**](https://channels.closetg.cc/c/EquationNews) | [@EquationNews](https://t.me/EquationNews) | ⛓ Web3 与区块链资讯 | 7.4w | 实时华语加密市场快讯媒体，面向交易者提供高速资讯。 |
| [**LoopDNS 资讯播报**](https://channels.closetg.cc/c/DNSPODT) | [@DNSPODT](https://t.me/DNSPODT) | 📰 科技资讯与极客观察 | 6.9w | 简洁及时的科技与互联网综合资讯快报 |

---

<a id="cat-ai"></a>
## 🤖 AI 与大模型（24）

> AI 前沿动态、Agent 智能体、大模型工具、论文与实战分享

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**数字牧民 LC**](https://channels.closetg.cc/c/digitalnomadlc) | [@digitalnomadlc](https://t.me/digitalnomadlc) | 5.5w | 🟢 活跃 | AI 工具评测、数字游民与自动化效率内容同步 |
| [**AI 中文社区**](https://channels.closetg.cc/c/LptTech) | [@LptTech](https://t.me/LptTech) | 4.1w | ⚪ 存档 | 追踪 AI 领域前沿产品、模型发布与社区讨论 |
| [**AI绘画｜AI视频 / AI音乐**](https://channels.closetg.cc/c/AI_Pintura) | [@AI_Pintura](https://t.me/AI_Pintura) | 3.5w | 🟢 活跃 | 分享AI绘画、视频、音乐创作及图像视频处理实用技巧。 |
| [**AI 探索指南**](https://channels.closetg.cc/c/aigc1024) | [@aigc1024](https://t.me/aigc1024) | 3.5w | 🟢 活跃 | 分享 AIGC 最新工具、开源项目与行业大事件 |
| [**ChatGPT 精选**](https://channels.closetg.cc/c/AwesomeChatGPT) | [@AwesomeChatGPT](https://t.me/AwesomeChatGPT) | 1.3w | ⚪ 存档 | 精选 ChatGPT 及大模型实用工具与提示词资源 |
| [**ChatGPT / AI 新闻聚合**](https://channels.closetg.cc/c/AI_News_CN) | [@AI_News_CN](https://t.me/AI_News_CN) | 1.3w | 🟢 活跃 | 汇集全网 AI 与主流大模型动态及服务状态通知 |
| [**AI Copilot**](https://channels.closetg.cc/c/AI_Copilot_Channel) | [@AI_Copilot_Channel](https://t.me/AI_Copilot_Channel) | 1.1w | 🟢 活跃 | 非营利中文 AI 资讯与开源模型动态频道 |
| [**Roller / Agent Swarms 中文社区**](https://channels.closetg.cc/c/rollerrolling) | [@rollerrolling](https://t.me/rollerrolling) | 8,511 | ⚪ 存档 | 聚焦大模型、AI智能体与前沿科技产品的中文日记 |
| [**AI News**](https://channels.closetg.cc/c/aigcnote) | [@aigcnote](https://t.me/aigcnote) | 7,665 | ⚪ 存档 | 精选人工智能行业重磅新闻与前沿创新产品动态频道 |
| [**Personal Agent & Harness**](https://channels.closetg.cc/c/openclaw1024) | [@openclaw1024](https://t.me/openclaw1024) | 6,697 | 🟢 活跃 | 分享自主智能体 Agent 框架玩法、工作流与实践经验 |
| [**Immersive Translate**](https://channels.closetg.cc/c/immersivetranslate) | [@immersivetranslate](https://t.me/immersivetranslate) | 5,645 | ⚪ 存档 | AI 双语网页与文档翻译工具沉浸式翻译官方动态频道 |
| [**大家用 AI 画什么？ - AI ART**](https://channels.closetg.cc/c/aigc_art) | [@aigc_art](https://t.me/aigc_art) | 5,524 | ⚪ 存档 | 分享人工智能作画作品、AIGC工具与AI绘画创作灵感 |
| [**Python + AI 潮流周刊**](https://channels.closetg.cc/c/pythontrendingweekly) | [@pythontrendingweekly](https://t.me/pythontrendingweekly) | 4,800 | 🟢 活跃 | 精选 Python 与 AI 生态热门开源项目、文章与教程 |
| [**AI作画相关用法记录频道**](https://channels.closetg.cc/c/StableDiffusion_CN_WIKI) | [@StableDiffusion_CN_WIKI](https://t.me/StableDiffusion_CN_WIKI) | 3,636 | ⚪ 存档 | 分享SD等AI作画工具安装配置与实用技巧记录 |
| [**TeslaShare｜特斯拉 FSD 与 AI**](https://channels.closetg.cc/c/Tesla_share) | [@Tesla_share](https://t.me/Tesla_share) | 3,477 | 🟢 活跃 | 追踪特斯拉 FSD、Robotaxi、Optimus 与 xAI 动态 |
| [**Data Science Archive**](https://channels.closetg.cc/c/DataScienceArchive) | [@DataScienceArchive](https://t.me/DataScienceArchive) | 1,827 | ⚪ 存档 | 机器学习、自然语言处理与推荐算法论文及工程笔记 |
| [**动察Beating AI News**](https://channels.closetg.cc/c/OneMillion_AI) | [@OneMillion_AI](https://t.me/OneMillion_AI) | 1,485 | 🟢 活跃 | 聚合人工智能新闻信息流，追踪行业动态与前沿进展。 |
| [**开源模型**](https://channels.closetg.cc/c/xsont) | [@xsont](https://t.me/xsont) | 1,258 | 🟢 活跃 | 关注开源大语言模型发布与本地部署动态 |
| [**Vintage NLP for Work**](https://channels.closetg.cc/c/nlpfw) | [@nlpfw](https://t.me/nlpfw) | 1,193 | ⚪ 存档 | 自然语言处理技术、论文动态与实践资讯分享频道 |
| [**硬核开源智库**](https://channels.closetg.cc/c/HardcoreOpenAI) | [@HardcoreOpenAI](https://t.me/HardcoreOpenAI) | 1,001 | 🟢 活跃 | 聚焦开源 AI 模型、论文与工程实践 |

👉 **[查看「AI 与大模型」全部 24 个频道 →](categories/ai.md)**

---

<a id="cat-dev"></a>
## 💻 开发编程与开源（62）

> GitHub 开源项目精选、Linux 社区、编程语言与开发者日报

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**Github_2dust**](https://channels.closetg.cc/c/github_2dust) | [@github_2dust](https://t.me/github_2dust) | 9.0w | ⚪ 存档 | 开源跨平台客户端项目更新与发布通知 |
| [**Matsuridayo GitHub**](https://channels.closetg.cc/c/MatsuriDayo) | [@MatsuriDayo](https://t.me/MatsuriDayo) | 4.2w | ⚪ 存档 | 开源项目构建与版本发布动态频道 |
| [**折腾啥**](https://channels.closetg.cc/c/zhetengsha) | [@zhetengsha](https://t.me/zhetengsha) | 3.7w | ⚪ 存档 | Power Users 与开发者分享开源工具、脚本与自动化工作流 |
| [**LINUX DO Channel**](https://channels.closetg.cc/c/linux_do_channel) | [@linux_do_channel](https://t.me/linux_do_channel) | 3.1w | ⚪ 存档 | LINUX DO 技术社区精选话题更新通知频道 |
| [**计算机类书籍**](https://channels.closetg.cc/c/bookusefor3) | [@bookusefor3](https://t.me/bookusefor3) | 3.0w | ⚪ 存档 | 专注收集与整理计算机科学、软件工程等专业技术电子书。 |
| [**5ec1cff**](https://channels.closetg.cc/c/real5ec1cff) | [@real5ec1cff](https://t.me/real5ec1cff) | 2.7w | 🟢 活跃 | 安卓系统与底层开发技术博客及开源动态个人频道 |
| [**Project X Channel**](https://channels.closetg.cc/c/projectXtls) | [@projectXtls](https://t.me/projectXtls) | 2.3w | ⚪ 存档 | 开源网络协议项目 Project X 官方发布频道 |
| [**linux.do 热议**](https://channels.closetg.cc/c/linuxdoit) | [@linuxdoit](https://t.me/linuxdoit) | 2.1w | ⚪ 存档 | 同步 linux.do 社区最新热门技术讨论 |
| [**利器｜软件工具与开源项目**](https://channels.closetg.cc/c/edgebyte) | [@edgebyte](https://t.me/edgebyte) | 1.9w | 🟢 活跃 | 推荐能直接解决问题的优质软件、工具与开源项目 |
| [**Scriptable 教学**](https://channels.closetg.cc/c/scriptableJS) | [@scriptableJS](https://t.me/scriptableJS) | 1.1w | ⚪ 存档 | 分享 iOS JavaScript 自动化组件 Scriptable 教程 |
| [**Arch Linux 中文消息**](https://channels.closetg.cc/c/archlinuxcn) | [@archlinuxcn](https://t.me/archlinuxcn) | 1.1w | ⚪ 存档 | 跟进 Arch Linux 中文社区新闻、滚挂预警与维护提示 |
| [**大虾的编程资源库**](https://channels.closetg.cc/c/programmingsrchub) | [@programmingsrchub](https://t.me/programmingsrchub) | 8,912 | ⚪ 存档 | 由程序员维护的编程学习资料、电子书与开发资源库 |
| [**层叠 - The Cascading**](https://channels.closetg.cc/c/outvivid) | [@outvivid](https://t.me/outvivid) | 8,212 | 🟢 活跃 | 聚焦开源业界新闻与技术社区深度观察 |
| [**程序员之家**](https://channels.closetg.cc/c/useless_project_ideas) | [@useless_project_ideas](https://t.me/useless_project_ideas) | 7,510 | ⚪ 存档 | 精选编程技术文章、开源项目与GitHub工具推荐 |
| [**秋水逸冰**](https://channels.closetg.cc/c/qiushuiyibing) | [@qiushuiyibing](https://t.me/qiushuiyibing) | 7,038 | ⚪ 存档 | 知名开发者秋水逸冰个人频道，发布开源脚本与作品 |
| [**独角Next <Dujiao-Next>**](https://channels.closetg.cc/c/dujiaoshuka) | [@dujiaoshuka](https://t.me/dujiaoshuka) | 6,600 | 🟢 活跃 | 开源系统独角Next官方更新日志与安全漏洞公告频道 |
| [**苹果cms官方通知频道**](https://channels.closetg.cc/c/maccms_channel) | [@maccms_channel](https://t.me/maccms_channel) | 6,582 | ⚪ 存档 | 开源内容管理系统苹果CMS官方版本发布与重要公告 |
| [**顶级开源项目分享**](https://channels.closetg.cc/c/top_opensource_project) | [@top_opensource_project](https://t.me/top_opensource_project) | 6,137 | ⚪ 存档 | 每日精选值得关注的编程语言、框架与创新开源项目 |
| [**codedump的电报频道**](https://channels.closetg.cc/c/codedump_notes) | [@codedump_notes](https://t.me/codedump_notes) | 5,414 | 🟢 活跃 | 发布个人技术博客文章、系统开发思考与书单推荐 |
| [**Arcadia 一站式代码自动化运维平台**](https://channels.closetg.cc/c/ArcadiaPanel) | [@ArcadiaPanel](https://t.me/ArcadiaPanel) | 4,616 | 🟢 活跃 | Arcadia开源代码自动化运维平台官方更新通知频道 |

👉 **[查看「开发编程与开源」全部 62 个频道 →](categories/dev.md)**

---

<a id="cat-tech"></a>
## 📰 科技资讯与极客观察（99）

> 科技媒体、消费电子观察、互联网周刊与高质量独立博客

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**风向旗参考快讯**](https://channels.closetg.cc/c/xhqcankao) | [@xhqcankao](https://t.me/xhqcankao) | 14.4w | 🟢 活跃 | 互联网科技新闻快讯，涵盖云服务、网盘等业界动态 |
| [**每日消费电子观察**](https://channels.closetg.cc/c/CE_Observe) | [@CE_Observe](https://t.me/CE_Observe) | 7.5w | 🟢 活跃 | 聚焦手机、PC、芯片与消费电子硬件行业观察 |
| [**LoopDNS 资讯播报**](https://channels.closetg.cc/c/DNSPODT) | [@DNSPODT](https://t.me/DNSPODT) | 6.9w | 🟢 活跃 | 简洁及时的科技与互联网综合资讯快报 |
| [**Solidot**](https://channels.closetg.cc/c/solidot) | [@solidot](https://t.me/solidot) | 4.3w | ⚪ 存档 | 奇客的资讯推送，覆盖开源、科学与科技新闻 |
| [**少数派 sspai**](https://channels.closetg.cc/c/sspai) | [@sspai](https://t.me/sspai) | 4.1w | 🟢 活跃 | 少数派官方频道，数字生活、效率工具与深度评测 |
| [**科技&趣闻&杂记**](https://channels.closetg.cc/c/kejiqu) | [@kejiqu](https://t.me/kejiqu) | 3.4w | ⚪ 存档 | 分享有价值的科技新闻、知识科普与趣闻 |
| [**互联网从业者充电站**](https://channels.closetg.cc/c/https1024) | [@https1024](https://t.me/https1024) | 3.0w | ⚪ 存档 | 面向程序员、产品、设计与运营的互联网行业干货分享。 |
| [**cnBeta 中文业界资讯站**](https://channels.closetg.cc/c/cnbeta_com) | [@cnbeta_com](https://t.me/cnbeta_com) | 2.7w | 🟢 活跃 | 老牌 IT 业界新闻与科技资讯实时推送 |
| [**Voyager HyperOS Update**](https://channels.closetg.cc/c/VoyagerMIUIUpdate) | [@VoyagerMIUIUpdate](https://t.me/VoyagerMIUIUpdate) | 2.2w | 🟢 活跃 | 小米澎湃 OS 与 MIUI 系统应用版本提取及更新推送 |
| [**科技圈的日常**](https://channels.closetg.cc/c/misakatech) | [@misakatech](https://t.me/misakatech) | 1.9w | 🟢 活跃 | 关注科技圈大事件与互联网产品动态 |
| [**Efficiency资源干货全收录**](https://channels.closetg.cc/c/quanshoulu) | [@quanshoulu](https://t.me/quanshoulu) | 1.7w | ⚪ 存档 | 收录推送优质开源项目、AI工具、效率教程与实用网站。 |
| [**小道消息**](https://channels.closetg.cc/c/WebNoteslah) | [@WebNoteslah](https://t.me/WebNoteslah) | 1.7w | 🟢 活跃 | 互联网行业观察、产品思考与科技动态 |
| [**sirpdboy-openwrt固件分享频道**](https://channels.closetg.cc/c/sirpdboy_openwrt) | [@sirpdboy_openwrt](https://t.me/sirpdboy_openwrt) | 1.5w | ⚪ 存档 | 开源路由器系统OpenWrt定制固件编译与更新发布频道。 |
| [**科技爱好者周刊**](https://channels.closetg.cc/c/scitech_fans) | [@scitech_fans](https://t.me/scitech_fans) | 1.4w | ⚪ 存档 | 阮一峰授权同步，每周五分享值得关注的科技内容 |
| [**caoz 的梦呓**](https://channels.closetg.cc/c/caozsay) | [@caozsay](https://t.me/caozsay) | 1.4w | ⚪ 存档 | 互联网创业、技术成长与商业逻辑思考随笔 |
| [**灵车漂移**](https://channels.closetg.cc/c/Hearse_Drifting) | [@Hearse_Drifting](https://t.me/Hearse_Drifting) | 1.0w | ⚪ 存档 | 消费电子捡漏与数码硬件避坑观察 |
| [**KoolCenter LEDE & iStoreOS 固件**](https://channels.closetg.cc/c/koollede) | [@koollede](https://t.me/koollede) | 1.0w | ⚪ 存档 | 官方OpenWrt与iStoreOS路由器固件发布 |
| [**Magisk模块开发与交流-通知/文件**](https://channels.closetg.cc/c/xiao_baiyang) | [@xiao_baiyang](https://t.me/xiao_baiyang) | 9,731 | ⚪ 存档 | 安卓Magisk模块开发教程、实用模块与文件分享 |
| [**科技玩家**](https://channels.closetg.cc/c/kejiwanjiarss) | [@kejiwanjiarss](https://t.me/kejiwanjiarss) | 9,698 | ⚪ 存档 | 科技玩家博客文章实时推送，涵盖NAS与数码折腾 |
| [**LetITFly News**](https://channels.closetg.cc/c/LetITFlyW) | [@LetITFlyW](https://t.me/LetITFlyW) | 9,525 | 🟢 活跃 | 关注 Android、Windows、Web 与消费电子动态 |

👉 **[查看「科技资讯与极客观察」全部 99 个频道 →](categories/tech.md)**

---

<a id="cat-news"></a>
## 🌍 国内外新闻与深度阅读（140）

> 即时新闻编译、公共广播媒体、热点追踪与维基百科动态

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**竹新社**](https://channels.closetg.cc/c/tnews365) | [@tnews365](https://t.me/tnews365) | 15.4w | 🟢 活跃 | 7×24 编译国内外主流媒体即时新闻快讯 |
| [**RTHK 即時新聞**](https://channels.closetg.cc/c/rthk_new_c) | [@rthk_new_c](https://t.me/rthk_new_c) | 5.4w | 🟢 活跃 | 香港电台中文即时新闻播报 |
| [**星洲日报 Sin Chew Daily**](https://channels.closetg.cc/c/sinchewtelegram) | [@sinchewtelegram](https://t.me/sinchewtelegram) | 4.4w | 🟢 活跃 | 马来西亚星洲日报官方频道，每日推送即时与重要新闻。 |
| [**全港交通消息**](https://channels.closetg.cc/c/HK_Traffic_News) | [@HK_Traffic_News](https://t.me/HK_Traffic_News) | 4.4w | 🟢 活跃 | 香港即时公共交通与路况信息推送 |
| [**香港新聞及資訊TG廣播 HKTGB**](https://channels.closetg.cc/c/hktgb) | [@hktgb](https://t.me/hktgb) | 4.3w | ⚪ 存档 | 汇整香港各大重要新闻与时事资讯的中文广播频道 |
| [**NOW 新聞**](https://channels.closetg.cc/c/nowtv_news) | [@nowtv_news](https://t.me/nowtv_news) | 4.3w | 🟢 活跃 | 自动同步推送香港 Now TV 港闻与两岸国际即时新闻 |
| [**美国之音**](https://channels.closetg.cc/c/voachinese) | [@voachinese](https://t.me/voachinese) | 4.2w | 🟢 活跃 | 美国之音中文网官方频道，报道国际与美中重要时政新闻。 |
| [**獨立媒體 inmediahk.net**](https://channels.closetg.cc/c/inmediahknet) | [@inmediahknet](https://t.me/inmediahknet) | 3.8w | ⚪ 存档 | 香港独立媒体官方频道，发布本地时政、社会与深度报道 |
| [**纽约时报 全文 实时推送**](https://channels.closetg.cc/c/niuyueshibao_rss) | [@niuyueshibao_rss](https://t.me/niuyueshibao_rss) | 3.6w | 🟢 活跃 | 实时同步推送纽约时报中文网全文报道的RSS订阅频道。 |
| [**BBC中文 全文 实时推送**](https://channels.closetg.cc/c/bbczhongwen_rss) | [@bbczhongwen_rss](https://t.me/bbczhongwen_rss) | 2.7w | 🟢 活跃 | 实时同步推送BBC中文网全文资讯的RSS新闻订阅频道。 |
| [**FREE 中文**](https://channels.closetg.cc/c/freechinese) | [@freechinese](https://t.me/freechinese) | 2.6w | 🟢 活跃 | 国际新闻与全球要闻中文实时同步 |
| [**Channel C TG頻道**](https://channels.closetg.cc/c/channelchk) | [@channelchk](https://t.me/channelchk) | 2.6w | ⚪ 存档 | 香港网络新闻媒体频道，聚焦城市热话、突发资讯与文化。 |
| [**Winrayland中文媒体网站**](https://channels.closetg.cc/c/winrayland) | [@winrayland](https://t.me/winrayland) | 2.5w | ⚪ 存档 | 马来西亚中文媒体资讯频道，追踪每日新闻与时事动态 |
| [**中国报 China Press**](https://channels.closetg.cc/c/chinapressonline) | [@chinapressonline](https://t.me/chinapressonline) | 2.3w | 🟢 活跃 | 马来西亚《中国报》官方新闻频道，推送本地与国际要闻 |
| [**华尔街日报 RSS**](https://channels.closetg.cc/c/wsj_rss) | [@wsj_rss](https://t.me/wsj_rss) | 2.3w | ⚪ 存档 | 通过RSS实时推送华尔街日报中文网全球商业与时政报道。 |
| [**60 秒早间阅读**](https://channels.closetg.cc/c/NEWSPJAPK) | [@NEWSPJAPK](https://t.me/NEWSPJAPK) | 2.0w | 🟢 活跃 | 每日晨间新闻摘要，一分钟速览当日要闻 |
| [**知乎日报 全文实时推送**](https://channels.closetg.cc/c/zhihuribao_rss) | [@zhihuribao_rss](https://t.me/zhihuribao_rss) | 1.7w | ⚪ 存档 | RSS 实时全文推送知乎日报精选问答与专栏 |
| [**一个军盲**](https://channels.closetg.cc/c/junmang) | [@junmang](https://t.me/junmang) | 1.7w | 🟢 活跃 | 聚焦国际局势、军事观察与新闻转载的克制理性资讯频道。 |
| [**端传媒 RSS**](https://channels.closetg.cc/c/theinitium_rss) | [@theinitium_rss](https://t.me/theinitium_rss) | 1.6w | ⚪ 存档 | 通过RSS自动同步端传媒华语深度新闻报道与评论文章。 |
| [**美国之音 全文 实时推送**](https://channels.closetg.cc/c/meiguozhiyin_rss) | [@meiguozhiyin_rss](https://t.me/meiguozhiyin_rss) | 1.5w | 🟢 活跃 | 实时同步推送美国之音中文网全文报道的RSS订阅频道。 |

👉 **[查看「国内外新闻与深度阅读」全部 140 个频道 →](categories/news.md)**

---

<a id="cat-apple"></a>
## 🍎 Apple 与移动数码（48）

> iOS / macOS 精品应用、TestFlight 测试、限免情报与移动生态

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**TestFlightX**](https://channels.closetg.cc/c/TestFlightX) | [@TestFlightX](https://t.me/TestFlightX) | 5.1w | ⚪ 存档 | 实时分享可加入的 iOS TestFlight 公开测试链接 |
| [**Shadowrocket News**](https://channels.closetg.cc/c/ShadowrocketNews) | [@ShadowrocketNews](https://t.me/ShadowrocketNews) | 4.5w | ⚪ 存档 | Shadowrocket iOS/iPadOS 版本更新与功能说明 |
| [**小声逼逼｜Apple 生态挖宝**](https://channels.closetg.cc/c/me888888888888) | [@me888888888888](https://t.me/me888888888888) | 4.0w | 🟢 活跃 | 发掘 Apple TV / iOS / macOS 实用好软与影音玩法 |
| [**Quantumult X News**](https://channels.closetg.cc/c/QuanXNews) | [@QuanXNews](https://t.me/QuanXNews) | 4.0w | ⚪ 存档 | Quantumult X 版本迭代与配置资讯官方发布 |
| [**Apple Nuts**](https://channels.closetg.cc/c/AppleNuts) | [@AppleNuts](https://t.me/AppleNuts) | 3.6w | ⚪ 存档 | 专注 Apple 生态资讯、系统动态与使用技巧 |
| [**折腾搞机频道**](https://channels.closetg.cc/c/tossichannel) | [@tossichannel](https://t.me/tossichannel) | 2.8w | 🟢 活跃 | 苹果生态爱好者频道，探索分享iPhone实用玩法与技巧。 |
| [**APTV通知频道**](https://channels.closetg.cc/c/AptvPlayerChannel) | [@AptvPlayerChannel](https://t.me/AptvPlayerChannel) | 2.6w | 🟢 活跃 | 苹果生态IPTV播放器APTV官方版本更新通知频道。 |
| [**Stash Channel**](https://channels.closetg.cc/c/StashFeed) | [@StashFeed](https://t.me/StashFeed) | 2.5w | 🟢 活跃 | iOS / macOS 网络调试工具 Stash 官方发布频道 |
| [**IPAPatch**](https://channels.closetg.cc/c/IPAPatch) | [@IPAPatch](https://t.me/IPAPatch) | 1.8w | ⚪ 存档 | iOS 无根越狱软件源及苹果插件开发更新发布频道 |
| [**eSIM 情报分享**](https://channels.closetg.cc/c/eSIMhelp) | [@eSIMhelp](https://t.me/eSIMhelp) | 1.4w | ⚪ 存档 | 跨境 eSIM 套餐情报与海外手机卡实测体验 |
| [**Drivemby**](https://channels.closetg.cc/c/forwardplayer) | [@forwardplayer](https://t.me/forwardplayer) | 1.3w | ⚪ 存档 | 苹果端网盘视频刮削播放器 Forward 更新频道 |
| [**iBeta 尝鲜派**](https://channels.closetg.cc/c/ibeta_channel) | [@ibeta_channel](https://t.me/ibeta_channel) | 1.3w | 🟢 活跃 | 追踪 iOS / macOS / iPadOS 测试版更新与尝鲜资讯 |
| [**App Store 限免应用**](https://channels.closetg.cc/c/ooapps) | [@ooapps](https://t.me/ooapps) | 1.3w | 🟢 活跃 | 推送 App Store 优质限时免费与冰点降价应用 |
| [**NewMobileLife**](https://channels.closetg.cc/c/newmobilelife) | [@newmobilelife](https://t.me/newmobilelife) | 1.3w | ⚪ 存档 | 限时免费情报、Apple 资讯与实用数码技巧 |
| [**折腾 App 探索｜iOS 限免与 TF**](https://channels.closetg.cc/c/TossTF) | [@TossTF](https://t.me/TossTF) | 1.2w | 🟢 活跃 | 每日挖掘 iOS 限免应用与 TestFlight 测试名额 |
| [**Loon Community News**](https://channels.closetg.cc/c/Loon_Community) | [@Loon_Community](https://t.me/Loon_Community) | 1.1w | ⚪ 存档 | iOS 网络工具 Loon 第三方社区插件与动态资讯频道 |
| [**Surge TestFlight Feed**](https://channels.closetg.cc/c/SurgeTestFlightFeed) | [@SurgeTestFlightFeed](https://t.me/SurgeTestFlightFeed) | 1.1w | ⚪ 存档 | Surge 全平台官方测试版更新日志推送频道 |
| [**TestFlight News**](https://channels.closetg.cc/c/testflights) | [@testflights](https://t.me/testflights) | 1.0w | ⚪ 存档 | 收集分享 iOS TestFlight 公开测试地址与注意事项 |
| [**MVision Channel**](https://channels.closetg.cc/c/MVisionTChannel) | [@MVisionTChannel](https://t.me/MVisionTChannel) | 8,072 | ⚪ 存档 | Apple TV 与 tvOS 原生应用开发动态频道 |
| [**iPhone 18 門市取貨通知**](https://channels.closetg.cc/c/iphone18hk) | [@iphone18hk](https://t.me/iphone18hk) | 5,717 | ⚪ 存档 | 实时监控并推送香港苹果官方门店iPhone现货通知 |

👉 **[查看「Apple 与移动数码」全部 48 个频道 →](categories/apple.md)**

---

<a id="cat-software"></a>
## 🛠 效率工具与软件推荐（123）

> 跨平台实用软件、小众效率工具、自动化脚本与更新日志

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**APP喵 - 软件资源共享**](https://channels.closetg.cc/c/appmew) | [@appmew](https://t.me/appmew) | 16.5w | 🟢 活跃 | 发现并分享实用 APP、网站工具、限免与效率教程 |
| [**Widget 软件工具资源分享**](https://channels.closetg.cc/c/WidgetChannel) | [@WidgetChannel](https://t.me/WidgetChannel) | 10.0w | 🟢 活跃 | 每日推送实用软件、在线工具、效率网站与科技资讯 |
| [**资源分享｜软件/网站/工具**](https://channels.closetg.cc/c/LCGFX) | [@LCGFX](https://t.me/LCGFX) | 8.1w | 🟢 活跃 | 分享免费实用软件、开源工具与在线效率网站 |
| [**Telegram 中文**](https://channels.closetg.cc/c/Tele_zh_TW) | [@Tele_zh_TW](https://t.me/Tele_zh_TW) | 7.8w | ⚪ 存档 | 提供 Telegram 繁体中文化语言包与使用入口指南 |
| [**Telegram简体中文语言包**](https://channels.closetg.cc/c/Simplified_Chinese) | [@Simplified_Chinese](https://t.me/Simplified_Chinese) | 6.4w | ⚪ 存档 | Telegram 简体中文语言包分发与更新通知频道 |
| [**好软分享**](https://channels.closetg.cc/c/haoruanfenxiang) | [@haoruanfenxiang](https://t.me/haoruanfenxiang) | 6.4w | 🟢 活跃 | 持续整理口碑实用的多平台软件与效率工具 |
| [**飞鱼资源分享｜冲浪指南**](https://channels.closetg.cc/c/catlucky3) | [@catlucky3](https://t.me/catlucky3) | 6.4w | ⚪ 存档 | 分享浏览器插件脚本、软件工具与效率网站 |
| [**极客分享**](https://channels.closetg.cc/c/geekshare) | [@geekshare](https://t.me/geekshare) | 6.3w | 🟢 活跃 | 专注分享高质量网站、效率 APP 与有趣开源项目 |
| [**Clash Verge Rev Channel**](https://channels.closetg.cc/c/clash_verge_re) | [@clash_verge_re](https://t.me/clash_verge_re) | 6.0w | ⚪ 存档 | 开源跨平台网络代理客户端官方更新与通知频道 |
| [**QAuxiliary**](https://channels.closetg.cc/c/QAuxiliary) | [@QAuxiliary](https://t.me/QAuxiliary) | 4.6w | ⚪ 存档 | 开源安卓 QQ 功能增强 Xposed 模块发布频道 |
| [**Nekogram APKs**](https://channels.closetg.cc/c/NekogramAPKs) | [@NekogramAPKs](https://t.me/NekogramAPKs) | 4.4w | ⚪ 存档 | 开源第三方 Telegram 客户端 Nekogram 官方 APK 发布 |
| [**软件/网站/开源分享**](https://channels.closetg.cc/c/txwl666) | [@txwl666](https://t.me/txwl666) | 4.2w | ⚪ 存档 | 整理跨平台实用软件、便捷在线工具与开源项目 |
| [**Hide My Applist**](https://channels.closetg.cc/c/HideMyApplist) | [@HideMyApplist](https://t.me/HideMyApplist) | 4.1w | ⚪ 存档 | 开源安卓隐藏应用列表隐私模块正式版与测试版发布频道 |
| [**PPbuzz｜PP分享**](https://channels.closetg.cc/c/ppbuzz_pro) | [@ppbuzz_pro](https://t.me/ppbuzz_pro) | 3.8w | 🟢 活跃 | 收集分享实用工具、高效站点与数码技巧 |
| [**Nekogram**](https://channels.closetg.cc/c/NekoUpdates) | [@NekoUpdates](https://t.me/NekoUpdates) | 3.7w | ⚪ 存档 | 开源第三方 Telegram 客户端官方更新发布频道 |
| [**Appinn Feed｜小众软件**](https://channels.closetg.cc/c/appinnfeed) | [@appinnfeed](https://t.me/appinnfeed) | 2.8w | ⚪ 存档 | 小众软件官方内容更新，发掘免费小巧的实用工具 |
| [**QStory-Releases**](https://channels.closetg.cc/c/WhenFlowersAreInBloom) | [@WhenFlowersAreInBloom](https://t.me/WhenFlowersAreInBloom) | 2.7w | ⚪ 存档 | QQ 平台安卓 LSPosed 增强模块版本发布频道 |
| [**TVBox开发版**](https://channels.closetg.cc/c/TVBoxOSC) | [@TVBoxOSC](https://t.me/TVBoxOSC) | 2.7w | ⚪ 存档 | 开源电视盒子播放器TVBox开发版自动构建与版本发布。 |
| [**uz影视**](https://channels.closetg.cc/c/uzvideoplay) | [@uzvideoplay](https://t.me/uzvideoplay) | 2.1w | ⚪ 存档 | 跨平台追剧与电视直播播放器uz影视的官方动态发布频道。 |
| [**APP喵 - 精选**](https://channels.closetg.cc/c/miaoaaaaa) | [@miaoaaaaa](https://t.me/miaoaaaaa) | 2.0w | 🟢 活跃 | 每日精选 AI、软件、开源项目与极客效率资源 |

👉 **[查看「效率工具与软件推荐」全部 123 个频道 →](categories/software.md)**

---

<a id="cat-cloud"></a>
## ☁️ 云服务、VPS 与网络硬件（83）

> VPS 测评与补货监控、开源路由固件、NAS 与网络测速

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**Duyao｜SpeedTest 网络测速**](https://channels.closetg.cc/c/DuyaoSS) | [@DuyaoSS](https://t.me/DuyaoSS) | 6.8w | 🟢 活跃 | 长期网络线路测速观察与科技生活资讯转发 |
| [**Surge & Loon & QX 脚本收集**](https://channels.closetg.cc/c/NobyDa) | [@NobyDa](https://t.me/NobyDa) | 6.2w | 🟢 活跃 | 知名开源作者维护的网络调试工具脚本与规则更新 |
| [**Skyline Connect 公告板**](https://channels.closetg.cc/c/skylineconnect_announcement) | [@skylineconnect_announcement](https://t.me/skylineconnect_announcement) | 5.1w | 🟢 活跃 | 日本与新加坡云服务器、独立服务器及网络传输服务公告。 |
| [**可莉日常｜Loon 资源**](https://channels.closetg.cc/c/ibilibili) | [@ibilibili](https://t.me/ibilibili) | 4.3w | 🟢 活跃 | 整理分享 iOS Loon 插件、模块与配置资源 |
| [**VPS 信号旗播报**](https://channels.closetg.cc/c/vps_xhq) | [@vps_xhq](https://t.me/vps_xhq) | 3.9w | ⚪ 存档 | 关注全球 VPS 商家动态、线路变动与业界热点 |
| [**老毛子 Padavan 固件发布**](https://channels.closetg.cc/c/pdcn1) | [@pdcn1](https://t.me/pdcn1) | 3.2w | ⚪ 存档 | 路由器第三方开源固件 Padavan 编译发布频道 |
| [**NodeSeek官方频道**](https://channels.closetg.cc/c/nodeseekc) | [@nodeseekc](https://t.me/nodeseekc) | 2.5w | 🟢 活跃 | 中文VPS与云主机社区NodeSeek官方公告与精选。 |
| [**ShellCrash 发布**](https://channels.closetg.cc/c/ShellClash) | [@ShellClash](https://t.me/ShellClash) | 1.7w | ⚪ 存档 | 支持 Linux 与 OpenWrt 环境的轻量网络工具发布 |
| [**Flippy OpenWrt/Armbian 固件**](https://channels.closetg.cc/c/openwrt_flippy) | [@openwrt_flippy](https://t.me/openwrt_flippy) | 1.7w | ⚪ 存档 | 软路由与 ARM 盒子 OpenWrt/Armbian 固件更新 |
| [**PT 风向旗**](https://channels.closetg.cc/c/Ptfxq) | [@Ptfxq](https://t.me/Ptfxq) | 1.7w | 🟢 活跃 | 追踪国内外 PT 站动态、开注消息与存储折腾 |
| [**AKILE NOTICE**](https://channels.closetg.cc/c/akile_notice) | [@akile_notice](https://t.me/akile_notice) | 1.6w | ⚪ 存档 | Akile 云服务器商家官方公告与维护通知频道 |
| [**Leonn 的博客｜VPS 与主机**](https://channels.closetg.cc/c/liyuans) | [@liyuans](https://t.me/liyuans) | 1.4w | 🟢 活跃 | 分享性价比主机、VPS 优惠与折腾笔记 |
| [**主机资讯 & 特价 VPS 补货**](https://channels.closetg.cc/c/GCPCN) | [@GCPCN](https://t.me/GCPCN) | 1.2w | 🟢 活跃 | 主机行业资讯与热门特价 VPS 补货监控提醒 |
| [**CloudNAS 发布频道**](https://channels.closetg.cc/c/cloud_nas) | [@cloud_nas](https://t.me/cloud_nas) | 1.2w | ⚪ 存档 | 云盘挂载与本地 NAS 工具 CloudNAS 版本更新 |
| [**1024 社区｜VPS 与 Linux**](https://channels.closetg.cc/c/Hello_1024) | [@Hello_1024](https://t.me/Hello_1024) | 1.2w | ⚪ 存档 | 分享 VPS 运维资讯与 Linux 实用学习笔记 |
| [**搬瓦工补货推送**](https://channels.closetg.cc/c/BandwagonHostNews) | [@BandwagonHostNews](https://t.me/BandwagonHostNews) | 1.2w | ⚪ 存档 | 搬瓦工VPS套餐补货通知与重要服务动态推送 |
| [**靠谱VPS推荐 - VPS仓/古博**](https://channels.closetg.cc/c/vpscang) | [@vpscang](https://t.me/vpscang) | 1.1w | ⚪ 存档 | 亲测靠谱VPS主机推荐与热门商家补货信息推送 |
| [**HostMonit-全球主机补货通知**](https://channels.closetg.cc/c/hostmonit) | [@hostmonit](https://t.me/hostmonit) | 9,936 | 🟢 活跃 | 全球热门VPS与云主机库存监控及补货实时推送 |
| [**NS 严选｜NodeSelect**](https://channels.closetg.cc/c/nodeselect) | [@nodeselect](https://t.me/nodeselect) | 9,836 | 🟢 活跃 | 精选 NodeSeek 社区优质主机测评与行业资讯 |
| [**主机百科资讯分享**](https://channels.closetg.cc/c/zhujiwiki_info) | [@zhujiwiki_info](https://t.me/zhujiwiki_info) | 9,339 | ⚪ 存档 | 主机百科官方VPS评测、云主机促销与行业资讯 |

👉 **[查看「云服务、VPS 与网络硬件」全部 83 个频道 →](categories/cloud.md)**

---

<a id="cat-security"></a>
## 🔐 信息安全与技术研究（14）

> 网络安全笔记、GitHub 安全开源项目与隐私通信工具

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**Iyouport**](https://channels.closetg.cc/c/iyouport) | [@iyouport](https://t.me/iyouport) | 2.9w | 🟢 活跃 | 关注数字安全、隐私保护与开源情报分析的中文频道 |
| [**Geph 迷雾通官方通知**](https://channels.closetg.cc/c/gephannounce) | [@gephannounce](https://t.me/gephannounce) | 2.3w | ⚪ 存档 | 开源抗审查网络工具 Geph 官方更新与公告 |
| [**安全上网，注意事项**](https://channels.closetg.cc/c/anquanshangwang) | [@anquanshangwang](https://t.me/anquanshangwang) | 1.5w | ⚪ 存档 | 转载普及个人网络安全、数字隐私保护与安全上网指南。 |
| [**GitHub 红队安全项目聚合**](https://channels.closetg.cc/c/GithubRedTeam) | [@GithubRedTeam](https://t.me/GithubRedTeam) | 1.5w | 🟢 活跃 | 定时推送 GitHub Trending 安全领域开源工具与研究 |
| [**信息安全技术频道**](https://channels.closetg.cc/c/tg_InternetSecurity) | [@tg_InternetSecurity](https://t.me/tg_InternetSecurity) | 1.2w | ⚪ 存档 | 专注网络安全与隐私保护资讯，分享信息安全技术与实践。 |
| [**R 探长｜云服务脚本**](https://channels.closetg.cc/c/agentONE_R) | [@agentONE_R](https://t.me/agentONE_R) | 1.1w | ⚪ 存档 | 分享云服务运维自动化程序与实用技术脚本 |
| [**网络安全笔记**](https://channels.closetg.cc/c/tsecrecord) | [@tsecrecord](https://t.me/tsecrecord) | 7,159 | ⚪ 存档 | 持续积累网络安全、漏洞原理与 AI 安全学习笔记 |
| [**T00ls公开频道**](https://channels.closetg.cc/c/T00lsCom) | [@T00lsCom](https://t.me/T00lsCom) | 3,575 | 🟢 活跃 | T00ls官方频道，分享中文网络安全资讯与攻防技术研究 |
| [**AdGuard消息**](https://channels.closetg.cc/c/AdGuardcn) | [@AdGuardcn](https://t.me/AdGuardcn) | 2,385 | 🟢 活跃 | 广告拦截工具官方中文频道，分享网络安全与隐私保护资讯 |
| [**Tombkeeper**](https://channels.closetg.cc/c/tombkeepertk) | [@tombkeepertk](https://t.me/tombkeepertk) | 1,803 | 🟢 活跃 | 网络安全专家于旸技术科普与个人动态同步频道 |
| [**FutaGuard**](https://channels.closetg.cc/c/FutaGuard) | [@FutaGuard](https://t.me/FutaGuard) | 670 | ⚪ 存档 | 专注网络隐私新闻、广告拦截与信息安全观点的频道 |
| [**R2D2**](https://channels.closetg.cc/c/R2D2_Channel) | [@R2D2_Channel](https://t.me/R2D2_Channel) | 413 | ⚪ 存档 | 专注网络隐私保护与个人数字安全知识的分享频道 |
| [**privacy.noarch**](https://channels.closetg.cc/c/privacy_noarch) | [@privacy_noarch](https://t.me/privacy_noarch) | 232 | ⚪ 存档 | 开源中文数字隐私防护与反监控指南电子书更新 |
| [**HKJunkCall**](https://channels.closetg.cc/c/hkjunkcall) | [@hkjunkcall](https://t.me/hkjunkcall) | 145 | ⚪ 存档 | 关注香港电话骚扰、不良推销与防诈骗资讯 |

---

<a id="cat-finance"></a>
## 📈 财经投资与商业分析（74）

> 7×24 财经快讯、美股/港股/A股、宏观经济与商业媒体

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**郭哲榮分析師**](https://channels.closetg.cc/c/a178178) | [@a178178](https://t.me/a178178) | 6.4w | 🟢 活跃 | 台湾持牌投顾分析师官方频道，分享台股与财经新闻解读 |
| [**华尔街见闻｜财经时讯**](https://channels.closetg.cc/c/FinanceNewsDaily) | [@FinanceNewsDaily](https://t.me/FinanceNewsDaily) | 4.9w | 🟢 活跃 | 7×24 覆盖全球股市、外汇、债券与大宗商品动态 |
| [**金十数据 闪电资讯**](https://channels.closetg.cc/c/jin10light) | [@jin10light](https://t.me/jin10light) | 4.0w | 🟢 活跃 | 24 小时极速推送宏观经济、金融与市场快讯 |
| [**财经慢报**](https://channels.closetg.cc/c/Financial_Express) | [@Financial_Express](https://t.me/Financial_Express) | 3.6w | 🟢 活跃 | 中立客观覆盖全球股市、外汇与大宗商品泛财经快讯 |
| [**金十数据**](https://channels.closetg.cc/c/jinshishuju2) | [@jinshishuju2](https://t.me/jinshishuju2) | 2.6w | ⚪ 存档 | 全天候实时追踪全球财经快讯、宏观数据与金融市场事件。 |
| [**定錨產業筆記**](https://channels.closetg.cc/c/investanchors) | [@investanchors](https://t.me/investanchors) | 2.2w | 🟢 活跃 | 深度追踪半导体与科技产业趋势的专业财经研究笔记频道。 |
| [**林睿閎證券分析師-John**](https://channels.closetg.cc/c/johnstock888) | [@johnstock888](https://t.me/johnstock888) | 2.2w | ⚪ 存档 | 台湾持牌证券分析师分享产业趋势观察与股市投资研究。 |
| [**Time 经济观察**](https://channels.closetg.cc/c/TimeHorizonX) | [@TimeHorizonX](https://t.me/TimeHorizonX) | 2.1w | 🟢 活跃 | 聚焦宏观经济、公共政策与全球金融市场分析 |
| [**智能講股 7x24財經新聞快訊**](https://channels.closetg.cc/c/StockIntelligenceNews) | [@StockIntelligenceNews](https://t.me/StockIntelligenceNews) | 1.7w | 🟢 活跃 | 全天候实时推送各大平台中文财经快讯与金融市场动态 |
| [**彭博中文 股票财经新闻**](https://channels.closetg.cc/c/BloombergZh) | [@BloombergZh](https://t.me/BloombergZh) | 1.3w | ⚪ 存档 | 同步彭博中文全球商业与金融市场深度报道 |
| [**经济信息联播**](https://channels.closetg.cc/c/eco_cn) | [@eco_cn](https://t.me/eco_cn) | 1.1w | 🟢 活跃 | 独立财经早报，汇总美股、A股收市信息与重点研报 |
| [**楚狂人**](https://channels.closetg.cc/c/madchuwin) | [@madchuwin](https://t.me/madchuwin) | 1.1w | 🟢 活跃 | 台湾投资理财自媒体楚狂人的市场观点与播客更新 |
| [**財經殘酷史**](https://channels.closetg.cc/c/CruelsHistoryOfFinancial) | [@CruelsHistoryOfFinancial](https://t.me/CruelsHistoryOfFinancial) | 1.0w | 🟢 活跃 | 专注金融市场观察与投资风险反思的财经评论频道 |
| [**华尔街日报 财经新闻**](https://channels.closetg.cc/c/hejrb233) | [@hejrb233](https://t.me/hejrb233) | 8,668 | ⚪ 存档 | 推送华尔街日报全球财经与商业重磅报道 |
| [**财经快讯 24H**](https://channels.closetg.cc/c/fnnew) | [@fnnew](https://t.me/fnnew) | 8,225 | ⚪ 存档 | 全天候滚动推送 A 股、美股与宏观金融快讯 |
| [**小朋友學投資-愛德恩速覽**](https://channels.closetg.cc/c/printmoneey) | [@printmoneey](https://t.me/printmoneey) | 8,147 | ⚪ 存档 | 股市新闻整理、每日早报与公开市场资讯速览频道 |
| [**FT中文网 全文 实时推送**](https://channels.closetg.cc/c/ftzhongwen_rss) | [@ftzhongwen_rss](https://t.me/ftzhongwen_rss) | 7,188 | 🟢 活跃 | 英国金融时报FT中文网财经与商业报道全文实时推送 |
| [**CCS Channel**](https://channels.closetg.cc/c/YourAuditor) | [@YourAuditor](https://t.me/YourAuditor) | 7,125 | 🟢 活跃 | 马来西亚十面埋伏财税审计与企业合规专业资讯频道 |
| [**美股频道 Stock USA**](https://channels.closetg.cc/c/mgstock) | [@mgstock](https://t.me/mgstock) | 7,100 | ⚪ 存档 | 美股市场动态、财报观察与交易研究分享 |
| [**A股股票轻舟股市指标**](https://channels.closetg.cc/c/qzdzb) | [@qzdzb](https://t.me/qzdzb) | 7,082 | 🟢 活跃 | 专注A股股票基金技术分析、自研指标与财经资讯分享 |

👉 **[查看「财经投资与商业分析」全部 74 个频道 →](categories/finance.md)**

---

<a id="cat-web3"></a>
## ⛓ Web3 与区块链资讯（55）

> 区块链一线媒体、链上数据分析、交易所官方公告与行业招聘

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**Toncoin 中文频道**](https://channels.closetg.cc/c/toncoin_cn) | [@toncoin_cn](https://t.me/toncoin_cn) | 18.8w | ⚪ 存档 | TON区块链官方中文频道，发布生态动态与项目公告。 |
| [**Telo News 简体中文**](https://channels.closetg.cc/c/telonews_cn) | [@telonews_cn](https://t.me/telonews_cn) | 12.0w | ⚪ 存档 | 覆盖加密货币、DeFi 与 Web3 行业新闻与数据分析 |
| [**方程式新闻 EquationNews**](https://channels.closetg.cc/c/EquationNews) | [@EquationNews](https://t.me/EquationNews) | 7.4w | 🟢 活跃 | 实时华语加密市场快讯媒体，面向交易者提供高速资讯。 |
| [**DeJob｜Web3 招聘求职**](https://channels.closetg.cc/c/DeJob_official) | [@DeJob_official](https://t.me/DeJob_official) | 4.4w | 🟢 活跃 | 专注 Web3 与 AI 领域的中英文远程与全职岗位发布 |
| [**動區動趨 BlockTempo**](https://channels.closetg.cc/c/blocktemponews) | [@blocktemponews](https://t.me/blocktemponews) | 4.0w | ⚪ 存档 | 台湾知名区块链媒体官方频道，推送即时Web3行业新闻。 |
| [**币安中文公告**](https://channels.closetg.cc/c/binance_cn) | [@binance_cn](https://t.me/binance_cn) | 3.9w | 🟢 活跃 | 币安官方中文公告，实时同步上币与平台动态 |
| [**BlockBeats 律动**](https://channels.closetg.cc/c/theblockbeats) | [@theblockbeats](https://t.me/theblockbeats) | 3.8w | ⚪ 存档 | 专业区块链研究机构与 Web3 一线快讯媒体 |
| [**PANews Web3 资讯**](https://channels.closetg.cc/c/ChannelPANews) | [@ChannelPANews](https://t.me/ChannelPANews) | 2.5w | 🟢 活跃 | 提供加密货币与 Web3 行业一线快讯及深度研报 |
| [**提阿非羅 TIABTC**](https://channels.closetg.cc/c/tiaalert) | [@tiaalert](https://t.me/tiaalert) | 2.2w | ⚪ 存档 | 日更加密市场技术分析与交易心得分享 |
| [**Odaily资讯速递**](https://channels.closetg.cc/c/Odaily_News) | [@Odaily_News](https://t.me/Odaily_News) | 2.0w | 🟢 活跃 | 星球日报官方快讯频道，推送Web3与加密行业精选资讯。 |
| [**Foresight News**](https://channels.closetg.cc/c/foresightnews) | [@foresightnews](https://t.me/foresightnews) | 1.9w | 🟢 活跃 | 专注加密与 Web3 领域的全天候新闻与深度研究 |
| [**TechFlow 深潮**](https://channels.closetg.cc/c/TechFlowDaily) | [@TechFlowDaily](https://t.me/TechFlowDaily) | 1.8w | 🟢 活跃 | 深潮 TechFlow 官方频道，覆盖 Crypto 与 AI 行业动态 |
| [**吴说区块链 新闻与深度**](https://channels.closetg.cc/c/wublock) | [@wublock](https://t.me/wublock) | 1.6w | 🟢 活跃 | 知名华语区块链媒体，提供一线调查新闻与深度分析 |
| [**加密货币知识库**](https://channels.closetg.cc/c/jmhbzsk) | [@jmhbzsk](https://t.me/jmhbzsk) | 1.3w | 🟢 活跃 | 整理加密货币常用工具站点与入门进阶知识 |
| [**币安（中国）官方公告**](https://channels.closetg.cc/c/BinanceZhongguo) | [@BinanceZhongguo](https://t.me/BinanceZhongguo) | 1.3w | 🟢 活跃 | 币安中文官方公告频道，第一时间发布平台动态与行业资讯。 |
| [**链求君精选分享**](https://channels.closetg.cc/c/lianqiujun) | [@lianqiujun](https://t.me/lianqiujun) | 1.3w | 🟢 活跃 | 聚焦 Crypto 与 AI 交叉赛道的投研信息整理 |
| [**桑幣區識 Zombit**](https://channels.closetg.cc/c/zombitinfo) | [@zombitinfo](https://t.me/zombitinfo) | 1.3w | 🟢 活跃 | 专业区块链财经自媒体，提供时事新闻、专栏与趋势周报。 |
| [**金色财经新闻频道**](https://channels.closetg.cc/c/jscjkx) | [@jscjkx](https://t.me/jscjkx) | 1.3w | ⚪ 存档 | 区块链产业资讯平台金色财经官方快讯与行业动态频道。 |
| [**每日幣研｜市場分析 & 鏈上週報**](https://channels.closetg.cc/c/cryptowesearch_news) | [@cryptowesearch_news](https://t.me/cryptowesearch_news) | 1.2w | 🟢 活跃 | 专注加密市场分析、链上数据周报与Web3投资知识科普。 |
| [**金色财经**](https://channels.closetg.cc/c/jinse2026) | [@jinse2026](https://t.me/jinse2026) | 1.1w | ⚪ 存档 | 金色财经官方区块链新闻、行业资讯与行情数据频道 |

👉 **[查看「Web3 与区块链资讯」全部 55 个频道 →](categories/web3.md)**

---

<a id="cat-reading"></a>
## 📚 电子书、期刊与知识学习（188）

> 电子书与外刊杂志、中文播客、学术科普、书单与语言学习

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**电子书/听书/期刊/课程资源**](https://channels.closetg.cc/c/sharebooks4you) | [@sharebooks4you](https://t.me/sharebooks4you) | 12.6w | 🟢 活跃 | 涵盖电子书、有声书、期刊与学习课程的综合阅读频道 |
| [**Legado 开源阅读频道**](https://channels.closetg.cc/c/Legado_Channels) | [@Legado_Channels](https://t.me/Legado_Channels) | 9.3w | ⚪ 存档 | 开源阅读软件 Legado 版本更新、书源与排版主题分享 |
| [**TGeBook 电子书屋**](https://channels.closetg.cc/c/TGeBook) | [@TGeBook](https://t.me/TGeBook) | 4.9w | ⚪ 存档 | 不定时更新优质电子书、杂志与期刊读物 |
| [**电子书库｜PDF 图书联盟**](https://channels.closetg.cc/c/ebookcool) | [@ebookcool](https://t.me/ebookcool) | 4.1w | ⚪ 存档 | 分享 EPUB 与 PDF 格式的高清电子书资源 |
| [**豆瓣精选**](https://channels.closetg.cc/c/douban_read) | [@douban_read](https://t.me/douban_read) | 4.1w | ⚪ 存档 | 精选真实公允的豆瓣投稿内容，服务中文阅读与思考群体。 |
| [**历史老照片（中文）Timeless Archives**](https://channels.closetg.cc/c/Discoveryzhongwen) | [@Discoveryzhongwen](https://t.me/Discoveryzhongwen) | 4.0w | 🟢 活跃 | 通过珍贵历史老照片呈现人类社会、文化与科技发展脉络。 |
| [**小声读书**](https://channels.closetg.cc/c/weekly_books) | [@weekly_books](https://t.me/weekly_books) | 3.8w | 🟢 活跃 | 精选深度好书推荐、书摘与长文阅读笔记 |
| [**电子书图书馆**](https://channels.closetg.cc/c/epubtsg) | [@epubtsg](https://t.me/epubtsg) | 3.7w | ⚪ 存档 | 提供 epub、mobi、pdf、azw3 等多格式综合图书分享 |
| [**飛蛾書庫**](https://channels.closetg.cc/c/MothLib) | [@MothLib](https://t.me/MothLib) | 3.3w | ⚪ 存档 | 工作日更新精选人文社科电子书，周末推送精品期刊杂志。 |
| [**外滩读书会｜外刊与报告**](https://channels.closetg.cc/c/readingclubus) | [@readingclubus](https://t.me/readingclubus) | 3.2w | ⚪ 存档 | 分享经济学人、金融时报、哈佛商业评论等英文报刊 |
| [**Telegram数字图书馆**](https://channels.closetg.cc/c/TG_book_data) | [@TG_book_data](https://t.me/TG_book_data) | 3.2w | 🟢 活跃 | 汇集电子书、漫画、学习资料与学术文献的数字书库频道。 |
| [**知乎暴论**](https://channels.closetg.cc/c/mightyflame) | [@mightyflame](https://t.me/mightyflame) | 3.1w | ⚪ 存档 | 收录与存档知乎平台上具有讨论价值及易删的热门回答 |
| [**音文拾光**](https://channels.closetg.cc/c/Flymirai) | [@Flymirai](https://t.me/Flymirai) | 2.8w | 🟢 活跃 | 书友共创的精选小说试阅与舒缓音乐分享推荐频道。 |
| [**PDF 图书联盟**](https://channels.closetg.cc/c/PDFtushuguan) | [@PDFtushuguan](https://t.me/PDFtushuguan) | 2.8w | ⚪ 存档 | 持续分享精选书目与高质量 PDF 电子文档 |
| [**电子书/有声书/杂志分享**](https://channels.closetg.cc/c/EbookPDF_Library) | [@EbookPDF_Library](https://t.me/EbookPDF_Library) | 2.1w | ⚪ 存档 | 免费整理分享电子书、有声读物与期刊杂志 |
| [**计算机与部分其他种类书籍资源**](https://channels.closetg.cc/c/bookusefor2) | [@bookusefor2](https://t.me/bookusefor2) | 2.1w | ⚪ 存档 | 整理分享互联网技术及相关领域的高价值电子书籍资源。 |
| [**知乎大巴扎**](https://channels.closetg.cc/c/zhihu_bazaar) | [@zhihu_bazaar](https://t.me/zhihu_bazaar) | 2.1w | ⚪ 存档 | 归档备份知乎高赞长文与优质回答 |
| [**微信搬运工**](https://channels.closetg.cc/c/wxbyg) | [@wxbyg](https://t.me/wxbyg) | 1.9w | ⚪ 存档 | 精选搬运微信公众号优质中文文章，丰富电报阅读内容 |
| [**微博精选**](https://channels.closetg.cc/c/weibo_read) | [@weibo_read](https://t.me/weibo_read) | 1.9w | ⚪ 存档 | 筛选分享微博平台上真实、公允且具可读性的优质内容 |
| [**EnglishVault｜英语学习宝库**](https://channels.closetg.cc/c/wuwuwuEnglish) | [@wuwuwuEnglish](https://t.me/wuwuwuEnglish) | 1.9w | ⚪ 存档 | 推荐精致实用的英语阅读、听力与学习资源 |

👉 **[查看「电子书、期刊与知识学习」全部 188 个频道 →](categories/reading.md)**

---

<a id="cat-design"></a>
## 🎨 设计、摄影与高清壁纸（35）

> 高清壁纸与插画美学、摄影观察、创意灵感与 Telegram 主题

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**精选壁纸美图**](https://channels.closetg.cc/c/qing_01) | [@qing_01](https://t.me/qing_01) | 3.3w | 🟢 活跃 | 整理分享高分辨率桌面与手机风景插画壁纸 |
| [**壁纸｜Wallpaper**](https://channels.closetg.cc/c/bizhi123) | [@bizhi123](https://t.me/bizhi123) | 2.5w | ⚪ 存档 | 精选简约、自然与摄影类高清壁纸 |
| [**mini 图标整理计划**](https://channels.closetg.cc/c/Orzmini) | [@Orzmini](https://t.me/Orzmini) | 1.6w | ⚪ 存档 | 整理与制作适配效率工具及软件的高清统一风格图标 |
| [**Pixiv 高质量插画壁纸**](https://channels.closetg.cc/c/pixivshare) | [@pixivshare](https://t.me/pixivshare) | 1.5w | ⚪ 存档 | 精选 Pixiv 高画质原图插画与桌面壁纸 |
| [**那些好看的 Telegram 主题**](https://channels.closetg.cc/c/beautifultgtheme) | [@beautifultgtheme](https://t.me/beautifultgtheme) | 1.3w | ⚪ 存档 | 分享高颜值 Telegram Android / iOS / 桌面端配色主题 |
| [**高分动漫壁纸推荐**](https://channels.closetg.cc/c/acgzhenghe) | [@acgzhenghe](https://t.me/acgzhenghe) | 1.0w | ⚪ 存档 | 每张配推荐语与评分的精品 ACG 壁纸频道 |
| [**每日摄影观察**](https://channels.closetg.cc/c/cnphotog_collect) | [@cnphotog_collect](https://t.me/cnphotog_collect) | 7,056 | ⚪ 存档 | 轻松有趣的摄影作品欣赏与器材观察频道 |
| [**优秀設計分享**](https://channels.closetg.cc/c/jiaohusheji) | [@jiaohusheji](https://t.me/jiaohusheji) | 5,225 | 🟢 活跃 | 精选UI网页设计、交互设计、无障碍体验与产品工具 |
| [**笔记本：好图收藏与整理：壁纸**](https://channels.closetg.cc/c/linyunbook2) | [@linyunbook2](https://t.me/linyunbook2) | 4,683 | ⚪ 存档 | 整理并持续更新高清精选桌面与手机壁纸图片收藏 |
| [**Yiove Theme｜TG 主题美化**](https://channels.closetg.cc/c/YioveTheme) | [@YioveTheme](https://t.me/YioveTheme) | 4,599 | 🟢 活跃 | 精选电脑端与手机端 Telegram 界面美化皮肤 |
| [**治愈 / 美图 / 艺术**](https://channels.closetg.cc/c/today_art) | [@today_art](https://t.me/today_art) | 4,413 | ⚪ 存档 | 分享治愈系艺术作品、插画美学与精选摄影图片 |
| [**审美TV**](https://channels.closetg.cc/c/AestheticcTV) | [@AestheticcTV](https://t.me/AestheticcTV) | 4,398 | 🟢 活跃 | 专注于视觉审美鉴赏与理性思辨的艺术设计交流频道 |
| [**最美壁纸 » 每天一张精选壁纸**](https://channels.closetg.cc/c/zuimeibizhi) | [@zuimeibizhi](https://t.me/zuimeibizhi) | 4,110 | ⚪ 存档 | 每日自动推送一张精选高清风景与视觉设计壁纸 |
| [**瘦瘦的绘画世界**](https://channels.closetg.cc/c/drawing1024) | [@drawing1024](https://t.me/drawing1024) | 3,633 | ⚪ 存档 | 分享原创素描写生、水彩、插画与彩铅手绘作品 |
| [**必应壁纸**](https://channels.closetg.cc/c/bingdaily) | [@bingdaily](https://t.me/bingdaily) | 2,928 | ⚪ 存档 | 每日自动推送微软必应精选高清壁纸 |
| [**南国微雪｜视觉与摄影**](https://channels.closetg.cc/c/TinySnow4Yi) | [@TinySnow4Yi](https://t.me/TinySnow4Yi) | 2,772 | 🟢 活跃 | 记录美好瞬间的高质量摄影与视觉美学频道 |
| [**Free Telegram Aesthetic Theme**](https://channels.closetg.cc/c/aestheticthemefortlg) | [@aestheticthemefortlg](https://t.me/aestheticthemefortlg) | 2,675 | ⚪ 存档 | 免费原创 Telegram 极简美学界面主题分享频道 |
| [**Qure News**](https://channels.closetg.cc/c/QureIconSet) | [@QureIconSet](https://t.me/QureIconSet) | 2,512 | ⚪ 存档 | 开源网络规则工具图标套件 Qure 更新发布频道 |
| [**Useless Ideas｜清晨灵感库**](https://channels.closetg.cc/c/uselessideas) | [@uselessideas](https://t.me/uselessideas) | 1,864 | 🟢 活跃 | 灵感买家俱乐部旗下每日创意与产品灵感推送 |
| [**Popular Design Articles流行设计文章资源**](https://channels.closetg.cc/c/designtaalk) | [@designtaalk](https://t.me/designtaalk) | 1,669 | ⚪ 存档 | 精选分享海外优秀设计文章、灵感案例与学习资源 |

👉 **[查看「设计、摄影与高清壁纸」全部 35 个频道 →](categories/design.md)**

---

<a id="cat-media"></a>
## 🎬 影视、纪录片与网盘精选（102）

> 4K 蓝光影视、高清纪录片、字幕库与主流网盘资源分享

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**阿里/夸克/百度网盘 4K 影视**](https://channels.closetg.cc/c/Aliyun_4K_Movies) | [@Aliyun_4K_Movies](https://t.me/Aliyun_4K_Movies) | 22.2w | 🟢 活跃 | 专注 4K 画质电影、剧集、纪录片与动画网盘资源 |
| [**阿里云盘发布频道**](https://channels.closetg.cc/c/shareAliyun) | [@shareAliyun](https://t.me/shareAliyun) | 20.5w | 🟢 活跃 | 大型中文阿里云盘精选影视与学习资源分享频道 |
| [**夸克云盘影视资源**](https://channels.closetg.cc/c/Quark_Movies) | [@Quark_Movies](https://t.me/Quark_Movies) | 10.5w | 🟢 活跃 | 每日整理高分电影、剧集与纪录片夸克网盘链接 |
| [**4K 影视屋｜蓝光无损电影**](https://channels.closetg.cc/c/dianying4K) | [@dianying4K](https://t.me/dianying4K) | 8.9w | 🟢 活跃 | 分享高码率 4K 蓝光原盘与无损电影资源 |
| [**电影资源频道(4K、REMUXE/原盘)**](https://channels.closetg.cc/c/jnjy_5) | [@jnjy_5](https://t.me/jnjy_5) | 5.2w | 🟢 活跃 | 专注分享国内外高画质电影，以4K与蓝光原盘资源为主。 |
| [**阿里云盘资源**](https://channels.closetg.cc/c/zaihuayun) | [@zaihuayun](https://t.me/zaihuayun) | 4.5w | ⚪ 存档 | 规范运营的阿里云盘影视与数字资源分享频道，拒绝广告。 |
| [**TVBox 影视接口**](https://channels.closetg.cc/c/TVbox888) | [@TVbox888](https://t.me/TVbox888) | 3.3w | ⚪ 存档 | 电视端开源播放器 TVBox 配置与播放源分享 |
| [**Youxiu 影视推介**](https://channels.closetg.cc/c/youxiu_movie) | [@youxiu_movie](https://t.me/youxiu_movie) | 3.2w | 🟢 活跃 | 持续更新国内外热门新片速递、经典电影与优质剧集推介。 |
| [**电影爱好者**](https://channels.closetg.cc/c/MovieAnywhere) | [@MovieAnywhere](https://t.me/MovieAnywhere) | 3.1w | ⚪ 存档 | 影迷向高分冷门与热门电影推荐及资讯 |
| [**Emby影视资源发布**](https://channels.closetg.cc/c/Plus_Movie_Best) | [@Plus_Movie_Best](https://t.me/Plus_Movie_Best) | 3.0w | ⚪ 存档 | 普拉斯影业Emby媒体库更新通知与影视资源发布频道。 |
| [**电视剧频道**](https://channels.closetg.cc/c/dsju123) | [@dsju123](https://t.me/dsju123) | 2.9w | 🟢 活跃 | 同步更新最新热门电视剧集，支持电报端便捷在线观看。 |
| [**阿里云盘影视大全**](https://channels.closetg.cc/c/aliyunys) | [@aliyunys](https://t.me/aliyunys) | 2.5w | ⚪ 存档 | 每日持续更新的阿里云盘高清电影与热门剧集资源合集。 |
| [**Alist 网盘资源频道**](https://channels.closetg.cc/c/alistshare) | [@alistshare](https://t.me/alistshare) | 2.3w | 🟢 活跃 | 收集整理公开 Alist 与各类实用网盘站点 |
| [**纪录片资源频道**](https://channels.closetg.cc/c/xvth5) | [@xvth5](https://t.me/xvth5) | 2.2w | ⚪ 存档 | 精选 4K / 1080P HDR 高清稀缺纪录片资源 |
| [**夸克百度UC迅雷网盘资源分享**](https://channels.closetg.cc/c/ucquark) | [@ucquark](https://t.me/ucquark) | 2.1w | ⚪ 存档 | 夸克、百度、UC与迅雷网盘同步更新的热门影视资源频道。 |
| [**海外影视资源频道(夸克、阿里、百度)**](https://channels.closetg.cc/c/Netdisk_Movies) | [@Netdisk_Movies](https://t.me/Netdisk_Movies) | 2.1w | ⚪ 存档 | 专注分享海外电影与剧集的阿里云盘、夸克及百度网盘资源。 |
| [**纪录片爱好者**](https://channels.closetg.cc/c/jlpahz) | [@jlpahz](https://t.me/jlpahz) | 1.9w | ⚪ 存档 | 分享 BBC、国家地理、Discovery、NHK 等高分纪录片 |
| [**4K高清中国影视/电视剧 国漫**](https://channels.closetg.cc/c/China_DramaDonghua) | [@China_DramaDonghua](https://t.me/China_DramaDonghua) | 1.8w | 🟢 活跃 | 每日更新国产电影、热播电视剧与国产动画的4K高清资源。 |
| [**hayami's blog｜影像与人文**](https://channels.closetg.cc/c/hayami_kiraa) | [@hayami_kiraa](https://t.me/hayami_kiraa) | 1.7w | ⚪ 存档 | 关注电影、纪录片、书籍与城市人文观察的独立博客 |
| [**影视资源联盟**](https://channels.closetg.cc/c/yszylm) | [@yszylm](https://t.me/yszylm) | 1.7w | ⚪ 存档 | 专注发布口碑高分剧集与精选电影影视资源的更新频道。 |

👉 **[查看「影视、纪录片与网盘精选」全部 102 个频道 →](categories/media.md)**

---

<a id="cat-gaming"></a>
## 🎮 游戏资讯与主机限免（49）

> Steam / Epic 喜加一折扣、Switch / PlayStation 主机动态

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**Genshin Leakflow**](https://channels.closetg.cc/c/GenshinLeakflow) | [@GenshinLeakflow](https://t.me/GenshinLeakflow) | 3.4w | 🟢 活跃 | 原神游戏版本前瞻与测试服情报资讯社区频道 |
| [**免费资源｜Steam 限免情报**](https://channels.closetg.cc/c/freeresource) | [@freeresource](https://t.me/freeresource) | 3.1w | ⚪ 存档 | 及时推送 Steam 等平台限时免费领取游戏情报 |
| [**Steam 快讯**](https://channels.closetg.cc/c/steamsteam) | [@steamsteam](https://t.me/steamsteam) | 1.7w | 🟢 活跃 | 追踪 Steam、Epic 等 PC 游戏平台大促与限免动态 |
| [**你有一个打折需要了解**](https://channels.closetg.cc/c/SteamNy) | [@SteamNy](https://t.me/SteamNy) | 1.6w | 🟢 活跃 | 每日整理 Steam 史低特惠与值得入手的游戏折扣 |
| [**神魔之塔**](https://channels.closetg.cc/c/tos_tg) | [@tos_tg](https://t.me/tos_tg) | 1.3w | ⚪ 存档 | 手游《神魔之塔》官方频道，发布版本资讯与玩家活动 |
| [**瞎玩菌｜PC 与主机游戏**](https://channels.closetg.cc/c/blindgamer) | [@blindgamer](https://t.me/blindgamer) | 1.1w | 🟢 活跃 | 聚焦 PC 与主机游戏见闻、评测趣图与玩家资讯 |
| [**Genshin Null**](https://channels.closetg.cc/c/GenshinNull) | [@GenshinNull](https://t.me/GenshinNull) | 7,531 | ⚪ 存档 | 原神游戏社区资讯与版本动态更新双语信息频道 |
| [**NS 新闻转报｜Nintendo Switch**](https://channels.closetg.cc/c/SwitchNewCN) | [@SwitchNewCN](https://t.me/SwitchNewCN) | 7,512 | ⚪ 存档 | 任天堂 Switch 中文游戏新闻、港服资讯与网络状态 |
| [**gledos Lia green 的微型博客**](https://channels.closetg.cc/c/gledos_microblogging) | [@gledos_microblogging](https://t.me/gledos_microblogging) | 6,212 | 🟢 活跃 | 聚焦游戏文化、网络审查观察与科普杂谈的原创微博客 |
| [**追尾游戏热点**](https://channels.closetg.cc/c/SteamNyHot) | [@SteamNyHot](https://t.me/SteamNyHot) | 4,290 | 🟢 活跃 | 分享Steam与主机游戏热点资讯、史低折扣与游玩推荐 |
| [**Ingress 中文**](https://channels.closetg.cc/c/IngressChinese) | [@IngressChinese](https://t.me/IngressChinese) | 3,717 | ⚪ 存档 | AR 实景游戏 Ingress 中文资讯与活动通知 |
| [**音游沙雕频道**](https://channels.closetg.cc/c/yingyoushadiao) | [@yingyoushadiao](https://t.me/yingyoushadiao) | 3,485 | 🟢 活跃 | 音乐游戏玩家社区梗图、资讯与日常分享 |
| [**PlayStation 新闻转发**](https://channels.closetg.cc/c/PlayStationNewssss) | [@PlayStationNewssss](https://t.me/PlayStationNewssss) | 3,120 | 🟢 活跃 | 同步 PlayStation 主机游戏资讯、会免与发售动态 |
| [**PokemonTaiwanGo資訊區**](https://channels.closetg.cc/c/TWPMGO) | [@TWPMGO](https://t.me/TWPMGO) | 2,913 | ⚪ 存档 | 宝可梦玩家资讯频道，汇总团体战、社群日与对战攻略 |
| [**真·Pad 24小時谷附屬頻道**](https://channels.closetg.cc/c/padhk_channel) | [@padhk_channel](https://t.me/padhk_channel) | 2,290 | 🟢 活跃 | 香港智龙迷城玩家社区附属频道，分享游戏攻略与资讯。 |
| [**Epic 每周免费游戏提醒**](https://channels.closetg.cc/c/WeeklyFreeEpicGames) | [@WeeklyFreeEpicGames](https://t.me/WeeklyFreeEpicGames) | 2,173 | 🟢 活跃 | 每周准时提醒领取 Epic Games 免费喜加一游戏 |
| [**[Channel] 雀魂研究院**](https://channels.closetg.cc/c/Mahjong_Soul) | [@Mahjong_Soul](https://t.me/Mahjong_Soul) | 2,116 | ⚪ 存档 | 雀魂麻将与一番街玩家研究频道，分享牌理攻略与资讯 |
| [**游戏 Bot 通知频道**](https://channels.closetg.cc/c/GameBot_Channel) | [@GameBot_Channel](https://t.me/GameBot_Channel) | 1,973 | ⚪ 存档 | 电报五子棋与象棋小游戏机器人官方更新及维护通知频道 |
| [**PC游戏资讯&喜加一**](https://channels.closetg.cc/c/SteamEpicUplay) | [@SteamEpicUplay](https://t.me/SteamEpicUplay) | 1,859 | ⚪ 存档 | 分享电脑单机与联机游戏资讯，及时推送各大平台限免信息 |
| [**543 Ingress Taiwan**](https://channels.closetg.cc/c/ingressTaiwan543) | [@ingressTaiwan543](https://t.me/ingressTaiwan543) | 1,780 | 🟢 活跃 | 台湾实境手游玩家社区推播频道，分享阵营故事与活动资讯 |

👉 **[查看「游戏资讯与主机限免」全部 49 个频道 →](categories/gaming.md)**

---

<a id="cat-acg"></a>
## ✨ 动漫、二次元与无损音乐（52）

> 高画质动画、轻小说与插画、无损音乐与古典乐鉴赏

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**NEP.Anime / 动画仓库**](https://channels.closetg.cc/c/AnimeNep) | [@AnimeNep](https://t.me/AnimeNep) | 17.0w | 🟢 活跃 | 自动抓取并发布简繁日新番原档，支持电报内直接播放。 |
| [**Galgame 频道**](https://channels.closetg.cc/c/Galgamer_channel) | [@Galgamer_channel](https://t.me/Galgamer_channel) | 5.4w | ⚪ 存档 | 视觉小说与 Galgame 业界资讯、评测及汉化动态 |
| [**无损音乐分享频道**](https://channels.closetg.cc/c/D_wusun) | [@D_wusun](https://t.me/D_wusun) | 3.6w | 🟢 活跃 | 每日更新国内外经典与流行无损音质音乐 |
| [**Lemaned 轻小说书屋**](https://channels.closetg.cc/c/Lemaned1314) | [@Lemaned1314](https://t.me/Lemaned1314) | 2.2w | 🟢 活跃 | 整理分享日系与中文高口碑轻小说电子书 |
| [**動漫花園/新番推送**](https://channels.closetg.cc/c/dmhy_org) | [@dmhy_org](https://t.me/dmhy_org) | 2.2w | 🟢 活跃 | 实时推送动漫花园新番动画与字幕组最新更新动态 |
| [**爷青回动画分享**](https://channels.closetg.cc/c/yeqingjie_GJG666) | [@yeqingjie_GJG666](https://t.me/yeqingjie_GJG666) | 2.1w | ⚪ 存档 | 重温经典童年与高分怀旧动画作品 |
| [**高画质动漫分享 Anime Share**](https://channels.closetg.cc/c/YXHMd) | [@YXHMd](https://t.me/YXHMd) | 2.1w | 🟢 活跃 | 分享高质量 BDrip 高画质动画资源 |
| [**椒盐音乐更新公告**](https://channels.closetg.cc/c/saltplayerupdate) | [@saltplayerupdate](https://t.me/saltplayerupdate) | 1.7w | ⚪ 存档 | 口碑本地音乐播放器「椒盐音乐」官方更新与动态 |
| [**无损音乐｜LosslessMusic**](https://channels.closetg.cc/c/SuperLosslessMusic) | [@SuperLosslessMusic](https://t.me/SuperLosslessMusic) | 1.6w | ⚪ 存档 | 专注收集鉴赏 FLAC 等格式高音质无损音乐 |
| [**每日东方同人插画推荐**](https://channels.closetg.cc/c/DailyTouhouDoujinPic) | [@DailyTouhouDoujinPic](https://t.me/DailyTouhouDoujinPic) | 1.3w | 🟢 活跃 | 每日精选高质量东方 Project 同人插画作品 |
| [**Mikan番剧**](https://channels.closetg.cc/c/mikanbangumi) | [@mikanbangumi](https://t.me/mikanbangumi) | 1.3w | ⚪ 存档 | 每日同步1080P硬字幕日番与国漫，支持电报内置直看。 |
| [**Capoo Stickers**](https://channels.closetg.cc/c/Capoo_Stickers) | [@Capoo_Stickers](https://t.me/Capoo_Stickers) | 1.2w | ⚪ 存档 | 猫猫虫咖波高质量 Telegram 表情贴纸粉丝分享频道 |
| [**轻小说之家**](https://channels.closetg.cc/c/qingxiaoshuo) | [@qingxiaoshuo](https://t.me/qingxiaoshuo) | 1.0w | ⚪ 存档 | 不定期分享精选优质日系轻小说资源的中文频道 |
| [**无损音乐收藏**](https://channels.closetg.cc/c/flac_file) | [@flac_file](https://t.me/flac_file) | 8,136 | ⚪ 存档 | 不定时更新华语与欧美经典无损音乐专辑 |
| [**Miku Art**](https://channels.closetg.cc/c/MikuArt) | [@MikuArt](https://t.me/MikuArt) | 6,843 | ⚪ 存档 | 精选 Pixiv 与推特二次元及初音未来插画频道 |
| [**未响 FutureEcho｜无损音乐**](https://channels.closetg.cc/c/FutureEcho_Notice) | [@FutureEcho_Notice](https://t.me/FutureEcho_Notice) | 6,671 | ⚪ 存档 | 无损音乐点播与曲库更新官方公告频道 |
| [**夸克网盘动漫资源**](https://channels.closetg.cc/c/kuakedongman) | [@kuakedongman](https://t.me/kuakedongman) | 6,002 | ⚪ 存档 | 分享各类动画剧集与动漫电影的夸克网盘高清资源 |
| [**点歌的人**](https://channels.closetg.cc/c/diange_music) | [@diange_music](https://t.me/diange_music) | 5,460 | ⚪ 存档 | 专注分享无损品质音乐与日常宝藏歌单推荐 |
| [**Sweet Channel**](https://channels.closetg.cc/c/SweetSub) | [@SweetSub](https://t.me/SweetSub) | 5,345 | 🟢 活跃 | 中文动漫字幕组 SweetSub 官方作品通告与字幕发布 |
| [**XV520 免费音乐频道**](https://channels.closetg.cc/c/XV520) | [@XV520](https://t.me/XV520) | 4,859 | ⚪ 存档 | 分享高品质与无损音乐下载及实用听歌软件 |

👉 **[查看「动漫、二次元与无损音乐」全部 52 个频道 →](categories/acg.md)**

---

<a id="cat-lifestyle"></a>
## 🧭 远程工作、生活与实用（117）

> 远程工作岗位、RSS 聚合生态、旅行科普、治愈萌宠与群管工具

| 频道 | Username | 订阅 | 状态 | 简介 |
| :--- | :--- | ---: | :---: | :--- |
| [**合租通知｜流媒体合租**](https://channels.closetg.cc/c/hezu2) | [@hezu2](https://t.me/hezu2) | 10.5w | 🟢 活跃 | Netflix / YouTube / Spotify 等正版流媒体合租信息 |
| [**香港公務員資訊頻道 / CSRADAR**](https://channels.closetg.cc/c/csradar) | [@csradar](https://t.me/csradar) | 3.9w | 🟢 活跃 | 即时推送香港公务员最新招聘公告与截止日期提醒 |
| [**LIHAI 分享｜好物与资源**](https://channels.closetg.cc/c/lihaiba) | [@lihaiba](https://t.me/lihaiba) | 3.9w | 🟢 活跃 | 精选实用数字好物、优惠线报与收藏资源 |
| [**Non JUPAS Offer**](https://channels.closetg.cc/c/nonjupasspreadsheet) | [@nonjupasspreadsheet](https://t.me/nonjupasspreadsheet) | 3.5w | 🟢 活跃 | 汇总香港副学位升读资助大学的录取资讯与数据分享 |
| [**小红书一瞥**](https://channels.closetg.cc/c/xhsyp) | [@xhsyp](https://t.me/xhsyp) | 3.1w | ⚪ 存档 | 精选分享小红书平台高赞图文内容并附带出处与原文链接 |
| [**nmBot 群管机器人官方**](https://channels.closetg.cc/c/nmbotchannel) | [@nmbotchannel](https://t.me/nmbotchannel) | 3.1w | ⚪ 存档 | 知名中文 Telegram 群组管理机器人 nmBot 官方更新 |
| [**如何与沙雕相处**](https://channels.closetg.cc/c/ruheyushadiaoxiangchu) | [@ruheyushadiaoxiangchu](https://t.me/ruheyushadiaoxiangchu) | 3.0w | 🟢 活跃 | 收集与分享互联网幽默段子、沙雕趣图与日常开心一刻。 |
| [**Non JUPAS 資訊頻道**](https://channels.closetg.cc/c/nonjupas_channel) | [@nonjupas_channel](https://t.me/nonjupas_channel) | 2.6w | 🟢 活跃 | 提供香港非联招升学报名须知、录取动态与重要升学资讯。 |
| [**上班划水之无聊图**](https://channels.closetg.cc/c/goworkbitch) | [@goworkbitch](https://t.me/goworkbitch) | 2.5w | 🟢 活跃 | 每日精选轻松搞笑的网络趣味图片，适合工作间隙放松。 |
| [**MET WARN 天氣預警**](https://channels.closetg.cc/c/metwarn) | [@metwarn](https://t.me/metwarn) | 2.4w | ⚪ 存档 | 香港专业民间气象团队运营，提供及时准确的天气预警信息。 |
| [**远程工作者｜国内远程岗位**](https://channels.closetg.cc/c/remote_cn) | [@remote_cn](https://t.me/remote_cn) | 2.4w | 🟢 活跃 | 分享国内远程工作机会、求职经验与团队实践 |
| [**某科学的一个频道**](https://channels.closetg.cc/c/titan_pain) | [@titan_pain](https://t.me/titan_pain) | 2.1w | 🟢 活跃 | 由多位编辑共同维护，转发分享互联网上各类有趣见闻。 |
| [**表情包广场 / 贴纸包广场**](https://channels.closetg.cc/c/kysticker) | [@kysticker](https://t.me/kysticker) | 2.0w | 🟢 活跃 | 精选分享各类有趣的高品质贴纸与日常表情包资源 |
| [**每日无数猫**](https://channels.closetg.cc/c/miaowu) | [@miaowu](https://t.me/miaowu) | 2.0w | 🟢 活跃 | 治愈系云吸猫频道，每日精选网友投稿猫咪照片 |
| [**拾趣｜有趣有用的事**](https://channels.closetg.cc/c/peekfun) | [@peekfun](https://t.me/peekfun) | 1.5w | ⚪ 存档 | 分享互联网上有意思的小发现与实用生活好物 |
| [**江湖中文包官方发布**](https://channels.closetg.cc/c/xiake) | [@xiake](https://t.me/xiake) | 1.3w | ⚪ 存档 | 维护发布完整度 90%+ 的 Telegram 简体/繁体语言包 |
| [**心灵魔法站**](https://channels.closetg.cc/c/personal_hub) | [@personal_hub](https://t.me/personal_hub) | 1.2w | 🟢 活跃 | 分享实用软件、优质网站与生活随想的个人精选频道 |
| [**中年人生存报告**](https://channels.closetg.cc/c/dogdairy) | [@dogdairy](https://t.me/dogdairy) | 1.1w | 🟢 活跃 | 关注职场、创业、失业与中年生活经验的交流分享 |
| [**Tutor Circle 尋補**](https://channels.closetg.cc/c/tutorcircle) | [@tutorcircle](https://t.me/tutorcircle) | 1.1w | ⚪ 存档 | 香港与澳门地区私人补习个案发布及教学配对资讯频道 |
| [**有用经验计划**](https://channels.closetg.cc/c/HowLab) | [@HowLab](https://t.me/HowLab) | 9,920 | ⚪ 存档 | 分享实用生活与工作经验、打破信息壁垒的干货频道 |

👉 **[查看「远程工作、生活与实用」全部 117 个频道 →](categories/lifestyle.md)**

---

## 📮 收录标准与推荐

- **收录原则**：只收公开、内容干净、有持续信息增量的中文频道；拒绝色情、赌博、灰产、引流广告与搬运垃圾号。
- **推荐新频道 / 反馈失效**：欢迎 [提交 Issue](../../issues/new?template=submit-channel.md)，核验通过后并入白名单。
- **网页版静态目录**：[ardour11121231.github.io/awesome-telegram-channels](https://ardour11121231.github.io/awesome-telegram-channels/)

## 🏅 已收录频道徽章

如果你的频道已被收录，欢迎在网站、博客或 GitHub README 中挂上徽章：

```markdown
[![Featured in Awesome Telegram Channels](https://img.shields.io/badge/Featured_in-Awesome_Telegram_Channels-26A5E4?logo=telegram&logoColor=white)](https://github.com/ardour11121231/awesome-telegram-channels)
```

## 📄 License

本仓库文档与目录清单采用 [CC BY-NC-SA 4.0](LICENSE) 协议发布。
