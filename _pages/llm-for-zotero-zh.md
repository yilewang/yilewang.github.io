---
layout: docs
title: "llm-for-zotero：面向 Zotero 文库的研究 Agent 系统"
permalink: /llm-for-zotero/manual/zh/
author_profile: false
lang: zh
lang_alt: /llm-for-zotero/manual/
---

<h1 id="overview">llm-for-zotero：面向 Zotero 文库的研究 Agent 系统</h1>

<div class="rtd-badges">
  <a href="https://www.zotero.org"><img src="https://img.shields.io/badge/Zotero-Supported-green?style=flat-square&logo=zotero&logoColor=CC2936" alt="支持 Zotero"></a>
  <a href="https://github.com/windingwind/zotero-plugin-template"><img src="https://img.shields.io/badge/Using-Zotero%20Plugin%20Template-blue?style=flat-square&logo=github" alt="Using Zotero Plugin Template"></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL_v3-blue.svg?style=flat-square" alt="AGPL v3"></a>
  <a href="https://github.com/yilewang/llm-for-zotero/releases"><img src="https://img.shields.io/github/v/release/yilewang/llm-for-zotero?style=flat-square" alt="最新版本"></a>
  <a href="https://github.com/yilewang/llm-for-zotero/stargazers"><img src="https://img.shields.io/github/stars/yilewang/llm-for-zotero?style=flat-square" alt="GitHub Stars"></a>
  <a href="https://github.com/yilewang/llm-for-zotero/releases"><img src="https://img.shields.io/github/downloads/yilewang/llm-for-zotero/total?style=flat-square" alt="GitHub Downloads"></a>
  <a href="https://buymeacoffee.com/yat.lok"><img src="https://img.shields.io/badge/Support-Buy%20Me%20A%20Coffee-FF813F?style=flat-square&logo=buy-me-a-coffee&logoColor=white" alt="Buy Me A Coffee"></a>
  <a href="https://yilewang.github.io"><img src="https://img.shields.io/badge/网站-yilewang.github.io-informational?style=flat-square&logo=github" alt="个人网站"></a>
</div>

<p style="margin: 4px 0 20px; font-size: 0.9em;">📖 <a href="/llm-for-zotero/manual/"><strong>English Documentation</strong></a></p>

<p style="text-align:center;">
  <img src="/images/llm-for-zotero/label.png" alt="LLM for Zotero logo: a brain icon merged with the Zotero shield" style="max-width:512px; display:block; margin:0 auto;">
</p>

**llm-for-zotero** 将大型语言模型带入 Zotero 阅读器，让您无需离开文库即可提问、总结论文、解读图表、比较文献并保存笔记。它支持常规 API 服务商、本地 OpenAI 兼容模型、WebChat、Codex App Server、Claude Code 和 Antigravity。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/demo.png" alt="llm-for-zotero 侧栏在 Zotero PDF 阅读器中的截图" width="1600" height="1200" loading="lazy" decoding="async">
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/overview.jpg" alt="llm-for-zotero 助手在 Zotero 中的第二张截图" width="1600" height="1144" loading="lazy" decoding="async">
</figure>

<div class="rtd-feature-grid">
  <a class="rtd-feature-card" href="#带引用跳转的有据答案">
    <strong>与论文对话</strong>
    <p>就任意打开的 PDF 提问，回答基于论文内容并附带可点击的引用跳转。</p>
  </a>
  <a class="rtd-feature-card" href="#支持的服务商与协议">
    <strong>多模型支持</strong>
    <p>OpenAI、Anthropic、Google Gemini、DeepSeek、Moonshot、本地 OpenAI 兼容模型等。</p>
  </a>
  <a class="rtd-feature-card" href="#webchat-配置chatgpt-网页同步">
    <strong>WebChat</strong>
    <p>不想配置 API 密钥时，可通过 Sync for Zotero 浏览器扩展使用 ChatGPT、DeepSeek 或 Google Gemini 网页端。</p>
  </a>
  <a class="rtd-feature-card" href="#agent-模式beta">
    <strong>Agent 模式</strong>
    <p>读取、搜索并整理您的文库；修改任何内容之前都会先请您批准。</p>
  </a>
  <a class="rtd-feature-card" href="#任务进度与来源">
    <strong>任务进度与来源</strong>
    <p>查看每个回答使用了哪些论文、段落和网页，并跳到引用它们的句子。</p>
  </a>
  <a class="rtd-feature-card" href="#通用网页搜索">
    <strong>通用网页搜索</strong>
    <p>检索最新公开信息、读取来源页面，并将网页证据与 Zotero 文库中的论文结合起来。</p>
  </a>
  <a class="rtd-feature-card" href="#mineru-pdf-解析">
    <strong>MinerU PDF 解析</strong>
    <p>可使用云端 MinerU 或本地 mineru-api 服务，进行高保真 PDF 解析，保留表格、公式、图表和复杂版式。</p>
  </a>
  <a class="rtd-feature-card" href="#精准图像提取">
    <strong>精准图像提取</strong>
    <p>提问某张图时，Agent 会直接从原始 PDF 裁出该图——清晰、准确，并可直接嵌入笔记。</p>
  </a>
  <a class="rtd-feature-card" href="#独立窗口模式">
    <strong>独立窗口模式</strong>
    <p>全尺寸聊天窗口，提供分组的对话列表，以及用于侧聊、历史对话和任务进度的侧边面板。</p>
  </a>
  <a class="rtd-feature-card" href="#文件笔记">
    <strong>文件笔记</strong>
    <p>将研究笔记保存为 Markdown 文件，可写入 Obsidian、Logseq 或任意本地笔记目录，并保留元数据、引用和图表。</p>
  </a>
  <a class="rtd-feature-card" href="#skills-技能系统">
    <strong>可自定义技能</strong>
    <p>8 个内置技能引导 Agent 针对常见任务采用合适工作流，支持通过 Markdown 文件创建自定义技能。</p>
  </a>
  <a class="rtd-feature-card" href="#codex-配置chatgpt-plus-订阅用户">
    <strong>Codex 与 Claude Code</strong>
    <p>通过本地 app-server 使用 Codex，或运行实验性的 Claude Code 对话。插件会自动为您启动 Claude Code 桥接服务。</p>
  </a>
  <a class="rtd-feature-card" href="#记忆">
    <strong>记忆</strong>
    <p>每个运行时在每次对话开始时，都会读取同一份关于您本人、您的指令和您的文库的说明。</p>
  </a>
  <a class="rtd-feature-card" href="#在笔记中写作">
    <strong>在笔记中写作</strong>
    <p>在 Zotero 笔记中选中文字即可改写、扩写或校对，并以逐词差异的形式查看修改。</p>
  </a>
  <a class="rtd-feature-card" href="#mcp-服务器">
    <strong>Zotero MCP</strong>
    <p>通过插件的本地 MCP 服务器，把 Cursor 等其他 AI 应用连接到您的文库。</p>
  </a>
</div>

---

## 最新更新

下面是最新版本的更新内容，取自 GitHub 发布说明（仅提供英文）。
所有早期版本请参阅 [GitHub 发布页](https://github.com/yilewang/llm-for-zotero/releases)。

{% include llm-for-zotero-latest-release.html lang="zh" %}

感谢 [@jianghao-zhang](https://github.com/jianghao-zhang) 和 [@boltma](https://github.com/boltma) 对 Codex App Server、Claude Code 和文件上传工作流的重要贡献。

---

## 演示视频

观看如何在文库对话中使用 llm-for-zotero Agent 进行文献综述。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video controls playsinline preload="metadata" width="1600" height="1524" aria-label="演示：在文库对话中进行文献综述" src="https://github.com/user-attachments/assets/c3c80e9c-a8cd-487f-9b1c-49ff717f514c">
    您的浏览器不支持内嵌视频。
    <a href="https://github.com/user-attachments/assets/c3c80e9c-a8cd-487f-9b1c-49ff717f514c">直接观看演示视频。</a>
  </video>
  <figcaption>如果视频无法在此播放，请<a href="https://github.com/user-attachments/assets/c3c80e9c-a8cd-487f-9b1c-49ff717f514c">直接打开演示视频</a>。</figcaption>
</figure>

## 快速开始

1. 从 [Releases 页面](https://github.com/yilewang/llm-for-zotero/releases)下载最新 `.xpi` 文件。
2. 在 Zotero 中打开 `工具` &rarr; `插件` &rarr; 齿轮图标 &rarr; **从文件安装插件**，选择该 `.xpi` 文件。
3. 重启 Zotero。
4. 打开 `首选项` &rarr; `llm-for-zotero`，选择服务商，填写基础 URL、密钥和模型，然后点击**测试连接**。
5. 在 Zotero 中打开一篇 PDF，点击右侧工具栏的 LLM Assistant 图标。

如果您不想使用服务商 API 密钥，可以从 [WebChat](#webchat-配置chatgpt-网页同步) 开始，或通过 [Codex App Server](#codex-配置chatgpt-plus-订阅用户)、[Claude Code](#claude-code-配置实验性) 或 [Antigravity](#antigravity-配置google-订阅用户) 使用您已有的订阅。

## 环境要求

- Zotero
- 一种模型后端：服务商 API 密钥、本地 OpenAI 兼容模型、WebChat、Codex App Server、Claude Code 或 Antigravity。
- WebChat 模式需要 Chromium 内核浏览器。
- 通过 npm 安装 Codex CLI 和使用 Claude Code 模式需要 Node.js 18+。macOS Codex cask 不需要单独安装 Node.js。
- 使用 Antigravity 模式需要已安装并登录的 Antigravity CLI（`agy`）。
- 在 Agent 模式中使用通用网页搜索时：需要 Tavily 密钥、官方 DeepSeek 模型配置，或使用无需密钥的 AnySearch。
- 如果启用 MinerU 解析，建议使用个人 MinerU API 密钥或本地 `mineru-api` 服务。

## 选择配置方式

| 目标 | 推荐路径 | 是否需要 API 密钥 |
|---|---|---|
| 使用 OpenAI、Gemini、DeepSeek、Moonshot 或其他服务商 | 在 Zotero 首选项中配置 API 服务商 | 是 |
| 使用本地模型 | 连接任意 OpenAI 兼容的本地 HTTP API | 通常不需要 |
| 在浏览器中使用 ChatGPT、DeepSeek 或 Google Gemini | 通过 Sync for Zotero 扩展使用 [WebChat](#webchat-配置chatgpt-网页同步) | 不需要服务商 API 密钥 |
| ChatGPT Plus 用户使用 Codex 模型 | [Codex App Server](#codex-配置chatgpt-plus-订阅用户) | 不需要单独 API 密钥 |
| 在 Zotero 内使用 Claude Code | [Claude Code 桥接服务](#claude-code-配置实验性) | 需要 Claude Code 认证 |
| 使用 Google 账号或 Google 学生计划 | [Antigravity](#antigravity-配置google-订阅用户) | 需要 `agy` 登录 |
| 检索最新公开网页信息 | 在 Agent 模式中使用 [通用网页搜索](#通用网页搜索)，搭配 Tavily、AnySearch 或 DeepSeek | Tavily 密钥、DeepSeek 密钥；AnySearch 无需密钥 |
| 提升表格、公式和图表的 PDF 提取质量 | [MinerU PDF 解析](#mineru-pdf-解析) | 建议使用个人 MinerU 密钥 |

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/webchat-gemini-provider.png" alt="AI Providers 设置页面显示 API、Codex CLI 和浏览器扩展接入路径，包括支持 DeepSeek、ChatGPT 和 Google Gemini 的 WebChat" width="1468" height="1192" loading="lazy">
  <figcaption>请根据您的账号选择接入方式：服务商 API 使用 API Key，Codex Direct 使用 Codex CLI，WebChat 使用浏览器扩展。WebChat 服务商无需服务商 API 密钥，即可使用 DeepSeek、ChatGPT 和 Google Gemini。</figcaption>
</figure>

---

## 安装

1. **下载最新的 `.xpi` 安装包**
   前往 [Releases 页面](https://github.com/yilewang/llm-for-zotero/releases) 下载最新的 `.xpi` 文件。

2. **在 Zotero 中安装插件**
   打开 Zotero &rarr; `工具` &rarr; `插件` &rarr; 点击齿轮图标 &rarr; **从文件安装插件** &rarr; 选择 `.xpi` 文件。

3. **重启 Zotero**
   重启 Zotero 完成安装。插件会在每次启动时自动检查更新。

<div class="rtd-tip">
  <div class="rtd-admonition-title">提示</div>
  llm-for-zotero 支持 Zotero。
</div>

---

## 配置

打开 **首选项** &rarr; 切换到 **llm-for-zotero** 标签页。

1. 选择您的**服务商**（如 OpenAI、Gemini、DeepSeek）。
2. 填写 **API 基础 URL**、**API 密钥** 和**模型名称**。
3. 点击 **测试连接** 以验证配置。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/model_setting.mp4" poster="/images/llm-for-zotero/model_setting.jpg" width="1280" height="904" muted loop playsinline preload="none" aria-label="服务商与模型配置动图"></video>
</figure>

### 选择模型

模型字段是一个搜索框。
输入名称的一部分即可筛选服务商的模型列表，再用方向键和回车键选择，或直接点击。
如需使用列表中没有的模型，请选择 **Use "…"** 一行。
使用自己基础 URL 的**自定义**服务商同样提供模型列表。
点击 **Refresh** 可加载服务商的最新模型。
如果列表加载失败，模型行会说明原因，例如密钥错误、速率限制或超时。

### OpenAlex API 密钥

Agent 通过 OpenAlex 搜索和阅读学术文献。
OpenAlex 会限制不带密钥的请求，因此如果您经常搜索，免费密钥会有帮助。
打开 **首选项** &rarr; **llm-for-zotero** &rarr; **OpenAlex**（位于 **Web search** 之后），粘贴您的密钥，然后点击 **测试连接**。
该密钥是可选的。
插件只在请求头中发送密钥，从不放在网址中。
当 OpenAlex 限制您的请求且您没有设置密钥时，Agent 会提示您密钥可以提高限额。

### 支持的服务商与协议

预设服务商包括 **OpenAI**、**Gemini**、**Anthropic**、**MiniMax**、**GLM**、**DeepSeek**、**Grok**、**Qwen**、**Kimi** 和 **GitHub Copilot**。您也可以添加任意自定义 OpenAI 兼容 HTTP 端点，包括 Ollama、LM Studio、vLLM 或远程代理。

插件原生支持以下服务商协议：

| 协议 | 说明 | 主要功能 |
|---|---|---|
| `responses_api` | OpenAI Responses API | 流式输出、工具调用、文件上传、多模态 |
| `openai_chat_compat` | OpenAI 兼容聊天 API | 流式输出、工具调用、多模态 |
| `anthropic_messages` | Anthropic Messages API | 流式输出、工具调用、多模态 |
| `gemini_native` | Google Gemini API | 流式输出、工具调用、多模态 |
| `codex_responses` | Codex App Server / Codex Auth (Legacy) | ChatGPT Plus 订阅用户可免单独 API 密钥使用 Codex 模型，推荐选择 Codex App Server |
| `web_sync` | ChatGPT / DeepSeek / Google Gemini 的 WebChat 桥接协议 | 通过浏览器扩展转发，无需服务商 API 密钥 |

### 支持的模型

| API 地址 | 模型 | 推理等级 | 备注 |
|---|---|---|---|
| `https://api.openai.com/v1/responses` | gpt-5.4 | default, low, medium, high, xhigh | 支持 PDF 上传 |
| `https://api.openai.com/v1/responses` | gpt-5.4-pro | medium, high, xhigh | 支持 PDF 上传 |
| `https://api.deepseek.com/v1` | deepseek-chat | default | |
| `https://api.deepseek.com/anthropic` | deepseek-v4-flash | default | |
| `https://generativelanguage.googleapis.com` | gemini-3-pro-preview | low, high | |
| `https://generativelanguage.googleapis.com` | gemini-2.5-flash | medium | |
| `https://generativelanguage.googleapis.com` | gemini-2.5-pro | default, low, high | |
| `https://api.moonshot.ai/v1` | kimi-k2.5 | default | |

任何提供 **OpenAI 兼容 HTTP API** 的模型均可使用，包括通过 Ollama、LM Studio 或 vLLM 本地部署的模型。

### 多服务商配置

您可以配置**最多 10 个服务商组**，每组包含多个模型，从而：

- 用多模态模型解读图表，用文本模型生成摘要。
- 通过多个模型交叉验证答案，获得更全面的理解。
- 在对话中随时通过模型选择器切换模型。

### 推理等级与超参数

对于支持的模型，您可以为每次请求设置**推理等级**：`default`、`low`、`medium`、`high` 或 `xhigh`，用于控制模型在回答前的思考深度。

其他可调参数：

| 参数 | 说明 | 默认值 |
|---|---|---|
| Temperature | 控制输出随机性（0 = 确定性，2 = 创意性） | 1.0 |
| 最大输出 Token 数 | 限制模型回复长度 | 2048 |
| 输入 Token 上限 | 限制发送给模型的上下文大小 | 模型默认值 |
| 系统提示词 | 每次请求前置的自定义指令 | — |

---

## 使用指南

1. 在 Zotero 阅读器中**打开任意 PDF**。
2. **点击右侧工具栏中的 LLM 助手图标**以打开侧栏。
3. **输入问题**，例如*"这篇论文的主要结论是什么？"*

首条消息会将整篇论文作为上下文加载，后续问题则通过检索定位相关段落，保持对话快速且精准。

### 对话模式

插件支持两种对话模式：

| 模式 | 说明 |
|---|---|
| **论文对话** | 针对当前打开的 PDF 进行对话，上下文来自该论文。 |
| **文库对话** | 覆盖整个文库的对话，不限定于某篇论文。 |

打开的 Zotero 笔记与 PDF 标签页一样：常规对话位于笔记旁边，并把笔记作为上下文。
详见[在笔记中写作](#在笔记中写作)。
独立的**笔记对话**已在 v3.9.23 中移除，您原有的笔记对话已移入对应的论文或文库历史记录。

### 界面控件

- **运行时菜单** — 输入框中的 **Agent** / **Chat** 标签用于选择普通对话、内置 Agent，或已添加的 Codex、Claude Code、Antigravity 等运行时。详见 [Agent 模式](#agent-模式beta)。
- **模型选择器** — 在对话中随时切换已配置的模型。
- **推理等级选择器** — 为当前请求选择推理深度。空间不足以显示模型名称或等级时，文字会换成图标；折叠后的等级显示为一个仪表图标。
- **快速模式** — 在 Codex 和 Claude Code 中，可从推理等级菜单开启**快速**（Fast），输出更快，按额外用量计费。开启时会显示闪电图标。详见 [Codex 配置](#codex-配置chatgpt-plus-订阅用户)和 [Claude Code 配置](#claude-code-配置实验性)。
- **文字大小** — 每个输入框的发送按钮旁都有**文字大小**按钮。面板获得焦点时，也可以使用 `Cmd/Ctrl` + `=`、`-` 和 `0`。
- **消息文字** — 输入框 **More** 菜单的**文字大小**下方有一个折叠的**高级**部分，提供**紧凑**、**默认**、**宽松**三种间距预设，以及行距、段落间距、词间距、消息字体和**全部重置**。这里的修改与**设置**中的保持同步。
- **More 按钮** — 鼠标悬停时，它才会出现在发送按钮旁。
- **自动滚动** — 自动滚动至最新消息。
- **Token 用量** — 实时显示输入、输出及推理 Token 消耗。
- **编辑已发送的提问** — 点击提问下方 **Copy** 旁边的 **Edit**。直接点击提问本身可以选择并复制文字。
- **回答底栏** — 始终显示 **Copy** 和 **Note**；**Fork**、**Delete** 和 **Expand** 位于 **More** 中。
- **调整输入框大小** — 输入框随文字增长，最多占窗口高度的 40%。在侧栏中，拖动输入框外角出现的弧形即可调整对话区域大小。

---

## 带引用跳转的有据答案

提问时，模型会生成**基于论文内容**的答案。引用标签会在页码位置经过验证前保持保守；点击已验证的引用或基于原文片段的引用，即可跳回 Zotero 中匹配的段落，方便核实答案并快速定位相关内容。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/citation_jump.mp4" poster="/images/llm-for-zotero/citation_jump.jpg" width="1080" height="662" muted loop playsinline preload="none" aria-label="一键从 AI 引用跳转到论文原文"></video>
</figure>

---

## 论文摘要生成

数秒内为任意论文生成简洁摘要。摘要基于完整 PDF 全文生成，您可以自定义提示词，聚焦于研究方法、结果、启示或其他任何方面。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/summarize.mp4" poster="/images/llm-for-zotero/summarize.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="侧栏中即时生成论文摘要"></video>
</figure>

---

## 选中文本解释

选中 PDF 中任意复杂段落或专业术语，请模型为其解释。您最多可添加 **5 条上下文**（来自论文或之前的回答）以进一步细化解释。

可选弹窗会自动建议将选中文本添加到对话，不喜欢可在设置中关闭。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/text.mp4" poster="/images/llm-for-zotero/text.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="模型对选中文本进行解释"></video>
</figure>

---

## 划词提问

划词提问让您无需打开侧栏，就能直接在 PDF 页面上针对选中内容提问。
在 PDF 中选中文本，然后点击 **添加文本** 旁边的 **划词提问**。
选中内容旁边会打开一张卡片，取代 Zotero 原本的选择弹窗。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/assets/llm-for-zotero/inline.mp4" poster="/images/llm-for-zotero/inline_ask.jpg" width="1280" height="720" muted loop playsinline preload="none" aria-label="划词提问解释选中内容，并将回答保存为注释"></video>
  <figcaption>在页面上的卡片中针对选中内容提问，再把回答保存为注释。</figcaption>
</figure>

### 提问

- 输入您自己的问题，或点击快捷提示：**Explain**、**术语释义** 或 **Translate**。
- 右键点击快捷提示，可以编辑、删除或新增提示。
- 回答会实时显示在卡片中，您可以继续追问。
- 选中回答中的文字即可复制，或点击 **Quote** 针对这一部分追问。
- 卡片有自己的模型和推理强度选择，与侧栏相互独立。

### 移动与调整卡片

- 拖动卡片的空白边缘可以移动它，拖动任意角可以调整大小。
- 在 **More** 菜单中设置文字大小，或使用 `Cmd/Ctrl` + `=`、`-` 和 `0`。
- 在阅读器中任意位置按 `Escape` 即可关闭卡片；鼠标悬停时，卡片角落也会出现关闭按钮。

### 保留回答

- **保存为注释** 会用您选择的颜色高亮选中内容。
  回答会成为注释的评论，保存前可以编辑。
- **在侧边栏中继续** 会打开一个新的论文对话，其中包含卡片中的问答。
  该对话会像其他对话一样显示在历史记录中。

划词提问使用您模型列表中的 API 模型。
当对话使用 Claude Code 或 Antigravity 时，卡片仍使用 API 模型。
论文文本会放在对话内容中发送，因此任何服务商和中转服务都能收到。

---

## 图表解读

截取任意图形、图表或示意图，请模型进行解读。每次最多支持 **10 张截图**，适合分析复杂的多面板图表或跨章节对比视觉内容。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/screenshot.mp4" poster="/images/llm-for-zotero/screenshot.jpg" width="960" height="698" muted loop playsinline preload="none" aria-label="基于截图的图表解读"></video>
</figure>

<div class="rtd-tip">
  <div class="rtd-admonition-title">提示</div>
  解读图表时，建议使用支持图像输入的多模态模型（如当前的 GPT、Gemini 或 Claude 模型）以获得最佳效果。
</div>

---

## 跨论文对比

在不同标签页中打开多篇论文，并排对比。在输入框中输入 **`/`** 可引用其他已打开的论文作为额外上下文，单次对话最多可引用 **10 篇论文**，实现深度跨文献分析。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/multi.mp4" poster="/images/llm-for-zotero/multi.jpg" width="960" height="698" muted loop playsinline preload="none" aria-label="使用斜杠命令进行跨论文对比"></video>
</figure>

---

## 外部文档上传

从本地磁盘上传文档作为额外上下文，支持格式：

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/upload_files.mp4" poster="/images/llm-for-zotero/upload_files.jpg" width="960" height="698" muted loop playsinline preload="none" aria-label="上传外部文件作为额外上下文"></video>
</figure>

- **PDF**（每个文件最大 50 MB）
- **DOCX**（Word 文档）
- **PPTX**（PowerPoint 演示文稿）
- **TXT**（纯文本）
- **Markdown**（.md 文件）

---

## 保存至笔记

一键将任意回答或选中文本直接保存到 **Zotero 笔记**，与您现有的笔记工作流无缝集成，无需手动复制粘贴。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/save_notes.mp4" poster="/images/llm-for-zotero/save_notes.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="将模型回答保存到 Zotero 笔记"></video>
</figure>

保存的回答默认包含您的提问。
如果只想保存回答，请在**设置** &rarr; **自定义**中关闭**将回复保存为笔记时包含你的提问**。
此时笔记标题取自回答。

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/d9045534-428d-45eb-86fa-e3f8cb768cbe" alt="自定义设置中“将回复保存为笔记时包含你的提问”选项" width="595" height="379" loading="lazy">
</figure>

---

## 在笔记中写作

从 v3.9.21 起，Zotero 笔记成为可以与 AI 一起写作的地方。
您可以直接在笔记中修改选中的文字，笔记旁的对话也会读取笔记的最新内容。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="https://github.com/user-attachments/assets/6fbcc3ac-10fb-423d-ab22-826d364f32a4" alt="Zotero 笔记中选中文字后出现的行内写作弹窗，以逐词差异显示改写结果" width="828" height="379" loading="lazy">
  <figcaption>在笔记中选中文字进行改写，并以逐词差异的形式查看修改。</figcaption>
</figure>

### 行内写作弹窗

在笔记中选中文字，会打开一个小的写作弹窗。
它在文库的笔记面板中可用，也在单独标签页打开的笔记中可用。

- 点击**改写**（Rewrite）、**扩写**（Expand）或**校对**（Proofread），或输入您自己的指令。这些快捷方式可以编辑。
- 回答以红绿两色的逐词差异显示，对比您选中的文字。
- **替换**（Replace）只修改您选中的那些词，即使笔记其他位置有相同的词也不受影响。
- **插入到下方**（Insert below）把回答加在选中内容的下方。
- `Cmd/Ctrl` + `Z` 可以撤销以上两种操作。
- 改写项目符号或编号列表时，各项仍留在同一个列表中，缩进层级和编号保持不变。
- **在侧边栏提问**（Ask in sidebar）会把选中的文字放进笔记旁的对话，供您的下一条消息使用。
- 弹窗会显示回答所用的模型和推理强度，您可以在弹窗中更改。
- 弹窗关闭后，会在同一段文字上重新打开。

与[划词提问](#划词提问)一样，弹窗需要您模型列表中的一个 API 模型。

### 在笔记旁对话

- 如果笔记属于某篇论文，您可以在**论文对话**和**文库对话**之间切换。独立笔记使用**文库对话**。
- 打开的笔记会以标签的形式出现在对话中，位于论文标签旁。标签内容随您的输入更新，并随每条消息发送，因此模型读到的是笔记的最新内容。
- 移除该标签即可不发送这条笔记。笔记打开时，您也可以从**论文对话**中移除论文的 PDF。
- 从该笔记打开的独立对话窗口中也会显示同样的标签。
- 在 [Agent 模式](#agent-模式beta)下，Agent 可以读取并编辑已附加的笔记。
- 在 Agent 编辑、保存回答或撤销之前，插件会先保存打开的笔记编辑器，因此您最新输入的内容不会丢失。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="https://github.com/user-attachments/assets/01b4e547-f80b-454d-8b29-281f98885c0a" alt="Zotero 笔记在对话旁打开，笔记以标签形式附加到对话中" width="1222" height="730" loading="lazy">
  <figcaption>打开的笔记与 PDF 标签页一样，常规对话位于它旁边。</figcaption>
</figure>

---

## 对话历史与导出

对话会**自动保存**到本地并与对应论文关联。您可以：

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/save_chat.mp4" poster="/images/llm-for-zotero/save_chat.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="将对话导出到 Zotero 笔记"></video>
</figure>

- 在历史记录面板中浏览过往对话。历史记录会列出所有已保存的对话（面板和独立窗口侧栏中都是如此），并分页加载。
- 将**完整对话**以 Markdown 格式导出到 Zotero 笔记。
- 导出内容包含选中文本、截图，以及正确渲染的 LaTeX 数学公式。

---

## 使用统计

打开 **Zotero 设置/首选项** &rarr; **llm-for-zotero** &rarr; **Usage**，即可查看插件记录的使用活动。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/usage/usage-statistics.png" alt="llm-for-zotero 使用统计面板，显示论文对话和文库对话汇总、问题活动热图以及每日 Token 图表" width="1240" height="1144" loading="lazy">
  <figcaption>Usage 标签页按时间汇总论文对话和文库对话活动，底层统计数据仅保存在本地 Zotero 数据库中。</figcaption>
</figure>

使用 **Overview**、**Paper chat** 和 **Library chat**，可以在综合仪表板与两类对话的详细视图之间切换。
**7d**、**30d** 和 **All** 会筛选汇总、每日 Token 图表、模型明细和详细列表；活动热图则继续显示现有历史，最长为一年。

- **Overview** 显示问题总数、不同论文和对话数量、输入/输出 Token 总数、可在问题数与论文数之间切换的活动热图、每日 Token 用量，以及标明服务商或运行时和论文/文库对话占比的模型明细。
- **Paper chat** 列出提问最多的论文及其问题数和 Token 总数。
- **Library chat** 列出 Token 用量最高的对话及其问题数和 Token 总数。

该面板只报告 Token 用量，不估算费用。
对于 Usage 标签页推出前的对话，问题和论文活动会从已保存的消息中重建，而 Token 总数会明确标记为估算值，并根据已保存的提示词大小、助手回复和已保存的推理内容计算。
如果服务商没有报告 Token，面板会将相关回合标记为未报告，或显示破折号和原因说明，而不会将其当作零。
实时统计和历史重建都不包含 WebChat 回合。

使用统计仅保存在您自己的 Zotero 数据库中，此面板不会将其发送到其他地方。
**Export CSV** 会导出当前所选时间范围内的记录行；**Reset statistics** 会永久清除全部使用记录，但不会删除对话、笔记或论文。
重置后，先前从历史对话重建的记录不会再次生成。

---

## 自定义快捷预设

创建**最多 10 个自定义预设**，将常用提示词一键触发。内置预设包括：

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/shortcuts.mp4" poster="/images/llm-for-zotero/shortcuts.jpg" width="1280" height="794" muted loop playsinline preload="none" aria-label="自定义快捷预设配置"></video>
</figure>

- **总结** — 生成简洁摘要
- **关键要点** — 提取主要发现
- **研究方法** — 描述研究方法
- **局限性** — 识别不足或局限

您可以修改这些预设或添加自定义内容，以适配您的研究工作流。

---

## 独立窗口模式

在独立窗口中打开 LLM 助手，脱离 Zotero 阅读器侧栏。独立窗口提供全尺寸聊天界面，左侧配有可折叠的对话历史面板。

### 打开方式

| 方式 | 操作 |
|---|---|
| **快捷键** | `Ctrl+Shift+L`（macOS：`Cmd+Shift+L`） |

### 功能特点

- **论文对话与文库对话** &mdash; 通过顶部标签页切换论文级对话和文库级对话。
- **对话列表** &mdash; 在左侧栏可排序的**对话**列表中浏览历史对话。您可以把对话分为可折叠的 **Agent**、**Codex** 和 **Claude** 三组，每组有自己的排序方式和用于新建对话的 **+** 按钮。置顶的论文保留在最上方，每篇论文保留自己的侧边面板标签页。
- **侧边面板** &mdash; 点击**论文对话 \| 文库对话**一行末尾的按钮打开。它最多容纳八个标签页：
  - **侧聊**：不离开主对话即可快速提问。侧聊能看到主对话，可以使用不同模型，且不会被保存。在输入框中输入 `/btw`，下一条消息会在新的侧聊中提问；点击**作为主对话继续**（Continue as main chat）可把侧聊保留为普通对话。
  - **历史**：在当前对话旁阅读之前的对话，可以引用它、添加它的论文，或将它设为主对话。
  - **其他**：这篇论文的对话生成的所有内容，例如示意图、图像、网页、代码、计划和文件。点击**前往对话**可跳到生成它的消息。
  - **任务进度**：每个问题使用的来源。详见[任务进度与来源](#任务进度与来源)。

  对话中的示意图、代码、网页、图像、计划和文件都有一个 **&rarr;\|** 按钮，可把它们移到独立的侧边面板标签页。
  在回答中选中文本后选择 **Quote in side chat**，即可在侧聊中针对这段内容提问。
- **功能完全一致** &mdash; 阅读器侧栏中的所有功能（截图、文件上传、Agent 模式、快捷预设、引用选择器）在独立窗口中均可正常使用。
- **搜索** &mdash; 通过搜索浮层快速查找历史对话。
- **记忆** &mdash; 左侧栏的**记忆**一行显示[记忆](#记忆)是否开启，点击可打开其设置。

### 在独立小窗口中打开对话

您可以在独立的小窗口中打开任意对话，并把它放在论文旁边。
在独立窗口中，将对话从对话列表中拖出，或拖动对话标题。
也可以右键点击对话并选择 **在新窗口中打开**。

- 新窗口不会跟随 PDF 阅读器标签页切换，因此对话始终保留自己的论文作为上下文。标题旁的断开链接图标表示这一点。
- **History** 可以在同一窗口中打开另一个对话。
- 侧边面板以只读方式列出您过去的对话。
- **在主窗口中打开** 会把对话移回独立窗口。
- 在论文对话中，点击论文行可以在文库中显示该论文。

每个对话最多在一个窗口中打开；再次打开时，会把它的窗口带到前台。
这些窗口会随 Zotero 关闭，也会在对话被删除或论文被移入回收站时关闭。

在论文对话和文库对话之间切换时，侧边面板保持打开。

独立窗口打开时，阅读器侧栏面板会显示占位提示，提供**聚焦窗口**（将独立窗口置于前台）和**关闭窗口并返回侧栏**两个选项。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/window/side-panel.png" alt="独立窗口中，侧边面板在主对话旁打开了侧聊" width="1600" height="887" loading="lazy">
  <figcaption>侧边面板在主对话旁打开。图中显示的是侧聊。</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/window/miscellaneous.png" alt="其他标签页列出一篇论文的对话生成的示意图、图像和文件" width="1600" height="887" loading="lazy">
  <figcaption><strong>其他</strong>标签页按时间倒序列出这篇论文的对话生成的所有内容。</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/window/move-to-side.png" alt="一张示意图从对话中移到了独立的侧边面板标签页" width="1600" height="887" loading="lazy">
  <figcaption><strong>&rarr;|</strong> 按钮可把示意图、图像、网页或文件移到独立的侧边面板标签页。</figcaption>
</figure>

---

## 文件笔记

除了 Zotero 内置笔记外，Agent 还可以将研究笔记保存为您指定本地目录中的 Markdown 文件。插件**不绑定任何特定笔记软件**：可以指向 Obsidian 知识库、Logseq 图谱，或普通 `.md` 文件夹。

### 配置

打开 **首选项** &rarr; **llm-for-zotero**，滚动到 **Notes Directory** 部分。

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/outside_notes.png" alt="笔记目录设置" width="1160" height="1014" loading="lazy" decoding="async">
</figure>

| 设置项 | 说明 | 示例 |
|---|---|---|
| **Nickname** | 在聊天中称呼该目录的名称；当您提到这个名称时，Agent 会识别它 | `Obsidian`、`Logseq` |
| **Notes Directory Path** | 保存笔记的根目录绝对路径 | `/Users/me/MyVault` |
| **Default Folder** | 新笔记默认写入的子文件夹；如果您明确要求，Agent 也可以写入其他文件夹 | `Logs` |
| **Attachments Folder** | 复制图表和图片的目录，相对于笔记目录根路径 | `Logs/imgs` |

点击 **Test Write Access** 验证插件是否有权限写入该目录。

### 工作原理

使用您配置的昵称要求 Agent 写笔记，例如*"总结这篇论文并保存到 Obsidian"* 或 *"把这篇记录到我的 Logseq"*。Agent 将：

1. **采集内容**：从论文中提取元数据、摘要、关键要点，并在可用时加入图表。
2. **编写 Markdown 笔记**：遵循 `write-note` 技能中的约定。
3. **添加 YAML 前置信息**：匹配 `write-note` 模板中的 `title`、`created`、`tags`、`citekey`、`doi`、`journal`；作者信息保留在正文中。
4. **嵌入提取的图像裁剪**（按需）：嵌入直接从原始 PDF 裁出的精准图像，并将其复制到附件文件夹。详见[精准图像提取](#精准图像提取)。
5. **写入笔记**：保存到 `{notes_directory}/{default_folder}/{title}.md`。

如果您希望笔记保存在 Zotero 内部，Agent 也可以通过 `write-note` 技能写入 Zotero 条目笔记。只需要求它“为这篇论文保存一条笔记”，不要提到外部笔记目录即可。

### Zotero 笔记与文件笔记

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/note2.jpeg" alt="Zotero 内部笔记" width="980" height="801" loading="lazy" decoding="async">
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/obsidian_example.png" alt="Obsidian 中渲染的 Zotero 论文笔记" width="1424" height="1284" loading="lazy" decoding="async">
</figure>

笔记使用 [Pandoc 引用语法](https://pandoc.org/MANUAL.html#citations)（`[@citekey]`），兼容 Obsidian 的 Zotero Integration 和 Pandoc 插件，也适用于大多数 Markdown 阅读器。

<div class="rtd-tip">
  <div class="rtd-admonition-title">提示</div>
  笔记模板和图表嵌入规则位于 <code>write-note</code> 技能中。打开独立窗口中的 Skills 面板即可自定义。
</div>

### 用 Agent 编辑 Zotero 笔记

- **引用、PDF 高亮和图片保持完整。** Agent 会把它们看作占位符，例如 {% raw %}`{{citation:3fa9c1 ("Smith", 2020, p. 42)}}`{% endraw %}；每次编辑都会放回原始内容，因此改写可以移动引用，但不会破坏引用。会删除这些内容的编辑会被拒绝，除非您明确要求删除。
- **可点击的引用。** 请求页码引用时，Agent 会写入 {% raw %}`{{cite item=123 page=42}}`{% endraw %}，它会变成与 Zotero **插入引用**相同的引用：点击即可在对应页打开 PDF。
- **学习笔记填空。** 引用块中的一行下划线（`> ___`）会变成分隔线；只由下划线组成的待办项（`- [ ] ____`）会保留复选框，作为填空。

---

## 通用网页搜索

从 v3.9.4 开始，Agent 模式可以在不离开 Zotero 的情况下检索公开网页。
Agent 可以搜索最新信息、打开选定来源页面进行针对性读取，并将这些发现与 Zotero 文库中的论文、笔记和元数据结合起来。
当问题依赖可能比论文或模型训练数据更新的信息时，这项功能特别有用，例如最新文档、机构页面、政策、产品信息或近期公开报道。

<div class="rtd-tip">
  <div class="rtd-admonition-title">需要 Agent 模式</div>
  通用网页搜索是 <a href="#agent-模式beta">Agent 模式</a>使用的工具。
  它不同于 <a href="#webchat-配置chatgpt-网页同步">WebChat</a>；WebChat 的作用是将 Zotero 连接到浏览器中的聊天服务。
</div>

### 配置 Tavily

网页搜索可以使用 [Tavily](https://tavily.com/)（默认）、AnySearch 或 DeepSeek。
Tavily 需要单独的 API 密钥，与模型服务商密钥相互独立。

1. [创建 Tavily 账户](https://app.tavily.com/)并获取 API 密钥。
2. 打开 Zotero &rarr; **首选项** &rarr; **llm-for-zotero** &rarr; **Agent**。
3. 在 **Web search** 中保留 **Tavily**，粘贴密钥，然后点击**测试连接**。
4. 启用 [Agent 模式](#agent-模式beta)，然后提出需要最新或公开网页证据的问题。

网页搜索没有单独的开关。
当所选服务商可以运行时，`web_search` 和 `web_read` 工具会自动提供给 Agent。
WebChat、Codex 和 Claude Code 对话不使用这两个工具，而是使用各自的网页搜索。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/web-search/tavily-setup.png" alt="Tavily 网页搜索设置，其中包含 API 密钥输入框、连接测试、额度说明和隐私提示" width="1162" height="626" loading="lazy">
  <figcaption>在 Agent 首选项中配置并测试 Tavily 密钥。密钥保存在本地 Zotero 首选项中。</figcaption>
</figure>

### 其他搜索服务商

| 服务商 | 密钥 | 费用 | 限制 |
|---|---|---|---|
| **AnySearch** | 可选；留空即为匿名访问 | 由服务端控制配额 | 每次搜索 1&ndash;10 条结果；每次运行可读取一到五个搜索返回的网址；不支持深度、主题、日期或域名筛选；不支持 PDF 或 Office 文件提取 |
| **DeepSeek** | 使用第一个 API 地址为官方 `https://api.deepseek.com` 的模型配置的密钥 | 每 1,000 次成功搜索或页面读取 0.75 美元，由该 DeepSeek 账户支付 | 查询最长 128 个字符，包括筛选条件 |

请在**首选项** &rarr; **llm-for-zotero** &rarr; **Agent** &rarr; **Web search** 中选择服务商。
对于 AnySearch，**Test search (sends a public query)** 会发送一条固定的公开查询，并消耗配额。
DeepSeek 不会发送中转服务或其他主机的密钥。
每个服务商都会收到您的搜索词和 Agent 读取的网址。

### Agent 可以完成什么

| 需求 | Agent 的处理方式 |
|---|---|
| 查找最新公开信息 | 使用通用网页搜索，并根据请求选择合适的搜索深度 |
| 检查特定来源 | 逐步读取公开页面，只在页面需要时深入读取 |
| 发现学术论文 | 使用学术文献搜索获取论文元数据、推荐、参考文献和引用关系 |
| 读取文库外的论文 | 根据 DOI、PubMed、PMC 或 arXiv ID 读取摘要和开放获取全文，不会导入论文 |
| 组合不同证据 | 可在同一回合同时使用网页搜索和文献搜索，并在活动轨迹中分别呈现结果 |
| 说明陈述的来源 | 在每个引用句末尾添加编号标记，并在回答末尾添加来源标签；复制回答时标记和标签都会保留 |

通用网页搜索与学术文献搜索相互补充，但不能互相替代。
当您需要最新文档、机构页面、公开解释、标准、政策或其他开放网页材料时，可使用网页搜索。
当您需要通过 OpenAlex、arXiv 和 Europe PMC 发现学术论文（并通过 Crossref 和 Semantic Scholar 查询元数据）时，可使用文献搜索。
Agent 会先查看当前论文和您的文库，只有在它们无法回答时才搜索外部来源。
对于范围较广的研究问题，Agent 可以同时使用两者，并与 Zotero 中已有的证据综合分析。

<div class="rtd-doc-figure-grid">
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/web-search/web-and-literature-trace.png" alt="Agent 活动轨迹先显示在线学术文献搜索，再单独显示通用网页搜索" width="960" height="2160" loading="lazy">
    <figcaption>活动轨迹将学术文献结果与通用网页结果分开呈现，便于判断每个来源来自哪一种检索路径。</figcaption>
  </figure>
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/web-search/web-source-marks.png" alt="Agent 回答中每个引用句末尾带有显示网站图标的来源标记，其中一句被高亮" width="900" height="893" loading="lazy">
    <figcaption>每个引用句末尾都有一个显示网站图标的来源标记。<strong>在回答中显示</strong>会高亮使用该来源的句子。</figcaption>
  </figure>
</div>

### 示例问题

- *“使用最新网页来源检查这篇论文中的建议是否已经改变，并说明发生了哪些变化。”*
- *“将这篇论文与世界卫生组织最新公开指南进行对比，并把论文证据与网页证据分开呈现。”*
- *“调研表征漂移的最新进展，同时使用近期学术文献和可靠的公开研究页面。”*
- *“读取这个网址，将其中的观点与当前 Zotero 文集中的论文比较，并在每项陈述附近标注来源。”*

一般情况下，您不需要指定搜索深度。
Agent 可以根据问题在基本搜索与高级搜索之间做出选择；如果覆盖范围比额度消耗更重要，也可以明确要求进行更广泛或更深入的搜索。

### 额度、隐私与核验

使用 Tavily 会消耗 Tavily 额度。
v3.9.4 首选项面板显示了发布时的额度规则：基本搜索消耗 1 个额度，高级搜索消耗 2 个额度，页面提取则按每 5 个成功读取的页面计费。
撰写本文时，Tavily 免费方案每月提供 1,000 个额度，且无需信用卡。
免费额度和价格可能调整，请查阅 [Tavily 额度与价格文档](https://docs.tavily.com/documentation/api-credits)，并以账户中显示的最新条款为准。

搜索词和请求读取的网址会发送至 Tavily，并受 Tavily 的隐私、数据保留和搜索索引政策约束。
显示结果时，Zotero 可能会从 Tavily 提供的公开网址加载网站图标。
请勿在网页搜索词中包含凭据、未公开材料、个人数据或其他敏感私密文本。

网页内容可能变化，不同来源也可能相互矛盾。
对于重要页面，请通过来源标记打开原始来源；在依赖高风险结论前，应先核验原文。

---

## Agent 模式（Beta）

<div class="rtd-tip">
  <div class="rtd-admonition-title">说明</div>
  从 v3.9.22 起，Agent 模式默认开启，新对话默认使用 Agent。如需关闭，请在<strong>首选项</strong> &rarr; <strong>Agent</strong> 标签页中关闭 <strong>Original Agent</strong>，或在输入框的运行时标签中选择 <strong>Chat</strong>。
</div>

### 运行时

运行时是运行 Agent 的程序。
内置 **Agent** 使用您在服务商设置中配置的 API 模型。
您也可以添加运行时，使用您已有的订阅：

| 运行时 | 运行的程序 | 配置 |
|---|---|---|
| **Agent** | 插件自带的 Agent，使用您的 API 模型 | 内置 |
| **Codex** | OpenAI 的 `codex app-server`，使用您的 ChatGPT 登录 | [Codex 配置](#codex-配置chatgpt-plus-订阅用户) |
| **Claude Code** | Anthropic 的 Claude Code，使用您的 Claude 登录或密钥 | [Claude Code 配置](#claude-code-配置实验性) |
| **Antigravity** | Google 的 `agy` CLI，使用您的 Google 登录 | [Antigravity 配置](#antigravity-配置google-订阅用户) |

**设置** &rarr; **Agent** 一开始只列出内置 Agent。
点击 **+ 添加运行时** 添加 Codex、Claude Code 或 Antigravity，点击 **Remove** 将其从列表中移除。
被移除运行时的对话仍保留在历史记录中。

要切换运行时，请点击输入框中的 **Agent** / **Chat** 标签。
它会打开运行时菜单，每个运行时都带有图标。
菜单末尾是 **+ 添加运行时…**；所有运行时都已添加后，则显示 **配置运行时…**；两者都会打开设置。
一个对话中只有所选运行时处于活动状态。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/runtime-settings.png" alt="Agent 设置页面显示已启用的 Original Agent、Codex 和 Claude Code 运行时" width="1164" height="592" loading="lazy">
  <figcaption>Agent 设置页面集中管理您的运行时。请先在此添加并启用所需运行时，然后通过输入框中的标签切换。</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/runtime-badge.png" alt="输入框中的运行时标记菜单，包含 Agent、Codex 和 Claude 选项" width="1600" height="1600" loading="lazy">
  <figcaption>点击输入框中的标签即可切换运行时。</figcaption>
</figure>

在普通对话中，模型根据您提供的上下文回答。
在 Agent 模式下，模型还可以使用**工具**：用于读取、搜索或修改 Zotero 文库的小型操作。
您用自然语言提出请求，Agent 自己决定使用哪些工具以及使用顺序。

只读取的工具总是直接运行。
会修改内容的工具如何处理，取决于下面介绍的权限模式。

### 权限模式

输入框中的权限标签决定运行时在不询问您的情况下可以做多少事。
从 v3.9.22 起，每个运行时都以各自的自动模式启动。
在一个回合进行中更改模式会立即生效，Claude Code 也是如此。

内置 Agent 有三种模式：

| 模式 | Agent 的行为 |
|---|---|
| **Safe** | 每一次写入（包括新建笔记）都会先显示供您审阅，然后才执行。读取无需审阅。 |
| **Auto**（默认） | 读取、普通写入和可恢复的修改会自动执行。其他操作先由模型审查，只有在意图不明确、风险过高或无法审查时才会请您确认。 |
| **Yolo** | 不出现权限提示，也不做审查，包括有风险的操作。您要求的审阅流程和论文选择卡片仍然有效。 |

Codex、Claude Code 和 Antigravity 保留各自的权限选项。
Codex 提供 **Ask for approval**、**Approve for me** 和 **Full access**。
Claude Code 提供 **Plan**、**Default**、**Accept edits**、**Auto approval** 和 **Bypass permissions**。
Antigravity 请参见[权限级别](#权限级别)。
您也可以在**设置** &rarr; **Agent** 中设置每个运行时的模式。

### Agent 的运行过程

1. **您提出请求。** 例如：*“找出这个文集中使用钙成像的论文，为它们添加标签，并写一条总结笔记。”*
2. **Agent 把请求拆成多个部分**并逐一跟踪，长请求也不会漏掉步骤。
3. **Agent 读取资料。** 它搜索您的文库、阅读论文和笔记；只有文库无法回答时，才搜索外部来源。
4. **Agent 执行或提出修改。** 在 **Auto** 模式下，添加标签、写笔记等普通且可恢复的修改会直接执行，并被记录下来以便撤销。在 **Safe** 模式下，每项修改都会显示为确认卡片，您批准之前什么都不会改变。
5. **Agent 给出回答。** 引用句末尾带有编号标记，任务进度面板会显示每个回答使用了哪些来源。
6. **您可以撤销。** 让 Agent 撤销，它会从最新的开始撤销已记录的修改。

如果某个选择不明确，例如应该使用哪个文集，Agent 会先问您再继续。

**在运行中调整方向。**
在任何运行时中，Agent 工作时您发送的消息都会送达它，或作为下一个回合处理。
**Stop** 还会取消正在进行的 Zotero 工具调用及其启动的命令。

**运行上限。**
内置 Agent 不再在 30 分钟后停止回合，因此较慢的模型也能完成长任务。
失控的回合仍会在 100 次模型请求或 670 万输入 Token 后停止，提示信息会说明两者各用了多少。

### 读取论文的指定部分

您可以按名称请求论文的某个部分，例如方法、结果或讨论，支持任意语言。
Agent 会只读取该部分，而不是整篇论文。
任务进度会显示它读取了哪些部分；**Full** 表示读取了全部字符。
书籍和学位论文会生成章节地图，包含页码范围和大小，因此 Agent 只读取所需章节，也不会读取被截断的文本。
论文摘要最多读取 250,000 个字符，引文只取自正文句子。

Claude Code、Codex 和 Antigravity 以相同的方式阅读论文：

- **新对话在篇幅允许时会预先拿到论文全文。** 这省去了好几轮读取，因此单篇论文的问题快得多。篇幅较小的全文读取会跳过阅读模型。
- **长论文会先生成章节与页码地图，** 运行时据此只读取需要的部分。
- **子代理并行阅读多篇论文，** 用于全库问题和整篇精读。您可以在模型菜单中为每个运行时设置它的思考级别：**Low**（默认）、**Medium** 或 **High**。
- **阅读多篇论文时，** 运行轨迹会显示实时进度。
- **读取途中可以停止。** 即使 Zotero MCP 关闭，这些运行时也能找到论文的本地 PDF 或 MinerU Markdown。

### 搜索您的文库

插件通过本地全文索引，按关键词在论文中查找段落。
搜索之前，Agent 会把您的问题扩展为同义词、相关术语、缩写和译文，并逐一在索引中搜索。
然后它阅读候选段落，判断它们是否真的在讨论您的主题。
这样就能找到意思相同但措辞不同的文字，跨语言也同样有效。

**设置** &rarr; **自定义**中的**文献库索引**（Library index）用于管理索引：

| 设置项 | 作用 |
|---|---|
| **文献库索引** | 在本地保存文库的全文索引，使针对整个文库的问题直接从索引中作答，而无需重新读取 PDF。索引会随您的提问逐步填充，并在 Zotero 空闲时于后台补全。 |
| **索引大小上限** | 索引的最大体积，默认 500 MB。超过后，最久未被检索的论文会从索引中移除。 |
| **重建索引** / **清除索引** | 重建或删除本地索引。您的文库和 PDF 不受影响。 |

<div class="rtd-tip">
  <div class="rtd-admonition-title">语义搜索已在 v3.9.23 中移除</div>
  语义搜索及其嵌入模型设置已移除，您不再需要为嵌入单独配置第二个服务商。
  原有的嵌入设置和向量文件仍留在磁盘上，但不再使用。
  如果搜索效果变差了，请<a href="https://github.com/yilewang/llm-for-zotero/issues">提交 Issue</a>，说明您问了什么，以及期望找到哪些论文或段落。
</div>

较长的 Agent 运行具有缓存感知能力。插件会将稳定的 Zotero 上下文和已读取证据，与不断变化的聊天记录分开保存，跟踪哪些论文和段落已经被检查，并在模型上下文填满时自动压缩旧回合。后续问题可以在证据仍然相关时复用这些来源；当缺少所需来源或覆盖层级时，Agent 会重新读取。

### 任务进度与来源

任务进度在独立窗口的侧边面板标签页中打开。
每个问题对应一个区块，列出该问题使用的论文和网页。

- 对于文库中的论文，它先列出 Agent 读取的段落，再列出回答中使用这些段落的位置。
- 对于网页，它显示带网站图标的页面。网页链接会在侧边面板中打开。
- **在回答中显示**会找到引用该来源的句子，将其高亮并滚动到该位置。

在信任一个回答之前，可以用它检查 Agent 读了什么。
它在论文对话和文库对话中都可以使用。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/task-progress-library.png" alt="任务进度面板列出文库论文、Agent 读取的段落和在回答中显示链接" width="1600" height="1085" loading="lazy">
  <figcaption>对于文库中的论文，任务进度会列出 Agent 读取的段落。<strong>在回答中显示</strong>会高亮使用该段落的句子。</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/task-progress-web.png" alt="网页搜索回答的任务进度面板，回答中带有编号来源标记" width="1600" height="1088" loading="lazy">
  <figcaption>网页搜索的回答也使用同一个面板。</figcaption>
</figure>

<div class="rtd-doc-figure-grid">
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/agent/task-progress-evidence.png" alt="在侧边面板的 Page 标签页中，网页来源显示在回答旁边" width="1600" height="1085" loading="lazy">
    <figcaption>打开来源，即可在回答旁查看原网页。</figcaption>
  </figure>
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/agent/what-agent-read.png" alt="What the agent read 标签页显示 Agent 看到的网页来源原文" width="866" height="1800" loading="lazy">
    <figcaption><strong>What the agent read</strong> 显示 Agent 实际看到的文本；如果它只看到了搜索摘要，也会注明。</figcaption>
  </figure>
</div>

### 文库外的论文

Agent 可以根据 DOI、PubMed ID、PMC ID 或 arXiv ID 读取不在您文库中的论文。
它会读取完整摘要；如果论文是开放获取的，还会读取全文。
对于只提供 PDF 的论文，它会给出链接。
读取不会导入论文；如果想保留，请让 Agent 导入。

### 之前的对话

Agent 可以查找、读取并附加之前的对话，每次最多三个。
输入 `/` 并选择 **Add past conversation**，或者直接提问，例如*“把上周我问网格细胞的那次对话加进来。”*
这在 Agent、Codex、Claude Code 和 Antigravity 对话中都可以使用，Antigravity 对话也可以被附加。
过往对话会被完整读取，因此长对话中最早的消息也能读到。
新会话还可以读取未提供给它的对话历史，例如在您切换运行时之后。

### Agent 保存的文件

当 Agent 保存文件时，例如网页、Markdown 摘要、图片或表格，回答下方会显示预览卡片。
您可以从卡片中在全屏视图中打开文件、在文件夹中显示它，或把它移到侧边面板。
即使之后删除了文件，卡片也会保留，并提示文件已不存在。
当 Agent 保存一张图并把它放进回复时，图片会直接显示在回答中，而不是以卡片形式显示在回答下方。

每篇论文都有自己的保存文件夹。
在**首选项** &rarr; **llm-for-zotero** &rarr; **Agent** &rarr; **Saved files** 中，您可以选择这些文件夹的位置。
**Check folders** 会列出这些文件夹及其大小，优先显示已删除论文的文件夹，并允许您删除不再需要的文件夹。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/file-card.png" alt="回答下方显示 Agent 保存的网页文件预览卡片" width="1600" height="1112" loading="lazy">
  <figcaption>Agent 保存的每个文件都会显示一张预览卡片。</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/saved-files-settings.png" alt="Saved files 设置，包含文件夹位置和 Check folders 按钮" width="1600" height="1331" loading="lazy">
  <figcaption>选择保存文件的位置，并用 <strong>Check folders</strong> 清理旧文件夹。</figcaption>
</figure>

### Agent 工具

您不需要自己调用这些工具，Agent 会自行选择。
这张表可以帮助您理解活动轨迹和确认卡片。

| 工具类别 | 工具 | 功能说明 |
|---|---|---|
| 文库与 PDF 读取 | `library_search`、`library_read`、`library_retrieve`、`paper_read`、`paper_digest`、`read_attachment`、`context_read` | 搜索条目和文集、读取元数据、阅读论文、按关键词检索论文段落、总结论文、渲染 PDF 页面、查看附件和当前对话上下文 |
| 学术文献发现 | `literature_search`、`literature_read`、`literature_review` | 在 OpenAlex、arXiv 和 Europe PMC 中搜索论文、推荐、参考文献和引用（通过 CrossRef 和 Semantic Scholar 查询元数据），读取文库外论文的摘要和开放获取全文，并给出排序后的候选 |
| 通用网页研究 | `web_search`、`web_read` | 通过 Tavily、AnySearch 或 DeepSeek 搜索最新公开网页、读取相关页面，并在回答中标注来源 |
| 历史对话 | `past_chat_search`、`past_chat_read`、`past_chat_attach` | 查找之前的对话、读取它，并把它附加到当前对话 |
| 文库写入 | `library_update`、`library_import`、`library_delete`、`annotate_pdf` | 添加标签、更新元数据和条目类型、移动条目、管理文集、添加文件或网址附件、运行**查找可用 PDF**、设置“相关”链接、编辑注释的评论和颜色、合并重复项、移入回收站、通过标识符或本地文件导入，以及为 PDF 段落添加高亮、下划线或便笺 |
| 阅读器 | `reader_open` | 在 Zotero 阅读器中打开 PDF 的指定页面或注释 |
| 引用与设置 | `library_cite`、`library_settings` | 用 Zotero 引文引擎格式化引用和参考文献，并读取或修改 Agent 可以操作的 Zotero 首选项 |
| 笔记与文档 | `note_write`、`note_write_batch`、`submit_document` | 创建、追加或编辑 Zotero 笔记，为多个条目各写一条笔记，并定稿较长文档 |
| 文件系统与脚本 | `file_io`、`run_command`、`zotero_script` | 读写本地文件、运行分析命令，或在写入确认下执行 Zotero JavaScript |
| 技能与提问 | `load_skill`、`request_user_input` | 在任务需要时加载技能说明，并在选择不明确时向您提问 |
| 任务跟踪 | `task_update`、`workflow_script` | 把复合请求拆成由插件跟踪的多个部分，并在一个脚本中用循环和条件组合多次工具调用 |
| 安全 | `undo`、`resume_library_batch` | 根据对话的持久变更记录撤销写入操作，可逐个撤销，也可从最新开始撤销多个；并续跑中途停止的大批量编辑 |

**典型使用场景：**

- 运行 Python 或 R 脚本分析从文库中提取的数据。
- 将元数据导出为 CSV/JSON 供外部处理。
- 调用命令行工具（如 `pandoc`、`ffmpeg`、`pdftotext`）作为 Agent 工作流的一部分。
- 动态编写并执行脚本，转换或可视化您的研究数据。
- 读取本地数据文件，并将结果写回 Zotero 笔记。

<div class="rtd-warning">
  <div class="rtd-admonition-title">注意</div>
  终端与文件访问工具会触及您的电脑。在 <strong>Safe</strong> 模式下，Agent 会展示每条命令或文件操作，并等待您审批。在 <strong>Auto</strong> 模式下，先由模型审查，风险较高时才会询问您。详见<a href="#权限模式">权限模式</a>。
</div>

### 内置动作

Agent 为常见文库管理工作流提供高级动作，自动串联多个工具。

| 动作 | 功能说明 |
|---|---|
| **文库审计** | 扫描整个文库或某个文集中元数据不完整、缺少 PDF、缺少标签等问题，并可将报告保存为 Zotero 笔记 |
| **自动标签** | 为当前论文、已选择论文、已选择文集或整个文库推荐标签，并打开可编辑的批量标签审阅对话框 |
| **补全元数据** | 审计目标论文缺失的书目信息，从外部源获取规范元数据，并通过一个审阅卡片确认更新 |
| **发现相关文献** | 通过推荐、参考文献或被引关系查找相关论文 |
| **整理未归档条目** | 查找未归档条目，通过交互式审阅流程归入文集 |
| **文献综述** | 启动引导式文献综述工作流 |
| **文库统计** | 汇总文库或文集的条目类型、年份、作者、期刊、文集、标签、注释和增长趋势等统计信息 |

### MCP 服务器

插件运行一个本地 **Model Context Protocol (MCP)** 服务器，称为 **Zotero MCP**。
它让 AI Agent 读取您的文库，并在您允许时修改它。
Zotero 会检查每一处修改、保留恢复数据并验证结果。
相关设置位于**设置** &rarr; **Agent** &rarr; **Zotero MCP**。

- **端点**：`http://localhost:23119/llm-for-zotero/mcp`
- **协议**：JSON-RPC 2.0（MCP `2025-06-18`，以及较早的 `2025-03-26` 和 `2024-11-05`）
- **访问**：每个请求都需要访问 Token，以 Bearer Token 方式发送

#### 内置运行时

Codex、Claude Code 和 Antigravity 通过这个服务器访问您的文库。
请保持 **Enable Zotero MCP tools for native Codex, Claude Code, and Antigravity turns** 开启，它们才能使用 Zotero 工具。
对于 Codex，点击 **Install/update Zotero MCP config** 会把服务器条目写入您的 Codex 配置。
Claude Code 和 Antigravity 在每个回合自动获得连接，无需任何配置。

#### 其他 AI 应用

从 v3.9.23 起，其他 AI 应用也可以连接您的文库，例如 Cursor、终端中的 Claude Code 或 AnythingLLM。

1. 打开**设置** &rarr; **Agent** &rarr; **Zotero MCP**，展开**其他 AI 应用**（Other AI apps）。
2. 选择**设置格式**：**JSON (mcpServers)** 或 **dsh (YAML)**。
3. 点击**复制设置**（Copy settings），把它粘贴到该应用的 MCP 配置中。

**其他应用可以做什么**决定已连接的应用能使用哪些工具：

| 开关 | 默认 | 允许的操作 |
|---|---|---|
| **搜索和阅读你的文献库** | 始终开启 | 搜索条目、阅读 PDF 和附件、格式化引用 |
| **检索库外文献** | 开启 | 查找不在您文库中的论文 |
| **修改你的文献库和文件** | 关闭 | 编辑条目、写笔记、导入、加标签、移动、删除、运行命令和脚本 |
| **Agent 附加工具** | 关闭 | 规划、技能、论文摘要和打开阅读器标签页；大多数应用不需要这些 |

<div class="rtd-warning">
  <div class="rtd-admonition-title">注意</div>
  任何持有访问 Token 的人都能使用您允许的工具。开启<strong>修改你的文献库和文件</strong>后，修改前唯一的确认来自该应用自己的审批提示；Zotero 会为每次修改保留撤销数据。<strong>重新生成 Token…</strong>会断开所有仍在使用旧 Token 的外部应用，内置运行时会在下一轮自动使用新 Token。
</div>

#### 运行时如何连接

每一轮对话都会附带一个指明所属对话的范围令牌，因此工具调用总是作用于正确的文库和论文。
三个运行时的区别在于它们连接服务器、向模型展示工具的方式。
[One library, three agents](/posts/12_01_2026_llm_for_zotero_runtimes_mcp)（英文）详细解释了这些区别。

### Agent 演示

#### 多步骤工作流

Agent 可以串联多个工具完成复杂任务——例如查找论文、读取元数据、搜索相关文献并撰写摘要笔记。

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <video class="rtd-demo" src="/images/llm-for-zotero/agent/multi_steps.mp4" poster="/images/llm-for-zotero/agent/multi_steps.jpg" width="1080" height="1686" muted loop playsinline preload="none" aria-label="多步骤 Agent 工作流"></video>
</figure>

#### 查找相关论文

查找相关论文有两种方式：

- **`/discover_related`** 直接对当前论文运行 OpenAlex 搜索，不需要模型。它会打开 **Recommendations**、**References** 和 **Citations** 三个标签页，每个最多 20 篇论文。使用 `/discover_related 30` 可以修改数量，**Load more** 再加载 20 篇，**Import selected** 保存您选中的论文。
- **在对话中提问**，例如*“找一些相关论文”*或*“找 15 篇相关论文”*。Agent 会为候选论文排序，并给出每篇的理由。如果没有指定数量，默认先给出五篇。使用 **Find more** 获取下一批，**Import selected** 保存您的选择。如果合适的论文较少，卡片会说明原因，而不是凑数。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/agent/related_papers.mp4" poster="/images/llm-for-zotero/agent/related_papers.jpg" width="1080" height="642" muted loop playsinline preload="none" aria-label="Agent 查找相关论文"></video>
</figure>

#### 自动应用标签

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/agent/apply_tags.mp4" poster="/images/llm-for-zotero/agent/apply_tags.jpg" width="1080" height="642" muted loop playsinline preload="none" aria-label="Agent 为论文应用标签"></video>
</figure>

#### 撰写笔记

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/write_note.png" alt="Agent 撰写笔记" width="2304" height="1816" loading="lazy" decoding="async">
</figure>

### 安全与审批

Agent 询问您的频率取决于[权限模式](#权限模式)。
在 **Safe** 模式下，所有写入操作均通过**人机协作确认**流程：

- Agent 提出一批变更建议（如添加标签、编辑元数据）。
- 您在审批表单中查看拟定变更。
- 您可以在任何变更生效前选择**批准**、**拒绝**或**修改**。
- 终端命令和文件操作同样需要明确审批后才会执行。

在默认的 **Auto** 模式下，普通且可恢复的修改无需卡片直接执行，其余操作由模型审查，意图不明确或风险较高时 Agent 会询问您。

在所有模式下：

- 如有问题，请让 Agent 撤销；`undo` 工具会从最新开始撤销已记录的写入操作。
- 超过 50 个条目的编辑会边做边保存进度。如果中途停止，Agent 会继续执行，不会重复已完成的条目。
- 整个合并操作只需一张审批卡片。

---

## 记忆

从 v3.9.23 起，所有运行时共享同一份记忆：内置 Agent、Codex、Claude Code 和 Antigravity。
记忆是三个 Markdown 文件，Agent 在每次对话开始时读取它们。
您和 Agent 都可以编辑这些文件。

打开**设置** &rarr; **自定义**中的**记忆**（Memory）卡片。
每个文件对应一个标签页：

| 标签页 | 内容 |
|---|---|
| **用户**（User） | 您是谁：您的研究领域、项目和偏好。 |
| **文献库 Wiki**（Library wiki） | 关于您 Zotero 文库的简介，由 Agent 根据您的文集、标签和标题起草。 |
| **AGENTS.md** | 您希望 Agent 如何工作，例如语言、引用格式和回答篇幅。 |

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/556b4ac2-5ba2-4019-9f0e-f51f6336ec22" alt="自定义设置中的记忆卡片，包含用户、文献库 Wiki 和 AGENTS.md 标签页" width="627" height="675" loading="lazy">
  <figcaption><strong>记忆</strong>卡片保存每个运行时在对话开始时读取的内容。</figcaption>
</figure>

- **原有的 Custom System Prompt 会自动移入 AGENTS.md。** 您无需手动复制。
- **您可以自己编辑文件，** 也可以在对话中告诉 Agent 关于您本人或您的偏好，让它更新文件。
- **审阅 Agent 的修改。** 当 Agent 编辑记忆文件时，它的回复下方会显示**记忆已更新**（Memory updated），您可以在那里查看并撤销修改。卡片的**历史记录**保留了较早的版本，可以恢复。
- **文库简介有两种视图：** 按研究方向显示，或显示为研究方向与 Zotero 文集对应关系的关系图。它会随文库变化而刷新；点击**刷新**会用聊天面板中加载的模型重新生成。
- **关闭记忆：** 使用卡片上的开关。关闭后，Agent 不再读取或更新**用户**和**文献库 Wiki**；**AGENTS.md** 始终生效。

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/0279cbd7-1201-4862-b46c-80a285aea89e" alt="文献库 Wiki 标签页以关系图显示研究方向与 Zotero 文集的对应关系" width="561" height="473" loading="lazy">
  <figcaption>以研究方向和文集关系图显示的文库简介。</figcaption>
</figure>

独立窗口侧栏中的**记忆**一行显示记忆是否开启，点击可打开这些设置。
记忆文件保存在您的电脑上，其内容会作为每次对话的一部分发送给您的模型。

---

## Skills 技能系统

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/skills.png" alt="Skills 技能管理面板" width="1590" height="1442" loading="lazy" decoding="async">
</figure>

Skills（技能）是可自定义的引导文件，用于调整 Agent 处理不同类型请求的方式。
技能告诉 Agent *如何*完成任务，例如使用哪些工具以及按什么顺序；它不会增加新工具。
每个技能是一个 Markdown 文件，包含一段简短描述和一段指令正文。

<div class="rtd-tip">
  <div class="rtd-admonition-title">注意</div>
  Skills 需要启用 <strong>Agent 模式</strong>才能生效，在标准聊天模式下无效。
</div>

### 内置技能

插件内置 **8 个技能**，覆盖常见的研究工作流。首次运行时会自动复制到您的技能文件夹。

| 技能 | 引导 Agent 执行的操作 |
|---|---|
| `evidence-based-qa` | 针对所选论文或文集中具体的方法、结果或论断，检索缺失的证据 |
| `analyze-figures` | 以 MinerU 为索引，直接从原始 PDF 裁剪精准图像并解读；表格则按结构化文本读取 |
| `compare-papers` | 按主题、方法或发现比较所选论文或文集中的论文 |
| `library-analysis` | 用统计方法分析整个文库或某个文集，避免上下文溢出 |
| `literature-review` | 发现论文、深度阅读最相关的几篇，并写出带引用的结构化综述 |
| `reorganize-library` | 把论文整理到文件夹或标签中：先展示拟定分组，复用已有文件夹和标签，再分批移动或添加标签 |
| `write-note` | 撰写、保存或编辑 Zotero 笔记，或笔记目录中的 Markdown 笔记 |
| `import-cited-reference` | 通过 DOI 将当前 PDF 中引用的论文导入 Zotero |

### 工作原理

1. 每个回合开始时，Agent 只看到每个技能的名称和描述。
2. 如果 Agent 判断任务需要某个技能，它会调用 `load_skill` 读取完整指令。插件不会自动预先选择技能。
3. 如果您从 `/` 菜单中选择技能，插件会把它应用到这条消息。这在每个运行时都有效，包括那些只有在您选择时才运行的技能。
4. 技能只在其文件允许的场景中生效，例如单篇论文或整个文库。
5. 已批准的计划会保留批准时的技能版本。

由于 Agent 根据描述选择技能，自定义技能中最重要的是写出清晰、准确的描述。

从 v3.9.23 起，插件的技能会显示在内置 Agent、Codex、Claude Code 和 Antigravity 输入框的 `/` 菜单中。
Antigravity 还会加载您自己的 `agy` 技能（来自 `~/.gemini/config/skills` 和您的 `skills.json`），与 Claude Code 和 Codex 加载各自技能的方式相同。

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/0ee55b73-babf-4ac5-98d4-1dbc906bb738" alt="输入框中的斜杠菜单列出插件的技能" width="321" height="803" loading="lazy">
  <figcaption>输入 <code>/</code> 为单条消息选择技能。</figcaption>
</figure>

### 创建自定义技能

1. 打开**独立窗口**（`Ctrl+Shift+L` / macOS：`Cmd+Shift+L`）。
2. 点击顶部工具栏中的 **Skills 图标**打开技能管理面板。
3. 点击 **"+ New skill"** 按钮创建模板文件。
4. 模板会在默认文本编辑器中打开，编辑头部字段和指令正文：

```
---
name: my-custom-skill
id: my-custom-skill
description: 描述这个技能的作用
version: 1
contexts: any
activation: auto
---

准确描述 Agent 应在何时、以何种方式使用这个工作流。
```

{:start="5"}
5. 保存文件。技能会立即加载——无需重启。

**技能文件格式：**

| 字段 | 说明 |
|---|---|
| `name`、`id` | 显示在 `/` 菜单和技能选择器中的标识符 |
| `description` | 技能的作用。Agent 根据它决定何时加载技能，因此请写得准确 |
| `version` | 做出重要修改时增大版本号 |
| `contexts` | 技能适用的场景：`any`、`single-paper`、`paper-set`、`library-corpus`、`note` 或 `visual-input`；多个场景用逗号分隔 |
| `activation` | `auto`（Agent 可自行加载）、`manual`（只能从 `/` 菜单选择）或 `both` |
| 指令正文 | 结束标记 `---` 之后的 Markdown 文本。技能适用时由 Agent 读取 |

### 管理技能

- **左键点击**面板中的技能可在默认文本编辑器中打开编辑。
- **右键点击**技能弹出上下文菜单，包含**在文件系统中显示**和**删除**选项。
- 技能以 `.md` 文件形式存储在 `{Zotero数据目录}/llm-for-zotero/skills/` 中。
- 如果您删除了内置技能，它将在重启后保持删除状态——插件尊重您的选择。插件更新中新增的内置技能会自动添加，但不会恢复您已删除的技能。

<div class="rtd-tip">
  <div class="rtd-admonition-title">提示</div>
  您可以通过交换 <code>.md</code> 文件与他人分享自定义技能。将技能文件放入您的技能文件夹，在下次插件启动或在面板中创建/删除任何技能后即会被加载。
</div>

---

<a id="webchat-配置chatgpt-网页同步"></a>

## WebChat 配置（ChatGPT、DeepSeek & Gemini 网页同步）

**WebChat 模式**通过浏览器扩展将您的问题发送到 [chatgpt.com](https://chatgpt.com)、[chat.deepseek.com](https://chat.deepseek.com) 或 [gemini.google.com](https://gemini.google.com)，再把回复实时流式传回 Zotero。
它适合不想配置服务商 API 密钥、但想使用网页聊天服务的场景。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/webchat.mp4" poster="/images/llm-for-zotero/webchat.jpg" width="1080" height="894" muted loop playsinline preload="none" aria-label="WebChat 模式连接到 chatgpt.com 的动图"></video>
</figure>

### 前置条件

- 您需要能够访问所选服务商的网站。
  账号要求取决于网站与具体功能；Gemini 可能允许匿名文字对话，但上传 PDF 和读取对话历史可能需要登录。
- Chromium 内核浏览器，如 Chrome、Edge、Brave 或 Arc。

### 配置步骤

**1. 下载浏览器扩展：**

前往 [github.com/yilewang/sync-for-zotero](https://github.com/yilewang/sync-for-zotero) &rarr; **Releases**，下载最新的 `extension.zip`，解压到电脑上的文件夹。

**2. 安装扩展（侧载）：**

- 打开浏览器，访问 `chrome://extensions`
- 开启右上角的**开发者模式**
- 点击**加载已解压的扩展程序**，选择解压后的扩展文件夹
- "Sync for Zotero" 扩展应出现在扩展列表中

**3. 配置插件：**

打开 Zotero &rarr; **首选项** &rarr; **llm-for-zotero**：

| 设置项 | 值 |
|---|---|
| 认证模式 | `WebChat` |
| 模型 | `chatgpt.com`、`chat.deepseek.com` 或 `gemini.google.com` |

**4. 开始对话：**

在浏览器中打开对应的 ChatGPT、DeepSeek 或 Google Gemini 标签页并保持打开。
使用 Gemini 时，请打开 [gemini.google.com/app](https://gemini.google.com/app)，并在 Gemini 网页端选择模型；Zotero 桥接不会更改网页端的模型选择。
在 Zotero 中，插件面板会显示 WebChat 指示器及连接状态点（绿色 = 已连接，红色 = 未检测到）。
输入问题并发送即可。

### WebChat 功能

- **PDF 附件** &mdash; 右键点击论文标签切换 PDF 发送状态（紫色 = 发送，灰色 = 跳过）。
- **截图** &mdash; 使用截图按钮将图片上下文附加到消息中。
- **对话历史** &mdash; 点击时钟图标浏览和加载过往网页端对话。
- **退出** &mdash; 点击 "Exit" 按钮返回常规 API 模式。

#### Gemini 注意事项

- 请配套使用最新版 **llm-for-zotero** 与 **Sync for Zotero**。
  较旧的浏览器扩展不会声明 Gemini 支持，Zotero 会在发送请求前将其阻止。
- Gemini WebChat 每次请求可发送一个 PDF，也可以附加截图。
  请等待附件预览加载完成后再发送。
- 如果 Gemini 输入框仍残留上一次尝试的附件，请先移除再重试。
  如果 Zotero 提示无法核实是否已发送，请先检查 Gemini 标签页，以免重复提交同一提示词。
- Gemini 的回答与历史记录从网页渲染结果中读取，因此 Gemini 网站更新后，Sync for Zotero 适配器可能需要同步更新。

<div class="rtd-warning">
  <div class="rtd-admonition-title">注意</div>
  WebChat 模式需要保持对应的服务商标签页打开，并确保 Sync for Zotero 扩展处于活动状态。请让浏览器与 Zotero 保持在同一个桌面会话中，请求期间尽量不要最小化或后台挂起 WebChat 标签页，并留意绿色连接点。WebChat 目前仅支持论文对话，暂不支持文库对话。
</div>

### 技术说明

- 插件在 Zotero 内置端口（23119）上嵌入轻量级 HTTP 中继服务器，浏览器扩展通过轮询该中继交换查询和响应。
- WebChat 模式下禁用 Agent 模式、斜杠命令（`/`）和引用选择器（`@`）。
- 推理/思考模式由网页端控制，而不是通过插件的推理切换按钮控制。

---

## Codex 配置（ChatGPT Plus 订阅用户）

如果您拥有 **ChatGPT Plus** 订阅，可以通过 Codex CLI 登录，在插件中免单独 API 密钥使用 Codex 模型。

新用户应在 **Agent** 标签页中选择 **Codex App Server**。旧的 **Codex Auth (Legacy)** 路径仍可供现有用户使用，但计划在 app-server 验证稳定后逐步弃用。

- **Codex App Server（推荐）**：启动本地 `codex app-server` CLI，并通过 stdio 与其通信。这是第三方应用使用 Codex 的官方方式，也是新用户首选配置。该模式在 **Agent** 标签页中添加，并显示在输入框的运行时菜单中，名称为 **Codex**。
- **Codex Auth (Legacy)**：直接调用 ChatGPT/Codex Responses 后端。现有用户暂时可以保留该配置，但新用户应选择 `Codex App Server`。

_特别感谢 [@jianghao-zhang](https://github.com/jianghao-zhang) 贡献最初的 Codex Auth 集成，以及 [@boltma](https://github.com/boltma) 设计 Codex App Server 集成。_

### 配置步骤

**1. 安装 Codex CLI**（一次性操作）：

```bash
# macOS / Linux（需要 Node.js 18+）
npm install -g @openai/codex

# macOS 替代方案（无需 Node.js）
brew install --cask codex
```

Windows 用户应在 PowerShell 或命令提示符中安装 Codex，而不是在 WSL 中安装，这样 Zotero MCP 才能使用 Windows 本地回环连接。

**2. 登录 ChatGPT 账号：**

```bash
codex login
```

浏览器窗口将自动打开——使用您的 ChatGPT Plus 账号登录。凭据保存至 `~/.codex/auth.json`。

**3. 在 Zotero 中启用 Codex App Server：**

打开 Zotero &rarr; **首选项** &rarr; **llm-for-zotero** &rarr; **Agent** 标签页：

点击 **+ 添加运行时**，选择 **Codex**，然后设置：

| 设置项 | 推荐值 |
|---|---|
| Codex | `On` |
| 模型 | Codex 自己的默认模型，或您选择的模型 |
| 推理等级 | `auto`、`low`、`medium`、`high` 或 `xhigh` |

点击**测试连接**，验证 Zotero 能否启动 `codex app-server`。
然后点击输入框中的 **Agent** / **Chat** 标签并选择 **Codex**。

Codex 的步骤会显示在任务进度中。
它的权限标签提供 **Ask for approval**、**Approve for me** 和 **Full access**。
在 Codex 的自动审查可用时，新对话以 **Approve for me** 启动，否则以 **Ask for approval** 启动。

- **默认模型。** 从 v3.9.22 起，Codex 运行它自己的默认模型，而不是固定的 `gpt-5.4`。这修复了使用 ChatGPT 账号的 Codex 回合失败的问题。
- **快速模式。** 在推理等级菜单的**速度**（Speed）下开启**快速**（Fast），输出更快，按额外用量计费。开启时会显示闪电图标。
- **清晰的错误信息。** Codex 回合失败时，会显示 Codex 给出的原因。
- **升级。** 升级 Codex CLI 后，插件会重启它并使用新版本。

**Codex 主目录。**
Codex 默认把会话和设置保存在 `~/.codex`，与 Codex 桌面应用共用。
如需让 Zotero 的 Codex 会话保持独立，请将 **Agent** &rarr; **Codex** &rarr; **Advanced** &rarr; **Codex 主目录** 设为另一个文件夹。
路径可以带引号粘贴，也可以用 `~` 表示您的主目录。
单独的文件夹需要单独执行 `codex login`，并单独配置 MCP。
留空则使用默认值。

仍需旧方式的现有用户可以打开 **AI Providers** 标签页，选择 `Codex Auth (Legacy)`，API 地址保持 `https://chatgpt.com/backend-api/codex/responses`，模型名称保持不变，例如 `gpt-5.5`。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/codex_claude.png" alt="推荐的 Codex App Server 配置截图" width="1196" height="1050" loading="lazy" decoding="async">
</figure>

### Codex Auth (Legacy) 技术说明

- 从 `~/.codex/auth.json`（或 `$CODEX_HOME/auth.json`）读取本地凭据。
- 遇到 401 响应时自动尝试刷新 Token。
- 支持本地 PDF 内容定位和截图/图像输入。
- Legacy 直连模式暂不支持 `/files` 上传流程。

---

## Claude Code 配置（实验性）

Claude Code 模式会将 Claude Code 作为 Zotero 内部独立的对话系统运行。它复用侧栏和独立窗口界面，但拥有自己的 `paper` / `open` 范围状态、模型与推理设置、权限语义、斜杠命令和项目技能。Claude 对话会和其他对话显示在同一个历史列表中，并带有小的 **Claude** 标记。

_特别感谢 [@jianghao-zhang](https://github.com/jianghao-zhang) 开发了 Claude Code 集成及其桥接服务（[`cc-llm4zotero-adapter`](https://github.com/jianghao-zhang/cc-llm4zotero-adapter)）。经作者同意，该桥接服务现已内置于插件中，代码位于 [`packages/claude-bridge`](https://github.com/yilewang/llm-for-zotero/tree/main/packages/claude-bridge)。_

Claude Code 使用插件的 Zotero 工具读取您的文库，并在您批准后编辑笔记、标签、元数据和导入条目。
它的步骤会显示在任务进度中。
内置 [Agent 模式](#agent-模式beta) 仍然拥有最完整的文库操作。

### 前置条件

您的电脑上只需要准备两样东西，其余由插件完成。

- **Node.js 18 或更新版本。** 从 [nodejs.org](https://nodejs.org) 下载（LTS 版本即可），或使用 NVM、Volta、Homebrew 等版本管理工具。可在终端中用 `node --version` 检查。
- **已安装并登录的 Claude Code。** 请参考 Anthropic 官方的[安装](https://code.claude.com/docs/en/installation.md)和[认证](https://code.claude.com/docs/en/authentication.md)指南。可以使用 Claude 订阅或 API 密钥。

### 1. 安装并登录 Claude Code

在终端中运行：

```bash
claude
```

按提示完成登录，然后关闭。只需操作一次。

### 2. 在 Zotero 中开启 Claude Code

打开 Zotero &rarr; **首选项** &rarr; **llm-for-zotero** &rarr; **Agent** 标签页，点击 **+ 添加运行时**，选择 **Claude Code** 并开启。推荐设置：

| 设置项 | 推荐值 |
|---|---|
| **Claude Code** | `On` |
| **Config source** | `default - user + project + local` |
| **Permission mode** | `Auto approval`（默认） |
| **Default model** | `sonnet` |
| **Default reasoning** | `auto` |

然后点击输入框中的 **Agent** / **Chat** 标签并选择 **Claude Code**。

- **权限模式。** 权限标签提供 **Plan**、**Default**、**Accept edits**、**Auto approval** 和 **Bypass permissions**。在回合进行中更改会立即生效。
- **快速模式。** 在支持的模型上，可从推理等级菜单开启**快速**（Fast）。开启时会显示闪电图标；如果 Claude Code 没有使用您要求的快速模式，面板会提示您。
- **技能。** 插件的技能会显示在 `/` 菜单中，并且 Claude Code 从对话一开始就已准备好技能、文库搜索和阅读工具。
- **指令与引文。** Claude Code 会遵循您在[记忆](#记忆)中的长期指令，并能把引用的段落链接回论文。
- **升级。** 升级 Claude Code 后，插件会重启它并使用新版本。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/claude-settings.png" alt="Claude Code 设置显示桥接服务状态以及 Restart 和 Open log 按钮" width="1600" height="1331" loading="lazy">
  <figcaption>设置中会显示 Claude Code 是否正在运行，并提供 <strong>Restart</strong> 和 <strong>Open log</strong> 按钮。</figcaption>
</figure>

这样就完成了。您**不需要**自己下载或启动桥接服务。Claude Code 模式开启时，Zotero 会启动一个小型辅助程序（“桥接服务”），把 Zotero 连接到您的 Claude Code。它只在您的电脑上运行，只响应 Zotero，并在您退出 Zotero 或关闭 Claude Code 时停止。如果从未开启 Claude Code，就不会额外运行任何程序。

Claude Code 设置顶部的 **Bridge** 区域会显示桥接服务是否在运行。遇到卡住时点击 **Restart bridge**，点击 **Open log** 查看桥接服务的日志。

除非您已经熟悉 Claude Code 的设置层级，否则建议保持 **Config source** 为 `default`。在 `default` 下，Claude Code 会同时使用您的用户级设置、Zotero 管理的项目级设置和每个对话的本地设置。其他选项：

- `user-only`：只使用本机的全局 Claude 设置。
- `zotero-only`：只使用 Zotero 管理的项目级和本地设置。

### 3. 如果无法使用

Bridge 状态行会用简单的话说明问题。常见原因：

| 状态显示 | 处理方法 |
|---|---|
| **Node.js was not found** | 安装 Node.js 18 或更新版本。如果已安装但 Zotero 找不到，在终端运行 `which node`（macOS、Linux）或 `where node`（Windows），把结果填入 **Advanced** &rarr; **Node.js path**。 |
| **needs Node.js 18 or newer** | 从 [nodejs.org](https://nodejs.org) 安装更新的 Node.js。 |
| **Claude Code was not found** | 安装 Claude Code。如果已安装，运行 `which claude`（macOS、Linux）或 `where claude`（Windows），把结果填入 **Advanced** &rarr; **Claude Code path**。 |
| 正在运行，但 Claude 回复失败 | Claude Code 可能尚未登录。在终端运行 `claude` 并登录，然后点击 **Restart bridge**。 |
| **keeps stopping** | 点击 **Open log** 查看原因，解决后点击 **Restart bridge**。 |

从 Dock 或开始菜单打开的 Zotero，看到的程序不一定与终端相同。插件会在常见位置查找（NVM、Volta、Homebrew、`~/.local/bin` 和 Claude Code 安装程序的目录）；如果仍然找不到，可以使用上面两个路径设置。

**高级选项**

- **Extra bridge options** 会把命令行选项传给桥接服务，例如 `--additional-directories ~/Papers` 让 Claude 读取另一个文件夹，或 `--append-system-prompt-file ~/zotero-claude.md`。修改后请点击 **Restart bridge**。
- **Use my own bridge** 适用于自行运行桥接服务的用户，例如 Zotero 在 Windows 上运行而桥接服务在 WSL 中运行，或在另一台电脑上运行。此时 Zotero 会把 Claude 请求发送到 **Bridge URL**，不再启动自己的桥接服务。桥接服务的代码位于 [`packages/claude-bridge`](https://github.com/yilewang/llm-for-zotero/tree/main/packages/claude-bridge)，手动运行方法见其 README。

### 从旧版 `cc-llm4zotero-adapter` 升级

早期版本需要单独的 [`cc-llm4zotero-adapter`](https://github.com/jianghao-zhang/cc-llm4zotero-adapter) 仓库，以及 `npm run serve:bridge` 或 `npm run daemon:*`。现在已不再需要。您的 Claude Code 对话、技能和设置都会继续可用，因为新的桥接服务使用相同的 `~/Zotero/agent-runtime` 和 `~/Zotero/agent-state` 文件夹。

如果您安装过旧的 macOS 后台服务，可以保留，它不会造成干扰，但已不再使用。Zotero 发现它时会提示一次。要移除它，请在旧的适配器文件夹中运行：

```bash
npm run daemon:uninstall
```

如果已经删除了该文件夹，请改为运行下面两条命令：

```bash
launchctl bootout gui/$(id -u)/com.toha.ccbridge
rm ~/Library/LaunchAgents/com.toha.ccbridge.plist
```

### 4. Claude 项目技能与命令

Zotero 会在您的用户目录下创建 Claude 运行时根目录，通常类似：

```text
~/Zotero/agent-runtime/profile-.../
```

共享 Claude 项目资产位于：

```text
CLAUDE.md
.claude/settings.json
.claude/skills/
.claude/commands/
```

每个 Claude 对话还会在运行时 `scopes/` 树下拥有自己的本地 `.claude` 文件夹，因此单个对话的本地覆盖不会泄漏到其他聊天。

### 模型与非 Anthropic 配置

Zotero 界面会加载 Claude Code 桥接服务提供的模型列表，并原样保留每个模型值，包括别名、明确的模型 ID、上下文窗口变体、自定义 provider 值和未来的模型系列。
聊天模型选择器会识别当前对话，因此模型发现使用与该回合相同的 `.claude/settings.local.json` 配置层级。
即使无法发现模型，模型首选项仍可编辑。
由 Claude Code 负责解析或拒绝所选模型值，并应用 provider 或代理配置。

---

## Antigravity 配置（Google 订阅用户）

Antigravity 模式在 Zotero 内以 Google 的 Antigravity CLI（`agy`）作为 Agent 运行。
它使用您自己的 Google 登录，因此您已有的 Google 计划（包括 Google 学生计划）就足够使用。
Antigravity 对话与其他对话显示在同一个历史列表中。

<div class="rtd-warning">
  <div class="rtd-admonition-title">免责声明</div>
  Antigravity 支持并非 Google 官方集成。
  如果您的账号因通过本插件使用而受到限制或封禁，插件作者不承担责任。
  作者认为风险较低，但请您自行斟酌使用。
</div>

### 它能做什么

- 使用与 Codex 和 Claude Code 相同的 Zotero 工具：阅读论文、搜索和阅读您的文库、搜索学术文献、撰写笔记、打标签、编辑元数据、导入和撤销。
- 用 `paper_digest` 总结论文，并用对话自己的模型阅读论文。
- 接受截图、图片和附加文件作为输入，并能看到它读取的图像裁剪和页面图像。
- 它自己的斜杠命令、您自己的 `agy` 技能以及插件的技能都会显示在 `/` 菜单中。
- 可以把之前的对话（包括 Antigravity 对话）作为过往对话附加。
- 对话可以从上次停下的地方继续，切换到**论文对话**再切回来之后也是如此。

### 1. 安装并登录 Antigravity CLI

从 Google 安装 Antigravity CLI（参见 [antigravity.google](https://antigravity.google)）。
然后打开终端，运行：

```bash
agy
```

并按提示完成登录。
只需要操作一次。

### 2. 在 Zotero 中添加 Antigravity

1. 打开 Zotero &rarr; **首选项** &rarr; **llm-for-zotero** &rarr; **Agent** 标签页。
2. 点击 **+ 添加运行时**，选择 **Antigravity** 并开启。
3. 在 **Connection** 下点击 **测试连接**。一切正常时，状态会显示 **Connected and signed in.**
4. 在输入框中点击 **Agent** / **Chat** 标签并选择 **Antigravity**。

设置项如下：

| 设置项 | 作用 |
|---|---|
| **Model** | Antigravity 使用的模型。列表读取自您安装的 `agy`；点击 **Refresh** 可重新加载。**Default** 表示使用 Antigravity 自己的选择。 |
| **Thinking** | 模型回答前的思考程度。可选项取决于模型。对话默认从 **Medium** 开始，因此常规的论文问题花在思考上的时间更少；更难的任务请选择 **High**，选择 **Default** 则使用 `agy` 自己的级别。 |
| **Permission level** | Antigravity 在行动前何时征求同意。它与对话中的权限标签是同一个设置。 |
| **Advanced** &rarr; **Antigravity CLI path** | 可选。如果 Zotero 找不到 `agy`，在此填写它的完整路径。 |

与其他运行时一样，您也可以在输入框中选择模型和思考程度。

### 权限级别

| 级别 | Antigravity 的行为 |
|---|---|
| **Default** | 编辑、命令和 Zotero 写入前都会询问。Zotero 读取无需询问。 |
| **Accept edits** | 编辑文件无需询问，执行命令、删除和 Zotero 写入前会询问。 |
| **Auto**（默认） | 大多数工具无需询问，只在删除前询问。 |
| **Plan** | 先做计划，修改任何内容前都会询问。 |
| **Full access** | 所有工具都无需询问，包括命令和文件修改，权限等同于您的电脑账户。开启前 Zotero 会请您确认。 |

Zotero 笔记写入遵循权限标签：在 **Auto** 或 **Accept edits** 下无需审阅卡片直接执行；在其他级别下需要您逐一批准。
会触及您电脑的 Zotero 工具（运行命令、文件访问、Zotero 脚本），在 **Full access** 以外的所有级别下都会先询问再执行。

### 插件如何适配 Antigravity

Antigravity 在几个方面与其他运行时不同。
为了让它稳定可靠，插件对它做了专门处理。
下面用通俗的话逐条说明。

- **由插件管理的配置档案。**
  Antigravity CLI 只允许模型使用一定大小预算内的工具。
  您自己的 Antigravity 插件和技能过去会占用这个预算，导致读取整篇论文等 Zotero 工具被悄悄丢弃。
  从 v3.9.21 起，插件用自己的配置启动 Antigravity，因此它能看到与 Codex 和 Claude Code 相同的 Zotero 工具。
  您自己的 Antigravity 插件、规则和设置在 Zotero 内不生效，登录状态不受影响。
  您自己的 `agy` 技能仍会被加载。
- **长结果会被完整读取。**
  Antigravity 只向模型展示长工具结果的开头和结尾。
  插件会要求它在回答前读取保存下来的完整结果，因此长论文的总结也会覆盖中间部分。
- **长期指令每个对话只发送一次。**
  Antigravity 在每个对话中只接收一次长期指令，只有指令变化时才会再次接收，这样消耗的 Token 更少。
- **读取时更少的权限提示。**
  读取 Zotero 数据文件夹中的文件，以及您附加到对话中的文件，不会征求同意。
  这些文件是您已经交给 Zotero 或对话的，逐个询问只会拖慢您。
- **完全访问在独立进程中运行。**
  Antigravity CLI 只有在以该方式启动时才能跳过所有权限提示。
  因此当您选择 **Full access** 时，插件会以该设置启动一个单独的 `agy` 进程，其他级别继续使用常规进程。
- **划词提问使用 API 模型。**
  [划词提问](#划词提问) 卡片需要快速、直接的模型调用，因此与 Claude Code 一样，它使用您模型列表中的 API 模型。
- **每个对话独立的 Zotero 工具。**
  每个 Antigravity 回合都会获得一个仅限该对话的插件 Zotero 工具连接。
  您无需编辑任何 Antigravity 配置文件。

### 如果无法使用

| 问题 | 解决方法 |
|---|---|
| **The Antigravity CLI (agy) was not found** | 安装 `agy`，并确认在终端中可以运行 `agy`。插件会在 `~/.local/bin`、`/opt/homebrew/bin`、`/usr/local/bin` 和 `/usr/bin`（Windows 上为 `%LOCALAPPDATA%\Programs\agy`）中查找。如果它在其他位置，请把完整路径填入 **Advanced** &rarr; **Antigravity CLI path**。 |
| `agy` 可以启动，但回复失败 | Antigravity 可能尚未登录。在终端中运行 `agy` 并登录，然后再次点击 **测试连接**。 |
| Antigravity 不使用 Zotero 工具 | 确认 **Agent** &rarr; **Zotero MCP** 中的 **Enable Zotero MCP tools for native Codex, Claude Code, and Antigravity turns** 已开启。 |
| v3.9.21 之前的 Antigravity 对话不记得之前的回合 | 该对话的消息仍保存在 Zotero 中，但 Antigravity 会在插件自己的配置档案上为它开启新会话。 |

---

## MinerU PDF 解析

**MinerU** 是一款先进的 PDF 解析引擎，可从 PDF 中提取高保真 Markdown，同时保留表格、公式、图表和复杂版式——这些内容在标准文本提取中往往会被破坏。

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/minerU.png" alt="MinerU PDF 解析结果截图" width="716" height="483" loading="lazy" decoding="async">
</figure>

解析结果会缓存在本地，并在后续对话中复用。启用 **Auto-parse newly added items** 后，新添加的 PDF 附件会在进入 Zotero 文库时发送给 MinerU 解析。如果不启用自动解析，也可以在 **Manage Files** 面板中手动解析选中或过滤后的 PDF。

MinerU 缓存是为 AI 准备的，不是第二套给人阅读的 PDF 界面。Zotero 仍然是阅读、标注和管理原始 PDF 的地方。MinerU 会生成模型更容易使用的结构化旁路材料：干净的 Markdown、章节范围、页码提示、表格、公式和提取出的图像资源。这样可以尽量不打扰原有 Zotero UI，同时为助手提供比普通 PDF 文本提取更好的论文上下文。

对于图像相关的问题，MinerU 充当定位每张图的索引，而模型实际看到的图像则是直接从原始 PDF 裁出的精准裁剪；详见[精准图像提取](#精准图像提取)。

### 启用方法

1. 打开 Zotero &rarr; **首选项** &rarr; **llm-for-zotero**。
2. 找到 **MinerU** 部分，勾选**启用 MinerU**。
3. 保持云端模式，或勾选 **Use local MinerU server** 使用本地模式。
4. 云端模式下，可选填入您自己的 MinerU API 密钥。
5. 本地模式下，运行自托管 `mineru-api` 服务；除非服务使用了其他地址，否则保持默认 Base URL `http://127.0.0.1:8000`。
6. 如果希望新导入的 PDF 自动解析，请勾选 **Auto-parse newly added items**。之后将 PDF 添加或导入 Zotero 文库，插件会通过 MinerU 解析新添加的 PDF 附件，并缓存结果供后续对话复用。

### 使用自有 API 密钥

MinerU 可通过内置 API 在没有密钥的情况下启动，但强烈建议配置个人密钥。内置 API 可能在 **2026 年 6 月 1 日** 之后不再受支持。

获取免费个人密钥：

1. 前往 [mineru.net](https://mineru.net) 注册账号。
2. 在账号设置中生成 API 密钥。
3. 将密钥粘贴到 Zotero &rarr; **首选项** &rarr; **llm-for-zotero** &rarr; **MinerU**。
4. 点击**测试连接**以验证。

提供个人 API 密钥后，插件将直接调用 `https://mineru.net/api/v4`。

### 使用本地 MinerU 服务

本地 MinerU 服务支持由 [@renyong18](https://github.com/renyong18) 在 [PR #152](https://github.com/yilewang/llm-for-zotero/pull/152) 中贡献。

本地模式会通过 `POST /file_parse` 将 PDF 发送到自托管 `mineru-api` 服务，并把返回的 ZIP 输出保存为与云端解析相同的本地缓存格式。默认 Base URL 为 `http://127.0.0.1:8000`。

**本地模式前置条件：**

1. 安装 MinerU 并运行 `mineru-api`；安装方式请参考 [MinerU 文档](https://github.com/opendatalab/MinerU)。
2. 确保所需模型已经下载。`mineru-api` 会在首次请求时懒加载模型，因此启动服务后第一次解析，或切换 backend 后第一次解析，通常会比稳定状态更慢。

本地设置中可以选择 `Backend`：

- `pipeline`（默认）— 通用、多语言、对 CPU 更友好。
- `vlm` — 基于 VLM，对中英文文档准确率高，需要 GPU。
- `hybrid` — 较新的高准确率混合流程，支持多语言，需要本地算力。

`Test Connection` 只检查服务进程是否在 `/health` 响应；它不能保证所有模型已经预热完成。

**自动启动和停止服务**（由 [@AkimioJR](https://github.com/AkimioJR) 在 [#530](https://github.com/yilewang/llm-for-zotero/pull/530) 中贡献）：

- 输入启动服务的命令，例如 `mineru-api`。
- 插件在解析 PDF 时启动服务。
- 空闲一段时间后，插件会停止服务，以释放内存和显存。默认时间为 10 分钟。
- 首选项中会显示服务状态，并提供 **Start** 和 **Stop** 按钮。
- 退出 Zotero 时，服务也会停止。

使用默认 `127.0.0.1` 地址时，PDF 会留在本机。如果您把 Base URL 改为局域网或远程服务器，PDF 会被发送到该服务器。

**暂停 / 取消限制：** `mineru-api` 没有提供取消或 DELETE 端点，只提供 `POST /file_parse`、`POST /tasks`、`GET /tasks/{id}`、`GET /tasks/{id}/result` 和 `GET /health`。点击 Pause 后，插件会暂停队列并中止 HTTP 等待，但服务器上已经开始的解析仍会继续运行直到结束，GPU/CPU 计算不会立刻停止。如果需要立即中止，例如想立刻切换 backend，请自行重启 `mineru-api` 进程。

### 管理 MinerU 缓存

**MinerU** 首选项标签页包含 **Manage Files** 面板，用于维护已解析的 PDF 缓存：

- 按文集、标签、标题、作者、年份和添加日期浏览已缓存与未缓存的 PDF。
- 对所有可见文件、过滤后的文件或选中的文件开始解析。
- 当元数据或文件发生漂移时，修复本地 MinerU 缓存和已同步的缓存包。
- 从管理器中删除全部、过滤后、选中或单个条目的缓存。
- 使用标签过滤器，包括 Zotero 自动标签，选择哪些论文参与批量操作。

自动缓存管理是事件驱动的。插件监听 Zotero 条目添加事件，识别普通论文条目下的 PDF 附件或独立 PDF 附件，并在处理前短暂等待，让 Zotero 完成文件导入。如果 Zotero 条目已经出现，但 PDF 文件路径或父条目的附件列表还没准备好，队列会按短延迟重试，而不是立刻判定失败。已删除的附件会从队列移除，已经有缓存的 PDF 会被跳过。

自动队列和批量解析使用同一套过滤规则。它会跳过已经有本地 MinerU 缓存或可用同步包的 PDF，避免重复入队，并通过 MinerU 状态点显示 ready、processing 或 failed。普通元数据修改不会反复重解析已经完成的 PDF；modify 事件主要用于恢复正在处理、失败或文件尚未就绪的情况。

解析成功后，插件会在 Zotero 数据目录下的 `llm-for-zotero-mineru/<attachmentId>/` 写入缓存。核心文件包括 `full.md`、`manifest.json`、`content_list.json`、提取出的图像等资源，以及记录来源的 `_llm_source.json`。`manifest.json` 是为 AI 访问设计的：它把章节标题映射到字符范围、页码提示和章节级图表，让 Agent 可以按问题读取 `full.md` 中相关片段，而不是每次都加载整篇论文。

写入 MinerU 缓存后，插件会清理该 PDF 旧的内存文本缓存。下一次提问会使用解析质量更好的文本。
当某个回合指明了一篇论文时，论文阅读会保留该论文的 MinerU Markdown。

高级解析过滤器可以在自动解析或批量解析前跳过文件：

- **Skip files over N pages** 控制 Start All、Start Filtered、Start Selected 和自动解析使用的最大页数。默认值为 100 页。
- **Exclude PDFs by Filename** 支持逗号分隔的子字符串，或用 `/slashes/` 包裹的正则表达式，可用于排除翻译副本、补充材料或其他不希望自动解析的文件。

如果启用 **Sync MinerU cache with Zotero file sync**，插件可以创建包含 `full.md`、`manifest.json`、`content_list.json` 和提取资源的配套 ZIP 附件。同步是可选功能，默认关闭。已有本地缓存只会在您从 MinerU 标签页主动请求时同步；同步包也可以在需要时恢复缺失的本地缓存。修复流程会验证同步包的元数据和内容哈希，清理同一来源 PDF 的重复同步包，移除孤立的本地缓存，并从可用的同步 ZIP 中恢复本地缓存文件夹。

### 精准图像提取

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/figure_extraction.png" alt="直接从 PDF 原始页面检测并裁剪的图像，每张以红框标出" width="1144" height="1968" loading="lazy" decoding="async">
</figure>

当 Agent 模式回答关于某张图的问题，或保存讨论该图的笔记时，它会**直接从原始 PDF 中裁剪出精准的高分辨率图像**，仅将 MinerU 缓存用作索引。
只需提问 *"图 3 展示了什么？"*，Agent 便会从 MinerU 解析中定位该图，从原始 PDF 页面裁出干净的图像，并连同图注和各子图一起进行解读。

这与[图表解读](#图表解读)不同——后者由您自己截图。
在这里，Agent 会替您查找并裁剪图像，而保存图像到笔记时嵌入的也正是这些裁剪结果。

| 步骤 | 说明 |
|---|---|
| **以 MinerU 为索引** | MinerU 解析提供图像标签、图注和页码提示。 |
| **从 PDF 裁剪** | 图像直接从原始 PDF 页面裁出，而非使用 MinerU 自身的图片，因此标签和子图保持清晰。 |
| **缓存与复用** | 每张裁剪图都会针对 PDF 计算指纹，并被后续问答和笔记复用；当源文件变化时缓存会自动修复。 |
| **嵌入笔记** | 保存图像笔记时，会以 `![Figure N](…)` 形式嵌入裁剪图，并自动作为 Zotero 附件导入。 |

**须知：**

- **无需配置。** 裁剪由插件按平台下载并管理的小型提取运行时生成，您无需自行安装 Python 或任何其他工具。
- **只提取图像，不含表格。** 表格会从 MinerU 解析中以结构化 Markdown 文本读取，因此图像提取会刻意跳过表格。
- **需要 MinerU 缓存。** 图像提取需先由 MinerU 解析该论文。若无缓存，Agent 会回退到仅使用图注和上下文文本，并明确告知无法提取图像。
- **图像直接出现在回答中。** 从 v3.9.22 起，回答可以把论文图像直接插入正文。
- **每个运行时都能看到图像。** Claude Code、Codex 和 Antigravity 能看到它们读取的图像裁剪和页面图像，而不只是文字。
- **裁剪更干净。** 裁剪图包含完整的图像，不带页眉或正文。检测能找到位于图像旁边的图注、没有标点的图注以及画在边框内的图像，并会在分栏间隙处停止。Windows 上的裁剪也已正确。

<div class="rtd-tip">
  <div class="rtd-admonition-title">提示</div>
  图像处理由 <code>analyze-figures</code> 技能控制，该技能需要启用 <a href="#agent-模式beta">Agent 模式</a>。打开 <a href="#skills-技能系统">Skills</a> 门户可调整图像的定位、解读与嵌入方式。
</div>

---

## 隐私与数据流

- 标准服务商模式下，论文内容和用户消息会发送给您配置的模型服务商。
- 本地模型模式下，请求会发送到您配置的本地 OpenAI 兼容端点。
- WebChat 模式下，请求会通过浏览器扩展转发到 `chatgpt.com`、`chat.deepseek.com` 或 `gemini.google.com`。
- 云端 MinerU 模式下，被自动解析或手动解析选中的 PDF 会发送给 MinerU。
- 本地 MinerU 模式下，被自动解析或手动解析选中的 PDF 会发送到您配置的本地或远程 `mineru-api` 服务。
- 在 Codex App Server 和 Claude Code 模式下，请求会通过您本地安装的 `codex` 或 Claude Code 发送到 OpenAI 或 Anthropic。
- 在 Antigravity 模式下，请求会通过您本地安装的 `agy` 发送到 Google。
- 使用通用网页搜索时，搜索词和 Agent 读取的网址会发送到您选择的服务商：Tavily、AnySearch 或 DeepSeek。
- 学术文献搜索会将搜索词和论文标识符发送到 OpenAlex、arXiv、Europe PMC、Crossref 和 Semantic Scholar。
- 对话历史、缓存的论文上下文、文献库索引、使用统计和 Agent 保存的文件由插件存储在本地。
- [记忆](#记忆)文件存储在本地，其内容会作为每次对话的一部分发送给您的模型。
- 您通过 [Zotero MCP](#mcp-服务器) 连接的其他 AI 应用，会在您允许的工具范围内收到它们请求的文库内容。
- Agent 模式的写入操作会尽可能通过可审阅动作和会话内撤销机制处理。

---

## 故障排查

| 现象 | 检查项 |
|---|---|
| **测试连接失败** | 确认基础 URL、API 密钥、模型名称和服务商协议。 |
| **助手看不到论文** | 重新打开 PDF 标签页，然后发送新消息，让插件重建上下文。 |
| **WebChat 显示红点** | 保持所选的 ChatGPT、DeepSeek 或 Gemini 标签页打开，并确认最新版 Sync for Zotero 扩展已加载。 |
| **Gemini WebChat 在发送前被拒绝** | 同时更新 llm-for-zotero 与 Sync for Zotero，重新加载 `gemini.google.com/app`，并确认 Gemini 输入框已就绪。 |
| **Codex App Server 失败** | 运行 `codex login`，确认 `codex` 位于 `PATH` 中，然后再次点击**测试连接**。 |
| **Claude Code 模式卡住** | 查看 Claude Code 设置中的 **Bridge** 状态行，点击 **Open log**，然后点击 **Restart bridge**。详见 Claude Code 配置中的“如果无法使用”。 |
| **网页搜索不可用** | 在**首选项** &rarr; **Agent** &rarr; **Web search** 中测试所选服务商。网页搜索只在 Agent 对话中可用，WebChat、Codex 和 Claude Code 中不可用。 |
| **MinerU 解析失败** | 云端模式下添加个人 MinerU API 密钥；本地模式下确认 `mineru-api` 服务能在 `/health` 响应，然后重新尝试**测试连接**。 |
| **其他 AI 应用无法连接 Zotero** | 保持 Zotero 打开，然后在 **Agent** &rarr; **Zotero MCP** &rarr; **其他 AI 应用**中重新复制设置。重新生成 Token 后，仍使用旧 Token 的应用会断开连接。 |
| **文库搜索找不到以前能找到的论文** | 语义搜索已在 v3.9.23 中移除。请确认**自定义**中的**文献库索引**已开启，并[提交 Issue](https://github.com/yilewang/llm-for-zotero/issues) 说明您问了什么以及期望找到什么。 |

如果遇到 Bug 或难以判断的问题，请在 GitHub 上 [提交 Issue](https://github.com/yilewang/llm-for-zotero/issues)。

---

## 路线图

- [x] Agent 模式（beta）
- [x] MinerU PDF 解析
- [x] GitHub Copilot 认证
- [x] WebChat 模式（ChatGPT、DeepSeek 和 Google Gemini 网页同步）
- [x] 独立窗口模式（[#78](https://github.com/yilewang/llm-for-zotero/issues/78)）
- [x] 文件笔记（Obsidian、Logseq、任意 Markdown 目录）
- [x] Claude Code 集成
- [x] Codex App Server 集成
- [x] 自定义技能
- [x] 本地 MinerU 支持
- [x] 跨设备同步（MinerU 缓存）
- [x] Agent 记忆系统
- [ ] 多设备对话历史同步

---

## 社区插件

- [Canvas Chat](https://github.com/ForsakenDelusion/zotero-canvas-chat)（作者 [@ForsakenDelusion](https://github.com/ForsakenDelusion)）提供可视化的阅读画布，您可以从论文对话或 PDF 摘录中分出分支，并把选中的路径保存为 Zotero 笔记。
  它复用 LLM-for-Zotero 的对话控件和当前对话的模型。
  LLM-for-Zotero 的更新可能影响其兼容性。
- [Paper Translate for Zotero](https://github.com/Woif-sha/paper-translate-for-zotero)（作者 [@Woif-sha](https://github.com/Woif-sha)）在 Zotero 阅读器中把选中的文字翻译成中文。
  它读取 LLM-for-Zotero 生成的 MinerU Markdown 作为论文上下文，也可以在论文未解析时翻译选中或粘贴的文字。
  它可以使用与 LLM-for-Zotero 相同的本地 Codex CLI 登录，也可以使用 API 密钥。

这些第三方插件由各自的作者维护。
如果您开发了与 LLM-for-Zotero 配合使用的插件，欢迎[提交 Issue](https://github.com/yilewang/llm-for-zotero/issues) 或 PR，将它列在这里。

---

## 常见问题

**是否免费使用？**

是的，插件完全免费且开源（AGPL v3）。您只需为调用所选服务商的 API 付费。使用 Codex App Server 时，ChatGPT Plus 订阅用户无需单独 API 密钥。

**是否支持本地模型？**

支持——任何提供 OpenAI 兼容 HTTP API 的模型均可使用，包括通过 [Ollama](https://ollama.ai/)、[LM Studio](https://lmstudio.ai/)、[vLLM](https://docs.vllm.ai/) 等工具本地部署的模型。在设置中填写本地 API 地址和模型名称即可。

**我的数据是否会用于训练模型？**

插件本身不会训练模型。数据处理取决于您选择的后端：配置的 API 服务商、本地模型、WebChat、Codex、Claude Code 或 MinerU。

**能否同时使用多个模型？**

可以。配置最多 10 个服务商组，每组包含多个模型，通过模型选择器在对话中随时切换。

**上下文检索是如何工作的？**

首条消息会加载论文全文作为上下文，后续问题使用**混合检索**（BM25 + 嵌入向量搜索）并结合多样性优化，定位最相关段落，保持响应快速准确。

**如何报告 Bug 或提交功能请求？**

请在 GitHub 上 [提交 Issue](https://github.com/yilewang/llm-for-zotero/issues)。

---

## 贡献与支持

欢迎贡献！无论是 Bug 反馈、功能请求还是 Pull Request——欢迎在 [GitHub](https://github.com/yilewang/llm-for-zotero) 上提交 Issue 或 PR。

如果本插件对您有帮助，欢迎：
- 在 [GitHub](https://github.com/yilewang/llm-for-zotero) 上给个 Star ⭐
- [请我喝杯咖啡](https://buymeacoffee.com/yat.lok)
- 通过支付宝扫码捐赠：


<figure class="rtd-doc-figure rtd-doc-figure--qr">
  <img src="/images/llm-for-zotero/alipay.png" alt="支付宝捐赠二维码" width="200" height="221" loading="lazy" decoding="async">
</figure>

---

## Star 趋势

[![Star History Chart](https://api.star-history.com/image?repos=yilewang/llm-for-zotero&type=date&legend=top-left)](https://www.star-history.com/?repos=yilewang%2Fllm-for-zotero&type=date&legend=top-left)
