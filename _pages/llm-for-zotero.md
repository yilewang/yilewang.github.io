---
layout: docs
title: "llm-for-zotero: A Research Agent System for your Zotero Library"
permalink: /llm-for-zotero/manual/
author_profile: false
lang: en
lang_alt: /llm-for-zotero/manual/zh/
---

<h1 id="overview">llm-for-zotero: A Research Agent System for your Zotero Library</h1>

<div class="rtd-badges">
  <a href="https://www.zotero.org"><img src="https://img.shields.io/badge/Zotero-Supported-green?style=flat-square&logo=zotero&logoColor=CC2936" alt="Zotero supported"></a>
  <a href="https://github.com/windingwind/zotero-plugin-template"><img src="https://img.shields.io/badge/Using-Zotero%20Plugin%20Template-blue?style=flat-square&logo=github" alt="Using Zotero Plugin Template"></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL_v3-blue.svg?style=flat-square" alt="AGPL v3"></a>
  <a href="https://github.com/yilewang/llm-for-zotero/releases"><img src="https://img.shields.io/github/v/release/yilewang/llm-for-zotero?style=flat-square" alt="Latest release"></a>
  <a href="https://github.com/yilewang/llm-for-zotero/stargazers"><img src="https://img.shields.io/github/stars/yilewang/llm-for-zotero?style=flat-square" alt="GitHub Stars"></a>
  <a href="https://github.com/yilewang/llm-for-zotero/releases"><img src="https://img.shields.io/github/downloads/yilewang/llm-for-zotero/total?style=flat-square" alt="GitHub Downloads"></a>
  <a href="https://buymeacoffee.com/yat.lok"><img src="https://img.shields.io/badge/Support-Buy%20Me%20A%20Coffee-FF813F?style=flat-square&logo=buy-me-a-coffee&logoColor=white" alt="Buy Me A Coffee"></a>
  <a href="https://yilewang.github.io"><img src="https://img.shields.io/badge/website-yilewang.github.io-informational?style=flat-square&logo=github" alt="Personal website"></a>
</div>

<p style="margin: 4px 0 20px; font-size: 0.9em;">📖 <a href="/llm-for-zotero/manual/zh/"><strong>中文版使用手册</strong></a></p>

<p style="text-align:center;">
  <img src="/images/llm-for-zotero/label.png" alt="LLM for Zotero logo: a brain icon merged with the Zotero shield" style="max-width:512px; display:block; margin:0 auto;">
</p>

**llm-for-zotero** brings Large Language Models into the Zotero reader, so you can ask questions, summarize papers, inspect figures, compare sources, and save notes without leaving your library. It works with standard API providers, local OpenAI-compatible models, WebChat, Codex App Server, Claude Code, and Antigravity.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/demo.png" alt="Screenshot of the llm-for-zotero sidebar inside the Zotero PDF reader" width="1600" height="1200" loading="lazy" decoding="async">
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/overview.jpg" alt="Second screenshot of the llm-for-zotero assistant inside Zotero" width="1600" height="1144" loading="lazy" decoding="async">
</figure>

<div class="rtd-feature-grid">
  <a class="rtd-feature-card" href="#grounded-answers-with-citation-navigation">
    <strong>Grounded Paper Chat</strong>
    <p>Ask questions about any open PDF and jump from model citations back to the source passage.</p>
  </a>
  <a class="rtd-feature-card" href="#supported-providers--protocols">
    <strong>Multi-Provider Support</strong>
    <p>OpenAI, Anthropic, Gemini, DeepSeek, Moonshot, local OpenAI-compatible models, and more.</p>
  </a>
  <a class="rtd-feature-card" href="#webchat-setup-chatgpt-web-sync">
    <strong>WebChat</strong>
    <p>Use ChatGPT, DeepSeek, or Google Gemini through the browser with Sync for Zotero when you do not want a provider API key.</p>
  </a>
  <a class="rtd-feature-card" href="#agent-mode-beta">
    <strong>Agent Mode (Beta)</strong>
    <p>An agent that reads, searches, and organizes your library, and asks for your approval before it changes anything.</p>
  </a>
  <a class="rtd-feature-card" href="#task-progress-and-sources">
    <strong>Task Progress &amp; Sources</strong>
    <p>See which papers, passages, and web pages each answer used, and jump to the sentence that cites them.</p>
  </a>
  <a class="rtd-feature-card" href="#general-web-search">
    <strong>General Web Search</strong>
    <p>Research current public information, read source pages, and connect web evidence with papers in your Zotero library.</p>
  </a>
  <a class="rtd-feature-card" href="#mineru-pdf-parsing">
    <strong>MinerU PDF Parsing</strong>
    <p>Use cloud MinerU or a local mineru-api server for high-fidelity parsing that preserves tables, equations, figures, and complex layouts.</p>
  </a>
  <a class="rtd-feature-card" href="#precise-figure-extraction">
    <strong>Precise Figure Extraction</strong>
    <p>Ask about a figure and the agent crops it straight from the source PDF — sharp, accurate, and ready to embed in your notes.</p>
  </a>
  <a class="rtd-feature-card" href="#standalone-window-mode">
    <strong>Standalone Window</strong>
    <p>A full-sized chat window with grouped conversations and a side panel for side chats, past chats, and task progress.</p>
  </a>
  <a class="rtd-feature-card" href="#file-based-notes">
    <strong>File-Based Notes</strong>
    <p>Save research notes as Markdown files in Obsidian, Logseq, or any local notes folder with metadata, citations, and extracted figures.</p>
  </a>
  <a class="rtd-feature-card" href="#skills">
    <strong>Customizable Skills</strong>
    <p>8 built-in skills guide the agent's workflows for common tasks. Create your own with simple Markdown files.</p>
  </a>
  <a class="rtd-feature-card" href="#codex-setup-chatgpt-plus-subscribers">
    <strong>Codex & Claude Code</strong>
    <p>Use Codex through the local app-server runtime, or run experimental Claude Code conversations. The plugin starts the Claude Code bridge for you.</p>
  </a>
  <a class="rtd-feature-card" href="#memory">
    <strong>Memory</strong>
    <p>Every runtime reads the same notes about you, your instructions, and your library at the start of each chat.</p>
  </a>
  <a class="rtd-feature-card" href="#writing-in-notes">
    <strong>Writing in Notes</strong>
    <p>Select text in a Zotero note to rewrite, expand, or proofread it, and review the change as a word diff.</p>
  </a>
  <a class="rtd-feature-card" href="#mcp-server">
    <strong>Zotero MCP</strong>
    <p>Connect Cursor and other AI apps to your library through the plugin's local MCP server.</p>
  </a>
</div>

---

## What's New

The latest release is below, taken from its GitHub release notes.
For every earlier version, see the [releases on GitHub](https://github.com/yilewang/llm-for-zotero/releases).

{% include llm-for-zotero-latest-release.html lang="en" %}

Thanks to [@jianghao-zhang](https://github.com/jianghao-zhang) and [@boltma](https://github.com/boltma) for major contributions to the Codex App Server, Claude Code, and file upload workflows.

---

## Demo Video

Watch how to conduct a literature review in Library chat with the llm-for-zotero agent.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video controls playsinline preload="metadata" width="1600" height="1524" aria-label="Demo: a literature review in Library chat" src="https://github.com/user-attachments/assets/c3c80e9c-a8cd-487f-9b1c-49ff717f514c">
    Your browser does not support embedded video.
    <a href="https://github.com/user-attachments/assets/c3c80e9c-a8cd-487f-9b1c-49ff717f514c">Watch the demo video directly.</a>
  </video>
  <figcaption>If the video does not play here, <a href="https://github.com/user-attachments/assets/c3c80e9c-a8cd-487f-9b1c-49ff717f514c">open the demo video directly</a>.</figcaption>
</figure>

## Quick Start

1. Download the latest `.xpi` file from the [Releases page](https://github.com/yilewang/llm-for-zotero/releases).
2. In Zotero, open `Tools` &rarr; `Plugins` &rarr; gear icon &rarr; **Install Plugin From File**, then select the `.xpi`.
3. Restart Zotero.
4. Open `Preferences` &rarr; `llm-for-zotero`, choose a provider, enter the base URL, key, and model, then click **Test Connection**.
5. Open a PDF in Zotero and click the LLM Assistant icon in the right-hand toolbar.

If you do not want to use a provider API key, start with [WebChat](#webchat-setup-chatgpt-web-sync), or use a subscription you already have through [Codex App Server](#codex-setup-chatgpt-plus-subscribers), [Claude Code](#claude-code-setup-experimental), or [Antigravity](#antigravity-setup-google-subscribers).

## Requirements

- Zotero
- A model backend: provider API key, local OpenAI-compatible model, WebChat, Codex App Server, Claude Code, or Antigravity.
- A Chromium-based browser for WebChat mode.
- Node.js 18+ for npm-based Codex CLI installation and for Claude Code mode. The macOS Codex cask does not require a separate Node.js install.
- The Antigravity CLI (`agy`), installed and signed in, for Antigravity mode.
- For general web search in Agent Mode: a Tavily key, an official DeepSeek model profile, or AnySearch (no key needed).
- A personal MinerU API key or a local `mineru-api` server is recommended if you enable MinerU parsing.

## Choose Your Setup

| Goal | Recommended path | API key required? |
|---|---|---|
| Use OpenAI, Gemini, DeepSeek, Moonshot, or another provider | Configure an API provider in Zotero preferences | Yes |
| Use a local model | Connect any OpenAI-compatible local HTTP API | Usually no |
| Use ChatGPT, DeepSeek, or Google Gemini in the browser | [WebChat](#webchat-setup-chatgpt-web-sync) with the Sync for Zotero extension | No provider API key |
| Use Codex models with ChatGPT Plus | [Codex App Server](#codex-setup-chatgpt-plus-subscribers) | No separate API key |
| Use Claude Code inside Zotero | [Claude Code bridge](#claude-code-setup-experimental) | Claude Code auth |
| Use a Google account or Google student plan | [Antigravity](#antigravity-setup-google-subscribers) | `agy` sign-in |
| Research current public web information | [General web search](#general-web-search) in Agent Mode with Tavily, AnySearch, or DeepSeek | Tavily key, DeepSeek key, or none for AnySearch |
| Improve PDF extraction for tables, equations, and figures | [MinerU PDF parsing](#mineru-pdf-parsing) | Personal MinerU key recommended |

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/webchat-gemini-provider.png" alt="AI Providers settings showing API, Codex CLI, and browser-extension access paths, including WebChat for DeepSeek, ChatGPT, and Google Gemini" width="1468" height="1192" loading="lazy">
  <figcaption>Choose the access path that matches your account: API Key for provider APIs, Codex CLI for Codex Direct, or Browser extension for WebChat. The WebChat provider offers DeepSeek, ChatGPT, and Google Gemini without a provider API key.</figcaption>
</figure>

---

## Installation

1. **Download the latest `.xpi` release**
   Go to the [Releases Page](https://github.com/yilewang/llm-for-zotero/releases) and download the latest `.xpi` file.

2. **Install the add-on in Zotero**
   Open Zotero &rarr; `Tools` &rarr; `Plugins` &rarr; click the gear icon &rarr; **Install Plugin From File** &rarr; select the `.xpi` file.

3. **Restart Zotero**
   Restart Zotero to complete the installation. The plugin automatically checks for future updates on startup.

<div class="rtd-tip">
  <div class="rtd-admonition-title">Tip</div>
  llm-for-zotero supports Zotero.
</div>

---

## Configuration

Open **Preferences** &rarr; navigate to the **llm-for-zotero** tab.

1. Select your **Provider** (e.g. OpenAI, Gemini, DeepSeek).
2. Paste your **API Base URL**, **secret key**, and **model name**.
3. Click **Test Connection** to verify.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/model_setting.mp4" poster="/images/llm-for-zotero/model_setting.jpg" width="1280" height="904" muted loop playsinline preload="none" aria-label="Provider and model configuration"></video>
</figure>

### Choosing a Model

The model field is a search box.
Type part of a name to filter the provider's model list, then pick a model with the arrow keys and Enter, or click it.
To use a model that is not in the list, pick the **Use "…"** row.
A **Customized** provider, with your own base URL, gets the model list too.
Click **Refresh** to load the provider's latest models.
If the list fails to load, the model row says why, for example a wrong key, a rate limit, or a timeout.

### OpenAlex API Key

The Agent searches and reads scholarly literature through OpenAlex.
OpenAlex limits requests that come without a key, so a free key helps if you search often.
Open **Preferences** &rarr; **llm-for-zotero** &rarr; **OpenAlex** (after **Web search**), paste your key, and click **Test connection**.
The key is optional.
The plugin sends it only in a request header, never in the URL.
When OpenAlex rate-limits you and you have no key, the Agent tells you that a key raises the limit.

### Supported Providers & Protocols

Preset providers include **OpenAI**, **Gemini**, **Anthropic**, **MiniMax**, **GLM**, **DeepSeek**, **Grok**, **Qwen**, **Kimi**, and **GitHub Copilot**. You can also add any customized OpenAI-compatible HTTP endpoint, including Ollama, LM Studio, vLLM, or a remote proxy.

The plugin natively supports these provider protocols:

| Protocol | Description | Main capabilities |
|---|---|---|
| `responses_api` | OpenAI-style Responses APIs | Streaming, tool calls, file uploads, multimodal inputs, reasoning |
| `openai_chat_compat` | OpenAI-compatible chat/completions APIs | Tool calls and multimodal inputs without direct file upload |
| `anthropic_messages` | Anthropic Messages API | Streaming, tool calls, multimodal inputs |
| `gemini_native` | Google Gemini API | Streaming, tool calls, multimodal inputs |
| `codex_responses` | Codex App Server / Codex Auth (Legacy) | Codex conversations for ChatGPT Plus subscribers without a separate API key |
| `web_sync` | WebChat bridge for ChatGPT / DeepSeek / Google Gemini | Browser-extension relay without provider API keys |

### Supported Models (Examples)

| API URL | Model | Reasoning Levels | Notes |
|---|---|---|---|
| `https://api.openai.com/v1/responses` | gpt-5.4 | default, low, medium, high, xhigh | PDF uploads supported |
| `https://api.openai.com/v1/responses` | gpt-5.4-pro | medium, high, xhigh | PDF uploads supported |
| `https://api.deepseek.com/v1` | deepseek-chat | default | |
| `https://api.deepseek.com/anthropic` | deepseek-v4-flash | default | |
| `https://generativelanguage.googleapis.com` | gemini-3-pro-preview | low, high | |
| `https://generativelanguage.googleapis.com` | gemini-2.5-flash | medium | |
| `https://generativelanguage.googleapis.com` | gemini-2.5-pro | default, low, high | |
| `https://api.moonshot.ai/v1` | kimi-k2.5 | default | |

You can also set up **multiple providers**, each with multiple models for different tasks, such as a multimodal model for figures and a text model for summaries. Cross-check answers across models when you want broader coverage.

### Advanced: Reasoning Levels & Hyperparameters

You can set different reasoning levels per model in the conversation panel, such as `default`, `low`, `medium`, `high`, and `xhigh`, depending on model support. You can also adjust hyperparameters like `temperature` and `max_tokens_output` for more creative or more deterministic responses.

---

## Usage Guide

1. **Open any PDF** in the Zotero reader.
2. **Click the LLM Assistant icon** in the right-hand toolbar to open the sidebar.
3. **Type a question** such as *"What is the main conclusion of this paper?"*

On the first message, the model loads the full paper content as context. Follow-up questions use focused retrieval from the same paper, keeping the conversation fast and relevant.

### Conversation Modes

The plugin supports multiple conversation contexts:

| Mode | Description |
|---|---|
| **Paper chat** | Chat about a specific open PDF. Context is drawn from that paper. |
| **Library chat** | Library-wide chat, not tied to any specific paper. |

An open Zotero note works like a PDF tab: the regular chat sits beside it and carries the note as context.
See [Writing in Notes](#writing-in-notes).
The separate **Note chat** was removed in v3.9.23, and your old note chats moved to the matching paper or library history.

### Interface Controls

- **Runtime menu** — the **Agent** / **Chat** chip in the message box picks plain chat, the built-in Agent, or an added runtime such as Codex, Claude Code, or Antigravity. See [Agent Mode](#agent-mode-beta).
- **Model selector** — switch between configured models mid-conversation.
- **Reasoning selector** — choose the reasoning level for the current request. When there is no room for the model name or the level, icons replace the text; a collapsed level shows a gauge.
- **Fast speed** — on Codex and Claude Code, turn on **Fast** from the effort menu for faster output, billed as extra usage. A bolt shows while it is on. See [Codex Setup](#codex-setup-chatgpt-plus-subscribers) and [Claude Code Setup](#claude-code-setup-experimental).
- **Text size** — the **Text size** button sits beside Send in every message box. `Cmd/Ctrl` + `=`, `-`, and `0` also work while a panel is focused.
- **Message text** — the message box's **More** menu has a folded **Advanced** section under **Text size**. It offers the **Compact**, **Default**, and **Airy** spacing presets, line, paragraph and word spacing, the message font, and **Reset all**. Changes there and in **Settings** stay in step.
- **More button** — it appears beside Send when you hover over it.
- **Auto-scroll** — automatically scrolls to the latest message.
- **Token usage** — real-time display of input, output, and reasoning tokens consumed.
- **Edit a sent prompt** — click **Edit**, next to **Copy** under your prompt. Clicking the prompt itself lets you select and copy its text.
- **Answer footer** — **Copy** and **Note** are always shown; **Fork**, **Delete**, and **Expand** are under **More**.
- **Resize the message box** — it grows with your text, up to 40% of the window. In the sidebar, drag the arc that appears at the message box's outer corner to resize the chat area.

---

## Grounded Answers with Citation Navigation

When you ask a question, the model generates answers grounded in the paper's content. Citation labels stay conservative until page locations are verified; click a verified citation or quote-based citation to jump back to the matching Zotero passage.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/citation_jump.mp4" poster="/images/llm-for-zotero/citation_jump.jpg" width="1080" height="662" muted loop playsinline preload="none" aria-label="One-click jump from an AI citation to the paper source"></video>
</figure>

---

## Paper Summarization

Get a concise summary of any paper in seconds. The summary is generated from the full text of the open PDF, and you can customize the prompt to focus on methodology, results, implications, or anything else.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/summarize.mp4" poster="/images/llm-for-zotero/summarize.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="Instant paper summary in the sidebar"></video>
</figure>

---

## Selected Text Explanation

Select any complex paragraph or technical term in the PDF and ask the model to explain it. You can add up to **5 pieces of context** from the paper or previous answers to refine the explanation.

An optional pop-up automatically suggests adding selected text to the chat. This can be disabled in settings if you prefer manual control.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/text.mp4" poster="/images/llm-for-zotero/text.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="Selected text being explained by the model"></video>
</figure>

---

## Inline Ask

Inline Ask lets you ask about a selection right on the PDF page, without opening the sidebar.
Select text in a PDF, then click **Inline Ask** next to **Add Text**.
A card opens next to the selection, in place of Zotero's selection popup.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/assets/llm-for-zotero/inline.mp4" poster="/images/llm-for-zotero/inline_ask.jpg" width="1280" height="720" muted loop playsinline preload="none" aria-label="Inline Ask explaining a selection, then saving the answer as an annotation"></video>
  <figcaption>Ask about a selection in a card on the page, then save the answer as an annotation.</figcaption>
</figure>

### Asking

- Type your own question, or click a quick prompt: **Explain**, **Define terms**, or **Translate**.
- Right-click a quick prompt to edit, delete, or add prompts.
- The answer streams into the card, and you can ask follow-up questions.
- Select text in an answer to copy it, or click **Quote** to ask a follow-up about that part.
- The card has its own model and effort choice, separate from the sidebar.

### Moving and Sizing the Card

- Drag the card by its blank margins to move it, and drag any corner to resize it.
- Set the text size from the **More** menu, or with `Cmd/Ctrl` + `=`, `-`, and `0`.
- Press `Escape` anywhere in the reader to close the card, or use the close button that shows in the card's corner when you hover over it.

### Keeping an Answer

- **Save as annotation** highlights the selection in the color you pick.
  The answer becomes the annotation's comment, and you can edit it before you save.
- **Continue in sidebar** opens a new paper chat that holds the card's questions and answers.
  The chat shows in History like any other chat.

Inline Ask runs on an API model from your model list.
When the chat uses Claude Code or Antigravity, the card still uses an API model.
The paper's text travels inside the conversation itself, so it reaches every provider and relay.

---

## Figure Interpretation

Take a screenshot of any figure, chart, or diagram and ask the model to interpret it. The plugin supports up to **10 screenshots** at a time.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/screenshot.mp4" poster="/images/llm-for-zotero/screenshot.jpg" width="960" height="698" muted loop playsinline preload="none" aria-label="Screenshot-based figure interpretation"></video>
</figure>

<div class="rtd-tip">
  <div class="rtd-admonition-title">Tip</div>
  For best results with figures, use a multimodal model that supports image inputs, such as a current GPT, Gemini, or Claude model.
</div>

---

## Cross-Paper Comparison

Open multiple papers in different tabs and compare them side by side. Type **`/`** in the chat input to cite another open paper as additional context. You can reference **up to 10 papers** in a single conversation, enabling rich cross-paper analysis.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/multi.mp4" poster="/images/llm-for-zotero/multi.jpg" width="960" height="698" muted loop playsinline preload="none" aria-label="Cross-paper comparison using the slash command"></video>
</figure>

---

## External Document Upload

Upload documents from your local drive as additional context. Supported formats include **PDF**, **DOCX**, **PPTX**, **TXT**, and **Markdown**.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/upload_files.mp4" poster="/images/llm-for-zotero/upload_files.jpg" width="960" height="698" muted loop playsinline preload="none" aria-label="External file upload for additional context"></video>
</figure>

---

## Save to Notes

Save any answer or selected text directly to your **Zotero notes** with one click. This integrates seamlessly with your existing note-taking workflow — no copy-pasting required.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/save_notes.mp4" poster="/images/llm-for-zotero/save_notes.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="Model answers saved to Zotero notes"></video>
</figure>

A saved answer includes the prompt you asked by default.
To save only the answer, turn off **Include your prompt when saving a response as a note** in **Settings** &rarr; **Customization**.
The answer then gives the note its title.

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/d9045534-428d-45eb-86fa-e3f8cb768cbe" alt="Customization settings with the option to include your prompt when saving a response as a note" width="595" height="379" loading="lazy">
</figure>

---

## Writing in Notes

Since v3.9.21, a Zotero note is a place to write with AI.
You can edit a selection right inside the note, and the chat beside the note reads the note as it is now.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="https://github.com/user-attachments/assets/6fbcc3ac-10fb-423d-ab22-826d364f32a4" alt="The inline writing popup over a selection in a Zotero note, showing a word diff of the rewrite" width="828" height="379" loading="lazy">
  <figcaption>Select text in a note to rewrite it, then review the change as a word diff.</figcaption>
</figure>

### Inline Writing Popup

Select text in a note to open a small writing popup.
It works in the library's note pane and in a note opened in its own tab.

- Click **Rewrite**, **Expand**, or **Proofread**, or type your own instruction. You can edit these shortcuts.
- The answer shows as a red and green word diff of your selection.
- **Replace** changes exactly the words you selected, even when the same words appear elsewhere in the note.
- **Insert below** adds the answer under your selection.
- `Cmd/Ctrl` + `Z` undoes either one.
- Rewriting bulleted or numbered items keeps them in the same list, with the same nesting and numbering.
- **Ask in sidebar** puts your selection into the chat beside the note for your next message.
- The popup shows the model and reasoning effort it answers with, and you can change them there.
- If you close the popup, it reopens on the same text.

The popup needs an API model from your model list, as [Inline Ask](#inline-ask) does.

### Chatting Beside a Note

- If the note belongs to a paper, you can switch between **Paper chat** and **Library chat**. A standalone note uses **Library chat**.
- The open note appears as a chip in the chat, next to the paper's chip. The chip follows what you type and goes with every message, so the model reads the note as it is now.
- Remove the chip to leave that note out. You can also remove the paper's PDF from **Paper chat** while its note is open.
- The same chip shows in a separate chat window opened from that note.
- In [Agent Mode](#agent-mode-beta), the agent can read and edit the attached note.
- The plugin saves the open note editor before an agent edit, a saved answer, or an undo, so your latest typing is not lost.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="https://github.com/user-attachments/assets/01b4e547-f80b-454d-8b29-281f98885c0a" alt="A Zotero note open beside the chat, with the note attached to the chat as a chip" width="1222" height="730" loading="lazy">
  <figcaption>An open note works like a PDF tab, with the regular chat beside it.</figcaption>
</figure>

---

## Conversation History & Export

Conversations are **automatically saved** locally and associated with the paper you're reading. You can:

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/save_chat.mp4" poster="/images/llm-for-zotero/save_chat.jpg" width="960" height="754" muted loop playsinline preload="none" aria-label="Conversation export to Zotero notes"></video>
</figure>

- Browse past conversations from the history panel. History lists every saved chat, in the panel and in the standalone window's sidebar, and loads one page at a time.
- **Export entire conversations** to Zotero notes in Markdown format.
- Exported notes include selected text, screenshots, and properly rendered LaTeX equations.

---

## Usage Statistics

Open **Zotero Settings/Preferences** &rarr; **llm-for-zotero** &rarr; **Usage** to review activity recorded by the plugin.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/usage/usage-statistics.png" alt="Usage Statistics panel in llm-for-zotero showing Paper chat and Library chat totals, a question activity heatmap, and a daily token chart" width="1240" height="1144" loading="lazy">
  <figcaption>The Usage tab summarizes Paper chat and Library chat activity over time while keeping the underlying statistics in your local Zotero database.</figcaption>
</figure>

Use **Overview**, **Paper chat**, and **Library chat** to move between the combined dashboard and scope-specific details.
The **7d**, **30d**, and **All** controls filter the summary, daily token chart, model breakdown, and detail lists; the activity heatmap continues to show the available history, up to one year.

- **Overview** shows question totals, distinct papers and conversations, input/output token totals, a questions-or-papers activity heatmap, tokens per day, and a model breakdown that identifies the provider or runtime and the paper/library split.
- **Paper chat** lists the papers you asked about most, with question and token totals.
- **Library chat** lists the heaviest conversations, with their question and token totals.

The panel reports token usage only and does not estimate monetary cost.
For conversations from before the Usage tab existed, question and paper activity is reconstructed from stored messages, while token totals are clearly labeled as estimates derived from the stored prompt size and assistant text, including stored reasoning.
If a provider does not report tokens, the panel marks those turns as unreported or shows an em dash with an explanation instead of treating them as zero.
WebChat turns are excluded from both live statistics and historical reconstruction.

Usage statistics remain in your own Zotero database and are not sent elsewhere by this panel.
**Export CSV** saves the recorded rows for the selected time range, while **Reset statistics** permanently clears all usage rows without deleting conversations, notes, or papers.
Historically reconstructed rows are not rebuilt after a reset.

---

## Custom Quick-Action Presets

Customize quick-action presets to match your research workflow. Built-in presets include:

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/shortcuts.mp4" poster="/images/llm-for-zotero/shortcuts.jpg" width="1280" height="794" muted loop playsinline preload="none" aria-label="Custom quick-action preset configuration"></video>
</figure>

- **Summarize** — generate a concise summary
- **Key Points** — extract main findings
- **Methodology** — describe the research methods
- **Limitations** — identify weaknesses or gaps

---

## Standalone Window Mode

Open the LLM Assistant in its own dedicated window, separate from the Zotero reader sidebar. The standalone window provides a full-sized chat interface with a collapsible conversation history panel on the left.

### How to open

| Method | Action |
|---|---|
| **Keyboard shortcut** | `Ctrl+Shift+L` (macOS: `Cmd+Shift+L`) |

### Features

- **Paper chat & Library chat** &mdash; Switch between paper-specific and library-wide conversations using the tabs at the top.
- **Conversations** &mdash; Browse past chats in the sortable **Conversations** list in the left sidebar. You can group them into foldable **Agent**, **Codex**, and **Claude** sections, each with its own sort order and a **+** button for a new chat. Pinned papers stay at the top, and each one keeps its own side panel tabs.
- **Side panel** &mdash; Open it with the button at the end of the **Paper chat \| Library chat** row. It holds up to eight tabs:
  - **Side chat:** ask a quick question without leaving the main chat. It sees the main chat, can use a different model, and is not saved. Type `/btw` in the message box to ask your next message in a new side chat, and use **Continue as main chat** to keep a side chat as a normal chat.
  - **History:** read an earlier chat next to the current one, quote it, add its paper, or make it the main chat.
  - **Miscellaneous:** everything the chats of this paper made, such as diagrams, figures, web pages, code, plans, and files. **Go to chat** jumps to the message that made it.
  - **Task progress:** the sources for each question. See [Task Progress and Sources](#task-progress-and-sources).

  Diagrams, code, web pages, figures, plans, and files in the chat have a **&rarr;\|** button that moves them into their own side panel tab.
  Select text in an answer and pick **Quote in side chat** to ask about it in a side chat.
- **Full feature parity** &mdash; Everything available in the reader sidebar &mdash; screenshots, file uploads, agent mode, quick-action presets, reference picker &mdash; works identically in the standalone window.
- **Search** &mdash; Search through your conversation history using the search overlay.
- **Memory** &mdash; A **Memory** row in the left sidebar shows whether [Memory](#memory) is on and opens its settings.

### Open a Chat in Its Own Window

You can open any chat in its own small window and keep it beside your paper.
In the standalone window, drag a chat out of the chat list, or drag the chat title.
You can also right-click a chat and choose **Open in New Window**.

- The new window does not follow the PDF reader tab, so the chat keeps its own paper as context. The unlinked icon next to the title shows this.
- **History** opens another chat in the same window.
- The side panel lists your past chats, read only.
- **Open in main window** moves the chat back to the standalone window.
- In a paper chat, click the paper line to show that paper in your library.

Each chat opens in one window at most; opening it again brings its window to the front.
These windows close with Zotero, and when their chat is deleted or their paper goes to the trash.

The side panel stays open when you switch between Paper chat and Library chat.

While the standalone window is open, the reader sidebar panels show a placeholder with options to **Focus Window** (bring the standalone window to the foreground) or **Close Window & Return Here** (close standalone and restore the sidebar).

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/window/side-panel.png" alt="Standalone window with a side chat open in the side panel next to the main chat" width="1600" height="887" loading="lazy">
  <figcaption>The side panel opens next to the main chat. Here it holds a side chat.</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/window/miscellaneous.png" alt="Miscellaneous tab listing diagrams, figures, and files made by the chats of one paper" width="1600" height="887" loading="lazy">
  <figcaption><strong>Miscellaneous</strong> lists everything the chats of this paper made, newest first.</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/window/move-to-side.png" alt="A diagram moved from the chat into its own side panel tab" width="1600" height="887" loading="lazy">
  <figcaption>The <strong>&rarr;|</strong> button moves a diagram, figure, web page, or file into its own side panel tab.</figcaption>
</figure>

---

## File-Based Notes

Beyond Zotero's built-in notes, the agent can save research notes as Markdown files in any local directory you choose. The plugin is **not tied to any specific note-taking app**: point it at an Obsidian vault, a Logseq graph, or a plain folder of `.md` files.

### Configuration

Open **Preferences** &rarr; **llm-for-zotero** and scroll to the **Notes Directory** section.

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/outside_notes.png" alt="Notes Directory settings" width="1160" height="1014" loading="lazy" decoding="async">
</figure>

| Setting | Description | Example |
|---|---|---|
| **Nickname** | How you refer to this directory in chat; the agent recognizes the name when you mention it | `Obsidian`, `Logseq` |
| **Notes Directory Path** | Absolute path to the root directory where notes are saved | `/Users/me/MyVault` |
| **Default Folder** | Default subfolder for new notes; the agent can write elsewhere if you ask it to | `Logs` |
| **Attachments Folder** | Folder for copied figures and images, relative to the directory root | `Logs/imgs` |

Click **Test Write Access** to verify the plugin can write to your directory.

### How it works

Ask the agent to write a note using the nickname you configured, for example *"Summarize this paper and save it to Obsidian"* or *"Log this to my Logseq"*. The agent will:

1. **Gather content** from the paper, including metadata, summary, key points, and figures when available.
2. **Compose a Markdown note** following the `write-note` skill.
3. **Add YAML frontmatter** matching the `write-note` template: `title`, `created`, `tags`, `citekey`, `doi`, and `journal`; author information stays in the note body.
4. **Embed extracted figure crops** — precise crops cut from the source PDF — and copy them into the attachments folder when requested. See [Precise Figure Extraction](#precise-figure-extraction).
5. **Write the note** to `{notes_directory}/{default_folder}/{title}.md`.

If you want to keep notes inside Zotero, the agent can also write to internal item notes with the `write-note` skill. Ask it to "save a note for this paper" without mentioning an external directory.

### Zotero Notes vs. File-Based Notes

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/note2.jpeg" alt="Zotero internal note" width="980" height="801" loading="lazy" decoding="async">
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/obsidian_example.png" alt="A Zotero paper note rendered in Obsidian" width="1424" height="1284" loading="lazy" decoding="async">
</figure>

Notes use [Pandoc citation syntax](https://pandoc.org/MANUAL.html#citations) (`[@citekey]`), compatible with Obsidian's Zotero Integration and Pandoc plugins, as well as most Markdown readers.

<div class="rtd-tip">
  <div class="rtd-admonition-title">Tip</div>
  Note templates and figure-embedding rules live in the <code>write-note</code> skill. Open the Standalone Window, then the Skills portal, to customize them.
</div>

### Editing Zotero Notes With the Agent

- **Citations, PDF highlights, and images stay intact.** The agent sees each one as a placeholder such as {% raw %}`{{citation:3fa9c1 ("Smith", 2020, p. 42)}}`{% endraw %}, and every edit puts the original item back, so a rewrite can move a citation but never break it. An edit that would drop one is refused unless you asked for it to be deleted.
- **Clickable citations.** Ask for page citations and the agent writes {% raw %}`{{cite item=123 page=42}}`{% endraw %}, which becomes the same citation Zotero's **Insert Citation** makes: clicking it opens the PDF at that page.
- **Study-note blanks.** A line of underscores inside a quote (`> ___`) becomes a divider, and a checklist item made only of underscores (`- [ ] ____`) keeps its checkbox as a fill-in blank.

---

## General Web Search

Starting with v3.9.4, Agent Mode can research the public web without leaving Zotero.
The Agent can search for current information, open selected source pages for focused reading, and combine those findings with papers, notes, and metadata from your Zotero library.
This is useful when a question depends on information that may be newer than a paper or a model's training data, such as current documentation, organization pages, policies, product information, or recent public reporting.

<div class="rtd-tip">
  <div class="rtd-admonition-title">Agent Mode required</div>
  General web search is a tool used by <a href="#agent-mode-beta">Agent Mode</a>.
  It is separate from <a href="#webchat-setup-chatgpt-web-sync">WebChat</a>, which connects Zotero to a browser-based chat service.
</div>

### Set Up Tavily

Web search can use [Tavily](https://tavily.com/) (the default), AnySearch, or DeepSeek.
Tavily uses its own API key, separate from your model-provider key.

1. [Create a Tavily account](https://app.tavily.com/) and obtain an API key.
2. Open Zotero &rarr; **Preferences** &rarr; **llm-for-zotero** &rarr; **Agent**.
3. In **Web search**, keep **Tavily**, paste the key, and click **Test connection**.
4. Enable [Agent Mode](#agent-mode-beta), then ask a question that needs current or public web evidence.

There is no separate on/off switch.
The `web_search` and `web_read` tools become available to the Agent when the selected provider can run.
They are not added to WebChat, Codex, or Claude Code chats, which use their own web search.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/web-search/tavily-setup.png" alt="Tavily Web Search settings with an API key field, connection test, credit information, and privacy notice" width="1162" height="626" loading="lazy">
  <figcaption>Configure and test the Tavily key from the Agent preferences. The key remains in your local Zotero preferences.</figcaption>
</figure>

### Other Search Providers

| Provider | Key | Cost | Limits |
|---|---|---|---|
| **AnySearch** | Optional; leave it blank for anonymous access | Server-controlled quota | 1&ndash;10 results per search; reads one to five URLs from the same run; no depth, topic, date, or domain filters; no PDF or Office extraction |
| **DeepSeek** | Uses the key of your first model profile with the official `https://api.deepseek.com` address | $0.75 per 1,000 successful searches or page reads, billed to that DeepSeek account | Queries up to 128 characters, filters included |

Select the provider in **Preferences** &rarr; **llm-for-zotero** &rarr; **Agent** &rarr; **Web search**.
For AnySearch, **Test search (sends a public query)** sends one fixed public query and uses quota.
DeepSeek never sends keys of relays or other hosts.
Each provider receives your search queries and the URLs the Agent reads.

### What the Agent Can Do

| Need | How the Agent handles it |
|---|---|
| Find current public information | Uses general web search and selects a search depth appropriate for the request |
| Inspect a specific source | Reads a public page step by step, and goes deeper only when the page needs it |
| Discover academic papers | Uses scholarly literature search for paper metadata, recommendations, references, and citation relationships |
| Read a paper outside your library | Reads the abstract and open-access text from a DOI, PubMed, PMC, or arXiv ID, without importing it |
| Combine evidence types | Can use web search and literature search in the same turn, while keeping their results separate in the activity trace |
| Explain where a claim came from | Ends each cited sentence with a numbered mark and adds a source chip at the end of the answer; the marks and chip stay when you copy the answer |

General web search and scholarly literature search are complementary rather than interchangeable.
Use web search for current documentation, institutional pages, public explanations, standards, policies, and other open-web material.
Use literature search when you need academic discovery through OpenAlex, arXiv, and Europe PMC, with Crossref and Semantic Scholar for metadata.
The Agent checks your paper and your library first, and searches outside only when they cannot answer.
For a broad research question, the Agent can use both and synthesize the results with evidence already in Zotero.

<div class="rtd-doc-figure-grid">
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/web-search/web-and-literature-trace.png" alt="Agent activity trace showing a live literature search followed by a separate general web search" width="960" height="2160" loading="lazy">
    <figcaption>The activity trace separates scholarly literature results from general web results, so you can see which route produced each source.</figcaption>
  </figure>
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/web-search/web-source-marks.png" alt="An Agent answer with a source mark showing the site icon after each cited sentence, and one cited sentence highlighted" width="900" height="893" loading="lazy">
    <figcaption>Each cited sentence ends with a source mark that shows the site's icon. <strong>Show in answer</strong> highlights the sentence that uses a source.</figcaption>
  </figure>
</div>

### Example Requests

- *"Use current web sources to check whether the recommendations in this paper have changed, and show me what changed."*
- *"Compare this paper with the latest public guidance from the WHO, and keep paper evidence separate from web evidence."*
- *"Research the current state of representational drift, using both recent academic literature and reliable public research pages."*
- *"Read this URL, compare its claims with the papers in my current Zotero collection, and cite each source near the claim it supports."*

You do not need to specify a search depth in ordinary requests.
The Agent can choose between basic and advanced search based on the question, or you can ask explicitly for a broader or deeper search when coverage matters more than credit use.

### Credits, Privacy, and Verification

Tavily usage consumes Tavily credits.
The v3.9.4 preferences panel shows the release-time credit model: basic search uses 1 credit, advanced search uses 2 credits, and extraction is charged per five successfully read pages.
At the time of writing, Tavily's free plan provides 1,000 credits each month without requiring a credit card.
Allowances and pricing can change, so consult [Tavily's credit and pricing documentation](https://docs.tavily.com/documentation/api-credits) and your account for the current terms.

Search queries and requested URLs are sent to Tavily under Tavily's privacy, retention, and search-index policies.
When results are displayed, Zotero may load favicons from public URLs supplied by Tavily.
Do not include credentials, unpublished material, personal data, or other sensitive private text in a web query.

Web sources can change or disagree.
Use the source marks to open important pages and verify high-stakes claims against the original source before relying on them.

---

## Agent Mode (Beta)

<div class="rtd-tip">
  <div class="rtd-admonition-title">Note</div>
  Since v3.9.22, Agent Mode is on by default, and new chats use the Agent. To turn it off, switch off <strong>Original Agent</strong> in <strong>Preferences</strong> &rarr; <strong>Agent</strong> tab, or pick <strong>Chat</strong> from the runtime chip in the message box.
</div>

### Runtimes

A runtime is the program that runs the agent.
The built-in **Agent** uses the API models from your provider settings.
You can also add runtimes that use a subscription you already have:

| Runtime | What it runs | Setup |
|---|---|---|
| **Agent** | The plugin's own agent, with your API models | Built in |
| **Codex** | OpenAI's `codex app-server`, with your ChatGPT sign-in | [Codex Setup](#codex-setup-chatgpt-plus-subscribers) |
| **Claude Code** | Anthropic's Claude Code, with your Claude sign-in or key | [Claude Code Setup](#claude-code-setup-experimental) |
| **Antigravity** | Google's `agy` CLI, with your Google sign-in | [Antigravity Setup](#antigravity-setup-google-subscribers) |

**Settings** &rarr; **Agent** lists only the built-in Agent at first.
Click **+ Add runtime** to add Codex, Claude Code, or Antigravity, and **Remove** to take one off the list.
A removed runtime's chats stay in History.

To switch runtimes, click the **Agent** / **Chat** chip in the message box.
It opens a menu of your runtimes, each with its icon.
The menu ends with **+ Add runtime…**, or **Configure runtimes…** once every runtime is added; both open Settings.
Only the selected runtime is active in a chat.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/runtime-settings.png" alt="Agent settings showing enabled Original Agent, Codex, and Claude Code runtimes" width="1164" height="592" loading="lazy">
  <figcaption>The Agent settings page keeps your runtimes together. Add and enable the runtimes you want here, then switch between them from the chip in the message box.</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/runtime-badge.png" alt="Runtime badge menu in the message box with Agent, Codex, and Claude choices" width="1600" height="1600" loading="lazy">
  <figcaption>Click the chip in the message box to switch runtimes.</figcaption>
</figure>

In a normal chat, the model answers from the context you give it.
In Agent Mode, the model can also use **tools**: small actions that read, search, or change your Zotero library.
You ask in plain words, and the Agent decides which tools to use and in which order.

Tools that only read always run directly.
What happens to tools that change something depends on the permission mode, described next.

### Permission Modes

The permission chip in the message box sets how much a runtime may do without asking.
Since v3.9.22, every runtime starts in its automatic mode.
A change you make during a turn takes effect right away, including in Claude Code.

The built-in Agent has three modes:

| Mode | What the Agent does |
|---|---|
| **Safe** | Shows every write for review before it runs, including a new note. Reads run without review. |
| **Auto** (default) | Runs reads, ordinary writes, and recoverable changes on its own. A model reviews other actions, and the Agent asks you only when your intent is unclear, the risk is high, or the review is unavailable. |
| **Yolo** | Acts without permission prompts or review, including risky actions. Review workflows you ask for and the paper selection card still apply. |

Codex, Claude Code, and Antigravity keep their own permission choices.
Codex offers **Ask for approval**, **Approve for me**, and **Full access**.
Claude Code offers **Plan**, **Default**, **Accept edits**, **Auto approval**, and **Bypass permissions**.
For Antigravity, see [Permission Levels](#permission-levels).
You can also set each runtime's mode in **Settings** &rarr; **Agent**.

### How an Agent Run Works

1. **You ask.** For example: *"Find the papers in this collection that use calcium imaging, tag them, and write a summary note."*
2. **The Agent splits the request into parts** and tracks each part, so a long request does not lose a step.
3. **The Agent reads.** It searches your library, reads papers and notes, and searches outside sources only when your library cannot answer.
4. **The Agent makes or proposes changes.** In **Auto** mode, ordinary and recoverable changes such as a tag or a note run directly, and are recorded so you can undo them. In **Safe** mode, each change shows as a confirmation card, and nothing changes until you approve it.
5. **The Agent answers.** Cited sentences end with a numbered mark, and the task progress panel shows what each answer used.
6. **You can undo.** Ask the Agent to undo, and it reverts recorded changes, newest first.

If a choice is unclear, such as which collection to use, the Agent asks you before it continues.

**Steering a running turn.**
On every runtime, a message you send while the agent is working reaches it, or goes in as the next turn.
**Stop** also cancels the Zotero tool call in progress and any command it started.

**Run limits.**
The built-in Agent no longer stops a turn after 30 minutes, so slow models can finish long tasks.
A runaway turn still stops after 100 model requests or 6.7 million input tokens, and the message says how many of each it used.

### Reading Parts of a Paper

You can ask for a named part of a paper, such as the methods, the results, or the discussion, in any language.
The Agent reads that part instead of the whole paper.
Task progress shows which parts it read; **Full** means it read every character.
Books and theses get a map of their parts, with page ranges and sizes, so the Agent reads the chapters it needs and never reads text that was cut short.
Paper digests read up to 250,000 characters, and quotes come only from body sentences.

Claude Code, Codex, and Antigravity read papers the same way:

- **A fresh chat gets the paper text up front when it fits.** This saves several rounds of reading, so single-paper questions are much faster. Small full reads skip the reader model.
- **A long paper starts with a map of its sections and pages,** so the runtime reads the parts it needs.
- **A subagent reads many papers in parallel** for library-wide questions and full-paper reads. Set its thinking level in the model menu: **Low** (the default), **Medium**, or **High**, for each runtime.
- **The trace shows live progress** while the agent reads many papers.
- **Stopping works mid-read.** These runtimes can also find a paper's local PDF or MinerU Markdown when Zotero MCP is off.

### Searching Your Library

The plugin finds passages in your papers by keyword, through a local full-text index.
Before it searches, the agent widens your question into synonyms, related terms, abbreviations, and translations, and searches the index for each.
It then reads the candidate passages and judges whether they really discuss your topic.
This is how it finds text with the same meaning but different words, also across languages.

**Library index** in **Settings** &rarr; **Customization** controls the index:

| Setting | What it does |
|---|---|
| **Library index** | Keeps a local full-text index of your library, so library-wide questions answer from the index instead of reading the PDFs again. It fills from the questions you ask and, while Zotero is idle, in the background. |
| **Index size limit** | The largest size of the index, 500 MB by default. Above it, the papers searched least recently are dropped. |
| **Rebuild index** / **Clear index** | Rebuild or delete the local index. Your library and PDFs are not touched. |

<div class="rtd-tip">
  <div class="rtd-admonition-title">Semantic Search was removed in v3.9.23</div>
  Semantic Search and its embedding model setting are gone, so you no longer need a second provider for embeddings.
  Your old embedding settings and vector files stay on disk and are no longer used.
  If searching has become worse for you, please <a href="https://github.com/yilewang/llm-for-zotero/issues">open an issue</a> with what you asked and which papers or passages you expected to find.
</div>

Long agent runs are cache-aware. The plugin keeps stable Zotero context and previously read evidence separate from the changing chat transcript, tracks which papers and passages have already been inspected, and automatically compacts old turns when the model context fills up. Follow-up questions can reuse grounded evidence when it is still relevant, while the agent reads again when the needed source or coverage layer is missing.

### Task Progress and Sources

Task progress opens in a side panel tab of the standalone window.
It has one block for each question, with the papers and web pages that question used.

- For a library paper, it lists the passages the Agent read, then where the answer uses them.
- For a web page, it shows the page with the site's icon. Web links open in the side panel.
- **Show in answer** finds the sentence that cites a source, highlights it, and scrolls to it.

Use it to check what the Agent read before you trust an answer.
It works in paper chat and in library chat.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/task-progress-library.png" alt="Task progress panel listing library papers, the passages the agent read, and Show in answer links" width="1600" height="1085" loading="lazy">
  <figcaption>For a library paper, task progress lists the passages the Agent read. <strong>Show in answer</strong> highlights the sentence that uses each passage.</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/task-progress-web.png" alt="Task progress panel for a web search answer, with numbered source marks in the answer" width="1600" height="1088" loading="lazy">
  <figcaption>The same panel works for web search answers.</figcaption>
</figure>

<div class="rtd-doc-figure-grid">
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/agent/task-progress-evidence.png" alt="A web source opened in the Page tab of the side panel next to the answer" width="1600" height="1085" loading="lazy">
    <figcaption>Open a source to see the page next to the answer.</figcaption>
  </figure>
  <figure class="rtd-doc-figure">
    <img src="/images/llm-for-zotero/agent/what-agent-read.png" alt="What the agent read tab showing the exact text the agent saw for a web source" width="866" height="1800" loading="lazy">
    <figcaption><strong>What the agent read</strong> shows the exact text the Agent saw, and says when it saw only a search snippet.</figcaption>
  </figure>
</div>

### Papers Outside Your Library

The Agent can read a paper that is not in your library, from a DOI, PubMed ID, PMC ID, or arXiv ID.
It reads the full abstract, and the full text when the paper is open access.
For a paper that is only available as a PDF, it gives you the link.
Reading never imports the paper; ask the Agent to import it if you want to keep it.

### Earlier Conversations

The Agent can find, read, and attach an earlier chat, up to three at a time.
Type `/` and pick **Add past conversation**, or just ask, for example *"add the chat where I asked about grid cells last week."*
This works in Agent, Codex, Claude Code, and Antigravity chats, and you can attach Antigravity chats too.
Past chats are read in full, so the oldest messages of a long chat stay reachable.
A fresh session can also read the chat history it was not given, for example after you switch runtimes.

### Files the Agent Saves

When the Agent saves a file, such as a web page, a Markdown summary, a picture, or a table, a preview card shows under the answer.
From the card you can open the file in the full view, show it in its folder, or move it to the side panel.
The card stays if you delete the file later, and says that the file is gone.
When the Agent saves a plot and places it in its reply, the picture shows inside the answer instead of as a card under it.

Each paper gets its own folder for saved files.
In **Preferences** &rarr; **llm-for-zotero** &rarr; **Agent** &rarr; **Saved files**, you can choose where these folders go.
**Check folders** lists them with their size, shows folders of deleted papers first, and lets you delete the ones you no longer need.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/file-card.png" alt="A preview card for a web page file the agent saved, under the answer" width="1600" height="1112" loading="lazy">
  <figcaption>A preview card shows each file the Agent saves.</figcaption>
</figure>

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/saved-files-settings.png" alt="Saved files settings with the folder location and the Check folders button" width="1600" height="1331" loading="lazy">
  <figcaption>Choose where saved files go, and clean up old folders with <strong>Check folders</strong>.</figcaption>
</figure>

### Agent Tools

You do not need to call these tools yourself; the Agent picks them.
The table helps you understand the activity trace and the confirmation cards.

| Tool area | Tools | What they do |
|---|---|---|
| Library and PDF reading | `library_search`, `library_read`, `library_retrieve`, `paper_read`, `paper_digest`, `read_attachment`, `context_read` | Search items and collections, read metadata, read papers, search paper passages by keyword, summarize papers, render PDF pages, inspect attachments and the chat context |
| Scholarly discovery | `literature_search`, `literature_read`, `literature_review` | Search OpenAlex, arXiv, and Europe PMC for papers, recommendations, references, and citations (metadata lookup via CrossRef and Semantic Scholar), read the abstract and open-access text of an outside paper, then present ranked candidates |
| General web research | `web_search`, `web_read` | Search the current public web with Tavily, AnySearch, or DeepSeek, read relevant pages, and credit the sources in the answer |
| Past conversations | `past_chat_search`, `past_chat_read`, `past_chat_attach` | Find an earlier chat, read it, and attach it to the current chat |
| Library writes | `library_update`, `library_import`, `library_delete`, `annotate_pdf` | Apply tags, update metadata and item types, move items, manage collections, attach files or URLs, run **Find Available PDF**, set Related links, edit an annotation's comment and color, merge duplicates, trash items, import identifiers or local files, and highlight, underline, or add sticky notes to PDF passages |
| Reader | `reader_open` | Open a PDF in Zotero's reader at a page or annotation |
| Citations and settings | `library_cite`, `library_settings` | Format citations and bibliographies with Zotero's citation engine, and read or change the Zotero preferences the agent may touch |
| Notes and documents | `note_write`, `note_write_batch`, `submit_document` | Create, append to, or edit Zotero notes, write one note on each of many items, and finalize longer documents |
| Filesystem and scripting | `file_io`, `run_command`, `zotero_script` | Read/write local files, run analysis commands, or execute Zotero JavaScript with write confirmations |
| Skills and questions | `load_skill`, `request_user_input` | Load a skill's instructions when the task needs them, and ask you a question when a choice is ambiguous |
| Task tracking | `task_update`, `workflow_script` | Split a compound request into parts the plugin tracks, and run several tool calls in one script with loops and conditions |
| Safety | `undo`, `resume_library_batch` | Undo recorded write actions from the conversation's durable change history, one at a time or several newest-first, and resume a large edit that stopped part-way |

**Example use cases:**

- Run a Python or R script to analyze data extracted from your library.
- Export metadata as CSV/JSON for external processing.
- Invoke CLI tools (e.g. `pandoc`, `ffmpeg`, `pdftotext`) as part of an agent workflow.
- Write and execute scripts dynamically to transform or visualize your research data.
- Read local data files and incorporate results back into Zotero notes.

<div class="rtd-warning">
  <div class="rtd-admonition-title">Important</div>
  Terminal and file access tools reach your computer. In <strong>Safe</strong> mode the agent shows you each command or file operation and waits for your approval. In <strong>Auto</strong> mode a model reviews them first and asks you when the risk is high. See <a href="#permission-modes">Permission Modes</a>.
</div>

### Built-in Actions

The agent provides high-level actions for common library workflows. These chain multiple tools together automatically.

| Action | What it does |
|---|---|
| **Audit Library** | Scan your library or a collection for incomplete metadata, missing PDFs, missing tags, and other gaps; optionally save the report as a Zotero note |
| **Auto-Tag** | Suggest tags for the current paper, selected papers, selected collections, or the whole library, then open an editable batch tag-review dialog |
| **Complete Metadata** | Audit targeted papers for missing bibliographic fields, fetch canonical metadata, and open one review card for the proposed updates |
| **Discover Related** | Find related papers from recommendations, references, or citations |
| **Organize Unfiled** | Find unfiled items and organize them into collections via an interactive review workflow |
| **Literature Review** | Launch the guided literature review workflow |
| **Library Statistics** | Summarize library or collection statistics such as item types, years, authors, journals, collections, tags, annotations, and growth over time |

### MCP Server

The plugin runs a local **Model Context Protocol (MCP)** server, called **Zotero MCP**.
It lets AI agents read your library and, where you allow it, change it.
Zotero checks every change, keeps recovery data, and verifies the result.
Its settings are in **Settings** &rarr; **Agent** &rarr; **Zotero MCP**.

- **Endpoint**: `http://localhost:23119/llm-for-zotero/mcp`
- **Protocol**: JSON-RPC 2.0 (MCP `2025-06-18`, and the older `2025-03-26` and `2024-11-05`)
- **Access**: every request needs the access token, sent as a bearer token

#### Built-in runtimes

Codex, Claude Code, and Antigravity reach your library through this server.
Keep **Enable Zotero MCP tools for native Codex, Claude Code, and Antigravity turns** on to give them the Zotero tools.
For Codex, **Install/update Zotero MCP config** writes the server entry into your Codex config.
Claude Code and Antigravity get a connection for each turn, with nothing to set up.

#### Other AI apps

Since v3.9.23, other AI apps can connect to your library too, for example Cursor, Claude Code in a terminal, or AnythingLLM.

1. Open **Settings** &rarr; **Agent** &rarr; **Zotero MCP** and unfold **Other AI apps**.
2. Pick the **Settings format**: **JSON (mcpServers)** or **dsh (YAML)**.
3. Click **Copy settings**, and paste them into the app's MCP configuration.

**What other apps can do** sets which tools a connected app gets:

| Switch | Default | What it allows |
|---|---|---|
| **Search and read your library** | Always on | Search items, read PDFs and attachments, format citations |
| **Search outside literature** | On | Look up papers that are not in your library |
| **Change your library and files** | Off | Edit items, write notes, import, tag, move, delete, run commands and scripts |
| **Agent extras** | Off | Planning, skills, paper digests, and opening reader tabs; most apps do not need these |

<div class="rtd-warning">
  <div class="rtd-admonition-title">Important</div>
  Anyone with the access token can use the tools you allow. When <strong>Change your library and files</strong> is on, the app's own approval prompts are the only check before a change; Zotero keeps undo data for each change. <strong>Regenerate token…</strong> disconnects every outside app that uses the old token, and the built-in runtimes pick up the new one on their next turn.
</div>

#### How the runtimes connect

Each turn sends a scope token that names its chat, so a tool call always works on the right library and paper.
The three runtimes differ in how they connect to the server and show its tools to their model.
[One library, three agents](/posts/12_01_2026_llm_for_zotero_runtimes_mcp) explains those differences.

### Agent Demos

#### Multi-step workflow

The agent can chain multiple tools together to accomplish complex tasks, such as finding a paper, reading its metadata, searching for related work, and writing a summary note.

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <video class="rtd-demo" src="/images/llm-for-zotero/agent/multi_steps.mp4" poster="/images/llm-for-zotero/agent/multi_steps.jpg" width="1080" height="1686" muted loop playsinline preload="none" aria-label="Multi-step agent workflow"></video>
</figure>

#### Find related papers

There are two ways to find related papers:

- **`/discover_related`** runs a direct OpenAlex search for the paper you are viewing. It does not need a model. It opens **Recommendations**, **References**, and **Citations** tabs with up to 20 papers each. Use `/discover_related 30` to change the number, **Load more** for 20 more, and **Import selected** to save the papers you choose.
- **Ask in chat**, for example *"find relevant papers"* or *"find 15 relevant papers."* The Agent ranks the candidates and gives a reason for each. It starts with five unless you give a number. Use **Find more** for another batch and **Import selected** to save your choice. If fewer good matches exist, the card says so instead of padding the list.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/agent/related_papers.mp4" poster="/images/llm-for-zotero/agent/related_papers.jpg" width="1080" height="642" muted loop playsinline preload="none" aria-label="Agent finding related papers"></video>
</figure>

#### Apply tags automatically

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/agent/apply_tags.mp4" poster="/images/llm-for-zotero/agent/apply_tags.jpg" width="1080" height="642" muted loop playsinline preload="none" aria-label="Agent applying tags to a paper"></video>
</figure>

#### Write a note

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/write_note.png" alt="Agent writing a note" width="2304" height="1816" loading="lazy" decoding="async">
</figure>

### Safety & Confirmation

How much the agent asks depends on the [permission mode](#permission-modes).
In **Safe** mode, all write operations go through a **human-in-the-loop confirmation** workflow:

- The agent proposes a batch of changes (e.g. add tags, edit metadata).
- You review the proposed changes in a rich approval form.
- You can **approve**, **reject**, or **modify** before any changes are applied.
- Terminal commands and file operations also require explicit approval before execution.

In **Auto** mode, the default, ordinary and recoverable changes run without a card, a model reviews the rest, and the agent asks you when your intent is unclear or the risk is high.

In every mode:

- If something goes wrong, ask the agent to undo; the `undo` tool reverts recorded write actions newest-first.
- Edits over 50 items save their progress as they go. If a run stops part-way, the Agent resumes it without repeating the finished items.
- One approval card covers a whole merge.

---

## Memory

Since v3.9.23, every runtime shares one memory: the built-in Agent, Codex, Claude Code, and Antigravity.
Memory is three Markdown files that the agent reads at the start of every chat.
You and the agent can both edit them.

Open the **Memory** card in **Settings** &rarr; **Customization**.
It has one tab for each file:

| Tab | What it holds |
|---|---|
| **User** | Who you are: your field, your projects, and your preferences. |
| **Library wiki** | A briefing on your Zotero library, which the agent drafts from your collections, tags, and titles. |
| **AGENTS.md** | How you want the agent to work, such as language, citation style, and answer length. |

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/556b4ac2-5ba2-4019-9f0e-f51f6336ec22" alt="The Memory card in Customization settings with User, Library wiki, and AGENTS.md tabs" width="627" height="675" loading="lazy">
  <figcaption>The <strong>Memory</strong> card holds what every runtime reads at the start of a chat.</figcaption>
</figure>

- **Your old Custom System Prompt moves to AGENTS.md automatically.** There is nothing to copy over.
- **Edit a file yourself,** or tell the agent about yourself or your preferences in a chat and let it update the file.
- **Review what the agent changed.** When an agent edits a memory file, **Memory updated** shows under its reply, where you can review and undo the change. The card's **History** keeps earlier versions that you can restore.
- **View the library briefing two ways:** as research areas, or as a map that links the research areas to your Zotero collections. It refreshes as your library changes, and **Refresh** rebuilds it with the model loaded in the chat panel.
- **Turn Memory off** with the switch on the card. The agent then no longer reads or updates **User** and **Library wiki**. **AGENTS.md** is always followed.

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/0279cbd7-1201-4862-b46c-80a285aea89e" alt="The Library wiki tab showing research areas linked to Zotero collections as a map" width="561" height="473" loading="lazy">
  <figcaption>The library briefing as a map of research areas and collections.</figcaption>
</figure>

A **Memory** row in the standalone window's sidebar shows whether Memory is on and opens these settings.
The memory files stay on your computer, and their text is sent to your model as part of each chat.

---

## Skills

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="/images/llm-for-zotero/skills.png" alt="Skills management portal" width="1590" height="1442" loading="lazy" decoding="async">
</figure>

Skills are customizable guidance files that shape how the agent approaches different types of requests.
A skill teaches the Agent *how* to do a task, such as which tools to use and in which order; it does not add new tools.
Each skill is a Markdown file with a short description and a body of instructions.

<div class="rtd-tip">
  <div class="rtd-admonition-title">Note</div>
  Skills require <strong>Agent Mode</strong> to be enabled. They have no effect in standard chat mode.
</div>

### Built-in Skills

The plugin ships with **8 built-in skills** covering common research workflows. They are automatically copied to your skills folder on first run.

| Skill | What it guides the agent to do |
|---|---|
| `evidence-based-qa` | Retrieve missing evidence for specific methods, results, or claims in selected papers or collections |
| `analyze-figures` | Extract a precise figure crop from the source PDF (using MinerU as the index) and read it directly; read tables as structured text |
| `compare-papers` | Compare selected papers or collection papers by theme, method, or findings |
| `library-analysis` | Analyze your whole library or a collection with statistics, without overflowing the context |
| `literature-review` | Discover papers, deep-read the most relevant few, and write a structured review with citations |
| `reorganize-library` | Sort papers into folders or tags: show the proposed grouping first, reuse existing folders and tags, then move or tag in batches |
| `write-note` | Write, save, or edit a Zotero note or a Markdown note in your notes directory |
| `import-cited-reference` | Import papers cited in the current PDF into Zotero by DOI |

### How Skills Work

1. At the start of each turn, the Agent sees only the name and description of each skill.
2. If the Agent decides that the task needs a skill, it calls `load_skill` to read the full instructions. There is no automatic pre-selection.
3. If you pick a skill from the `/` menu, the plugin applies it to that message. This works on every runtime, also for skills that only run when you pick them.
4. A skill applies only in the contexts its file allows, such as one paper or a whole library.
5. An approved plan keeps the exact skill versions it was approved with.

Because the Agent chooses skills from their descriptions, a clear and precise description matters more than anything else in a custom skill.

Since v3.9.23, the plugin's skills show in the message box's `/` menu on the built-in Agent, Codex, Claude Code, and Antigravity.
Antigravity also loads your own `agy` skills, from `~/.gemini/config/skills` and your `skills.json`, as Claude Code and Codex load theirs.

<figure class="rtd-doc-figure rtd-doc-figure--narrow">
  <img src="https://github.com/user-attachments/assets/0ee55b73-babf-4ac5-98d4-1dbc906bb738" alt="The slash menu in the message box listing the plugin's skills" width="321" height="803" loading="lazy">
  <figcaption>Type <code>/</code> to pick a skill for one message.</figcaption>
</figure>

### Creating Custom Skills

1. Open the **Standalone Window** (`Ctrl+Shift+L` / macOS: `Cmd+Shift+L`).
2. Click the **Skills icon** in the top toolbar to open the Skills portal.
3. Click the **"+ New skill"** button to create a template file.
4. The template opens in your default text editor. Edit the frontmatter and the instructions:

```
---
name: my-custom-skill
id: my-custom-skill
description: Describe what this skill does
version: 1
contexts: any
activation: auto
---

Describe precisely when and how the agent should apply this workflow.
```

{:start="5"}
5. Save the file. The skill is loaded immediately &mdash; no restart needed.

**Skill file format:**

| Field | Description |
|---|---|
| `name`, `id` | Identifier shown in the `/` menu and in skill pickers |
| `description` | What the skill does. The Agent reads it to decide when to load the skill, so make it precise |
| `version` | Increase it when you make significant changes |
| `contexts` | Where the skill applies: `any`, `single-paper`, `paper-set`, `library-corpus`, `note`, or `visual-input`; separate several with commas |
| `activation` | `auto` (the Agent may load it), `manual` (only from the `/` menu), or `both` |
| Instruction body | Markdown text after the closing `---`. The Agent reads it when the skill applies |

### Managing Skills

- **Left-click** a skill in the portal to open it in your default text editor.
- **Right-click** a skill for a context menu with **Show in file system** and **Delete** options.
- Skills are stored in `{ZoteroDataDir}/llm-for-zotero/skills/` as `.md` files.
- If you delete a built-in skill, it stays deleted across restarts &mdash; the plugin respects your choice. New built-in skills added in plugin updates are seeded automatically without restoring skills you removed.

<div class="rtd-tip">
  <div class="rtd-admonition-title">Tip</div>
  You can share custom skills with others by exchanging <code>.md</code> files. Drop a skill file into your skills folder and it will be picked up on the next plugin startup or after creating/deleting any skill in the portal.
</div>

---

<a id="webchat-setup-chatgpt-web-sync"></a>

## WebChat Setup (ChatGPT, DeepSeek & Gemini Web Sync)

**WebChat mode** sends your questions to [chatgpt.com](https://chatgpt.com), [chat.deepseek.com](https://chat.deepseek.com), or [gemini.google.com](https://gemini.google.com) through a browser extension, then streams responses back into Zotero.
It is useful when you want browser-chat access without a provider API key.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <video class="rtd-demo" src="/images/llm-for-zotero/webchat.mp4" poster="/images/llm-for-zotero/webchat.jpg" width="1080" height="894" muted loop playsinline preload="none" aria-label="Animation showing WebChat mode connected to chatgpt.com"></video>
</figure>

### Prerequisites

- Access to the selected provider site.
  Account requirements depend on the site and feature; Gemini may allow anonymous text conversations, while PDF upload and conversation history may require sign-in.
- A Chromium-based browser such as Chrome, Edge, Brave, or Arc.

### Step-by-step setup

**1. Download the browser extension:**

Go to [github.com/yilewang/sync-for-zotero](https://github.com/yilewang/sync-for-zotero) &rarr; **Releases**, download the latest `extension.zip`, and unzip it to a folder on your computer.

**2. Install the extension (sideload):**

- Open your browser and navigate to `chrome://extensions`
- Enable **Developer Mode** (toggle in the top-right corner)
- Click **Load unpacked** and select the unzipped extension folder
- The "Sync for Zotero" extension should now appear in your extensions list

**3. Configure the plugin:**

In Zotero &rarr; **Preferences** &rarr; **llm-for-zotero**:

| Setting | Value |
|---|---|
| Auth Mode | `WebChat` |
| Model | `chatgpt.com`, `chat.deepseek.com`, or `gemini.google.com` |

**4. Start chatting:**

Open the matching ChatGPT, DeepSeek, or Google Gemini tab in your browser and keep it open.
For Gemini, open [gemini.google.com/app](https://gemini.google.com/app) and choose the Gemini model on the website; the Zotero bridge does not change the site's model selection.
In Zotero, the plugin panel shows a WebChat indicator with a connection dot (green = connected, red = not detected).
Type a question and send.

### WebChat features

- **PDF attachment** &mdash; Right-click the paper chip to toggle PDF sending (purple = send, grey = skip).
- **Screenshots** &mdash; Use the camera button to attach figure screenshots to your message.
- **Conversation history** &mdash; Click the clock icon to browse and load past web conversations.
- **Exit** &mdash; Click the "Exit" button to return to regular API mode.

#### Gemini notes

- Use the latest paired releases of **llm-for-zotero** and **Sync for Zotero**.
  Older browser-extension builds do not advertise Gemini support and Zotero will stop the request before sending it.
- Gemini WebChat can send one PDF per request and can also attach screenshots.
  Wait for the attachment preview to finish loading before sending.
- If Gemini's composer still contains an attachment from an earlier attempt, remove it before retrying.
  If Zotero says a send could not be verified, inspect the Gemini tab before retrying to avoid submitting the same prompt twice.
- Gemini responses and history are read from the rendered page, so a Gemini website update may temporarily require a Sync for Zotero adapter update.

<div class="rtd-warning">
  <div class="rtd-admonition-title">Important</div>
  WebChat mode requires the matching provider tab to stay open with the Sync for Zotero extension active. Keep the browser and Zotero in the same desktop session, avoid minimizing or backgrounding the active WebChat tab during a request, and watch for the green connection dot. WebChat currently supports paper chat only; library chat is not supported yet.
</div>

### Technical Notes

- The plugin embeds a lightweight HTTP relay server on Zotero's built-in port (23119). The browser extension polls this relay to exchange queries and responses.
- Agent mode, slash commands (`/`), and the reference picker (`@`) are disabled in WebChat mode.
- Reasoning/thinking mode is controlled on the web app side, not through the plugin's reasoning toggle.

---

## Codex Setup (ChatGPT Plus Subscribers)

If you have a **ChatGPT Plus** subscription, you can use Codex models in the plugin without a separate API key by signing in through the Codex CLI.

New users should choose **Codex App Server** from the **Agent** tab. The older **Codex Auth (Legacy)** path remains available for existing users, but is planned for future deprecation after app-server validation.

- **Codex App Server (Recommended)**: Spawns the local `codex app-server` CLI and talks to it over stdio. This is the official way to use Codex in third-party apps and the preferred setup for new users. It is added from the **Agent** tab and appears as **Codex** in the runtime menu of the message box.
- **Codex Auth (Legacy)**: Uses the ChatGPT/Codex Responses backend directly. Existing users can keep this configuration for now, but new users should choose `Codex App Server`.

_Special thanks to [@jianghao-zhang](https://github.com/jianghao-zhang) for contributing the original Codex Auth integration, and to [@boltma](https://github.com/boltma) for designing the Codex App Server integration._

### Step-by-step setup

**1. Install the Codex CLI** (one-time):

```bash
# macOS / Linux (requires Node.js 18+)
npm install -g @openai/codex

# macOS alternative (no Node.js needed)
brew install --cask codex
```

On Windows, install Codex from PowerShell or Command Prompt rather than WSL, so Zotero MCP can use the Windows-local loopback connection.

**2. Log in with your ChatGPT account:**

```bash
codex login
```

A browser window opens — sign in with your ChatGPT Plus account. Credentials are saved to `~/.codex/auth.json`.

**3. Enable Codex App Server in Zotero:**

Open Zotero &rarr; **Preferences** &rarr; **llm-for-zotero** &rarr; **Agent** tab:

Click **+ Add runtime**, choose **Codex**, then set:

| Setting | Recommended value |
|---|---|
| Codex | `On` |
| Model | Codex's own default model, or a model you pick |
| Reasoning | `auto`, `low`, `medium`, `high`, or `xhigh` |

Click **Test connection** to verify that Zotero can launch `codex app-server`.
Then click the **Agent** / **Chat** chip in the message box and pick **Codex**.

Codex steps show in Task progress.
Its permission chip offers **Ask for approval**, **Approve for me**, and **Full access**.
A new chat starts in **Approve for me** where Codex's auto-review is available, and in **Ask for approval** otherwise.

- **Default model.** Since v3.9.22, Codex runs its own default model instead of a fixed `gpt-5.4`. This fixes failed turns on ChatGPT-account Codex.
- **Fast speed.** Turn on **Fast** under **Speed** in the effort menu for faster output, billed as extra usage. A bolt shows while Fast is on.
- **Clear errors.** A failed Codex turn shows the reason Codex gives.
- **Upgrades.** After you upgrade the Codex CLI, the plugin restarts it and uses the new version.

**Codex home folder.**
By default Codex keeps its sessions and settings in `~/.codex`, shared with the Codex desktop app.
To keep Zotero's Codex sessions apart, set **Agent** &rarr; **Codex** &rarr; **Advanced** &rarr; **Codex home folder** to another folder.
You can paste a path in quotes, or start it with `~` for your home folder.
A separate folder needs its own `codex login` and its own MCP setup.
Leave it blank to keep the default.

Existing users who need the old path can open the **AI Providers** tab, choose `Codex Auth (Legacy)`, keep API URL `https://chatgpt.com/backend-api/codex/responses`, and use the same Codex model name, for example `gpt-5.5`.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/codex_claude.png" alt="Recommended Codex App Server configuration" width="1196" height="1050" loading="lazy" decoding="async">
</figure>

### Codex Auth (Legacy) Technical Notes

- Reads local credentials from `~/.codex/auth.json` (or `$CODEX_HOME/auth.json`).
- Automatically attempts token refresh on 401 responses.
- Local PDF/reference text grounding and screenshot/image inputs are supported.
- The Responses `/files` upload + `file_id` attachment flow is not supported yet.

---

## Claude Code Setup (Experimental)

Claude Code mode runs Claude Code as a separate conversation system inside Zotero. It reuses the sidebar and standalone-window UI, but has its own `paper` / `open` scope state, model and reasoning settings, permission semantics, slash commands, and project skills. Claude chats appear in the same history list as your other chats, with a small **Claude** label.

_Special thanks to [@jianghao-zhang](https://github.com/jianghao-zhang), who built the Claude Code integration and its bridge ([`cc-llm4zotero-adapter`](https://github.com/jianghao-zhang/cc-llm4zotero-adapter)). The bridge now ships inside the plugin, with the author's permission, under [`packages/claude-bridge`](https://github.com/yilewang/llm-for-zotero/tree/main/packages/claude-bridge)._

Claude Code uses the plugin's Zotero tools to read your library and, with your approval, edit notes, tags, metadata, and imports.
Its steps show in Task progress.
The built-in [Agent Mode](#agent-mode-beta) still has the widest set of library actions.

### Prerequisites

You need two things on your computer. The plugin takes care of the rest.

- **Node.js 18 or newer.** Download it from [nodejs.org](https://nodejs.org) (the LTS version is fine), or use a version manager such as NVM, Volta, or Homebrew. Check it in a terminal with `node --version`.
- **Claude Code, installed and logged in.** Follow Anthropic's [installation](https://code.claude.com/docs/en/installation.md) and [authentication](https://code.claude.com/docs/en/authentication.md) guides. You can use your Claude subscription or an API key.

### 1. Install and Log In to Claude Code

In a terminal, run:

```bash
claude
```

Finish the login steps it shows, then close it. You only need to do this once.

### 2. Turn On Claude Code Inside Zotero

Open Zotero &rarr; **Preferences** &rarr; **llm-for-zotero** &rarr; **Agent** tab, click **+ Add runtime**, choose **Claude Code**, and switch it on. Recommended settings:

| Setting | Recommended value |
|---|---|
| **Claude Code** | `On` |
| **Config source** | `default - user + project + local` |
| **Permission mode** | `Auto approval` (the default) |
| **Default model** | `sonnet` |
| **Default reasoning** | `auto` |

Then click the **Agent** / **Chat** chip in the message box and pick **Claude Code**.

- **Permission modes.** The permission chip offers **Plan**, **Default**, **Accept edits**, **Auto approval**, and **Bypass permissions**. A change during a turn takes effect right away.
- **Fast mode.** On models that support it, turn on **Fast** from the effort menu. A bolt shows while it is on, and the panel tells you if Claude Code did not use the fast mode you asked for.
- **Skills.** The plugin's skills show in the `/` menu, and Claude Code has the skill, library search, and reading tools ready from the start of a chat.
- **Instructions and quotes.** Claude Code follows your standing instructions in [Memory](#memory) and can link quoted passages back to the paper.
- **Upgrades.** After you upgrade Claude Code, the plugin restarts it and uses the new version.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/agent/claude-settings.png" alt="Claude Code settings showing the bridge status with Restart and Open log buttons" width="1600" height="1331" loading="lazy">
  <figcaption>The settings show whether Claude Code is running, with <strong>Restart</strong> and <strong>Open log</strong> buttons.</figcaption>
</figure>

That is all. You do **not** need to download or start a bridge yourself. While Claude Code mode is on, Zotero starts a small helper program (the "bridge") that connects Zotero to your Claude Code. It runs only on your computer, only answers Zotero, and stops when you quit Zotero or turn Claude Code off. If you never turn on Claude Code, nothing extra runs.

The **Bridge** section at the top of the Claude Code settings shows whether the bridge is running. Use **Restart bridge** if something seems stuck, and **Open log** to see what the bridge reported.

Keep **Config source** on `default` unless you already understand Claude Code settings layers. In `default`, Claude Code can use your normal user settings plus Zotero-managed project and per-conversation local settings. The other options are:

- `user-only`: only your machine-wide Claude settings.
- `zotero-only`: only Zotero-managed project and local settings.

### 3. If It Does Not Work

The Bridge status line says what is wrong in plain words. The usual causes:

| The status says | What to do |
|---|---|
| **Node.js was not found** | Install Node.js 18 or newer. If it is installed but Zotero cannot find it, run `which node` (macOS, Linux) or `where node` (Windows) in a terminal and paste the result into **Advanced** &rarr; **Node.js path**. |
| **needs Node.js 18 or newer** | Install a newer Node.js from [nodejs.org](https://nodejs.org). |
| **Claude Code was not found** | Install Claude Code. If it is installed, run `which claude` (macOS, Linux) or `where claude` (Windows) and paste the result into **Advanced** &rarr; **Claude Code path**. |
| Running, but Claude replies fail | Claude Code is probably not logged in. Run `claude` in a terminal and log in, then press **Restart bridge**. |
| **keeps stopping** | Press **Open log** to see why, fix the cause, then press **Restart bridge**. |

Zotero opened from the Dock or Start menu does not always see the same programs as your terminal. The plugin looks in the usual places (NVM, Volta, Homebrew, `~/.local/bin`, and the Claude Code installer's folder), but the two path settings are there if it still cannot find them.

**Advanced options**

- **Extra bridge options** passes command-line options to the bridge, for example `--additional-directories ~/Papers` to let Claude read another folder, or `--append-system-prompt-file ~/zotero-claude.md`. Press **Restart bridge** after changing it.
- **Use my own bridge** is for people who run the bridge themselves, for example inside WSL while Zotero runs on Windows, or on another computer. Zotero then sends Claude requests to the **Bridge URL** and does not start its own bridge. The bridge's code lives in [`packages/claude-bridge`](https://github.com/yilewang/llm-for-zotero/tree/main/packages/claude-bridge); see its README for how to run it by hand.

### Upgrading From the Old `cc-llm4zotero-adapter`

Earlier versions needed the separate [`cc-llm4zotero-adapter`](https://github.com/jianghao-zhang/cc-llm4zotero-adapter) repository and `npm run serve:bridge` or `npm run daemon:*`. That is no longer needed. Your Claude Code conversations, skills, and settings keep working, because the new bridge uses the same `~/Zotero/agent-runtime` and `~/Zotero/agent-state` folders.

If you installed the old macOS background service, it can stay, since it does not get in the way, but it is no longer used. Zotero tells you once if it finds it. To remove it, run this in your old adapter folder:

```bash
npm run daemon:uninstall
```

If you already deleted that folder, run these two commands instead:

```bash
launchctl bootout gui/$(id -u)/com.toha.ccbridge
rm ~/Library/LaunchAgents/com.toha.ccbridge.plist
```

### 4. Claude Project Skills and Commands

Zotero creates a Claude runtime root under your home directory, usually shaped like:

```text
~/Zotero/agent-runtime/profile-.../
```

Shared Claude project assets live in:

```text
CLAUDE.md
.claude/settings.json
.claude/skills/
.claude/commands/
```

Each Claude conversation also gets its own local `.claude` folder under the runtime `scopes/` tree, so per-conversation overrides do not leak into other chats.

### Models and Non-Anthropic Setups

The Zotero UI loads the model catalog advertised by the Claude Code bridge and preserves each model value exactly, including aliases, explicit model IDs, context-window variants, custom provider values, and future model families.
The chat model picker identifies the active conversation, so model discovery uses the same scoped `.claude/settings.local.json` stack as the turn.
The model preference remains editable when discovery is unavailable.
Claude Code is responsible for resolving or rejecting the selected value and for applying provider or proxy configuration.

---

## Antigravity Setup (Google Subscribers)

Antigravity mode runs Google's Antigravity CLI (`agy`) as the agent inside Zotero.
It uses your own Google sign-in, so a Google plan you already have, including Google's student plan, is enough.
Antigravity chats appear in the same history list as your other chats.

<div class="rtd-warning">
  <div class="rtd-admonition-title">Disclaimer</div>
  Antigravity support is not an official integration from Google.
  The plugin author takes no responsibility if your account is restricted or banned because you use it through this plugin.
  The risk is believed to be low, but use it at your own discretion.
</div>

### What It Can Do

- Use the same Zotero tools as Codex and Claude Code: read papers, search and read your library, search scholarly literature, write notes, tag, edit metadata, import, and undo.
- Summarize papers with `paper_digest`, and read papers with the chat's own model.
- Take screenshots, images, and attached files as input, and see the figure crops and page images it reads.
- Its own slash commands, your own `agy` skills, and the plugin's skills appear in the `/` menu.
- Attach earlier chats, including Antigravity chats, as past chats.
- Chats resume where they left off, also after you switch to **Paper chat** and back.

### 1. Install and Sign In to the Antigravity CLI

Install the Antigravity CLI from Google (see [antigravity.google](https://antigravity.google)).
Then open a terminal, run:

```bash
agy
```

and finish the sign-in steps it shows.
You only need to do this once.

### 2. Add Antigravity in Zotero

1. Open Zotero &rarr; **Preferences** &rarr; **llm-for-zotero** &rarr; **Agent** tab.
2. Click **+ Add runtime** and choose **Antigravity**, then switch it on.
3. Click **Test connection** under **Connection**. When everything works, the status says **Connected and signed in.**
4. In the message box, click the **Agent** / **Chat** chip and pick **Antigravity**.

The settings have these options:

| Setting | What it does |
|---|---|
| **Model** | The model Antigravity uses. The list is read from your installed `agy`; click **Refresh** to load it again. **Default** uses Antigravity's own choice. |
| **Thinking** | How much the model thinks before it answers. The choices depend on the model. Chats start at **Medium**, so routine paper questions spend less time thinking; pick **High** for harder work, or **Default** to use `agy`'s own level. |
| **Permission level** | When Antigravity asks before it acts. This is the same setting as the permission chip in the chat. |
| **Advanced** &rarr; **Antigravity CLI path** | Optional. The full path to `agy`, if Zotero cannot find it. |

You can also pick the model and thinking level in the message box, as with the other runtimes.

### Permission Levels

| Level | What Antigravity does |
|---|---|
| **Default** | Asks before edits, commands, and Zotero writes. Zotero reads run without asking. |
| **Accept edits** | Edits files without asking, and asks before commands, deletions, and Zotero writes. |
| **Auto** (default) | Runs most tools without asking, and asks only before deleting. |
| **Plan** | Plans, and asks before it changes anything. |
| **Full access** | Runs every tool without asking, including commands and file changes, with the access your computer account has. Zotero asks you to confirm before you turn it on. |

Zotero note writes follow the permission chip: in **Auto** or **Accept edits** they run without a review card; in the other levels you approve each one.
Zotero tools that reach your computer, such as running commands, file access, and Zotero scripts, ask before they run in every level except **Full access**.

### How the Plugin Adapts to Antigravity

Antigravity works differently from the other runtimes in a few ways.
To keep it reliable, the plugin handles it specially.
Here is each difference in plain words.

- **A profile the plugin owns.**
  The Antigravity CLI lets the model use only as many tools as fit in a fixed size budget.
  Your own Antigravity plugins and skills used to take up that budget, so Zotero tools such as reading a whole paper were silently dropped.
  Since v3.9.21 the plugin starts Antigravity with its own configuration, so it sees the same Zotero tools as Codex and Claude Code.
  Your own Antigravity plugins, rules, and settings do not apply inside Zotero, and your sign-in is unchanged.
  Your own `agy` skills are still loaded.
- **Long results are read in full.**
  Antigravity shows its model only the start and end of a long tool result.
  The plugin tells it to read the saved full result before answering, so a summary of a long paper covers the middle too.
- **Standing instructions once per chat.**
  Antigravity gets its standing instructions once per chat, and again only when they change, which uses fewer tokens.
- **Fewer permission prompts for reading.**
  Reading files in your Zotero data folder, and the files you attach to the chat, does not ask for permission.
  These are files you already gave to Zotero or to the chat, so a prompt for each one would only slow you down.
- **Full access runs in its own process.**
  The Antigravity CLI can only skip all permission prompts when it is started that way.
  So when you choose **Full access**, the plugin starts a separate `agy` process with that setting, and the other levels keep using the normal one.
- **Inline Ask uses an API model.**
  The [Inline Ask](#inline-ask) card needs a fast, direct model call, so it runs on an API model from your model list, as it does for Claude Code.
- **Zotero tools for each chat.**
  Each Antigravity turn gets its own connection to the plugin's Zotero tools, limited to that chat.
  You do not need to edit any Antigravity configuration file.

### If It Does Not Work

| Problem | What to do |
|---|---|
| **The Antigravity CLI (agy) was not found** | Install `agy`, and check that `agy` runs in a terminal. The plugin looks in `~/.local/bin`, `/opt/homebrew/bin`, `/usr/local/bin`, and `/usr/bin` (on Windows, `%LOCALAPPDATA%\Programs\agy`). If it is somewhere else, paste the full path into **Advanced** &rarr; **Antigravity CLI path**. |
| `agy` starts, but replies fail | Antigravity is probably not signed in. Run `agy` in a terminal and sign in, then click **Test connection** again. |
| Antigravity does not use Zotero tools | Check that **Enable Zotero MCP tools for native Codex, Claude Code, and Antigravity turns** is on in **Agent** &rarr; **Zotero MCP**. |
| An Antigravity chat from before v3.9.21 forgot its earlier turns | The chat keeps its messages in Zotero, but Antigravity starts a new session for it on the plugin's own profile. |

---

## MinerU PDF Parsing

**MinerU** is an advanced PDF parsing engine that extracts high-fidelity Markdown from PDFs while preserving tables, equations, figures, and complex layouts that standard text extraction often mangles.

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/minerU.png" alt="Screenshot showing MinerU PDF parsing results in the plugin" width="716" height="483" loading="lazy" decoding="async">
</figure>

Parsed results are cached locally and reused in later conversations. When **Auto-parse newly added items** is enabled, newly added PDF attachments are sent to MinerU as they enter the Zotero library. If auto-parse is off, you can still parse selected or filtered PDFs from the **Manage Files** panel.

The MinerU cache is designed for AI, not as a second human PDF reader. Zotero stays the place where you read, annotate, and manage the original PDF. MinerU creates structured sidecar material that models can use: clean Markdown, section ranges, page hints, tables, equations, and extracted figure assets. This keeps the original Zotero UI mostly untouched while giving the assistant much better paper context than raw PDF text extraction.

For figure questions, MinerU acts as the index that locates each figure, while the image the model actually sees is a precise crop taken from the source PDF; see [Precise Figure Extraction](#precise-figure-extraction).

### How to Enable MinerU

1. Open Zotero &rarr; **Preferences** &rarr; **llm-for-zotero**.
2. Find the **MinerU** section and check **Enable MinerU**.
3. Keep cloud mode enabled, or check **Use local MinerU server** for local mode.
4. For cloud mode, optionally enter your own MinerU API key.
5. For local mode, run a self-hosted `mineru-api` server and keep the default base URL (`http://127.0.0.1:8000`) unless your server uses a different address.
6. To parse new imports automatically, check **Auto-parse newly added items**. Then add or import a PDF into your Zotero library. The plugin will parse newly added PDF attachments with MinerU and cache the result for future conversations.

### Using Your Own API Key

MinerU can start without an API key through the built-in API, but a personal key is strongly recommended. The built-in API may no longer be supported after **June 1, 2026**.

To get a free personal key:

1. Go to [mineru.net](https://mineru.net) and create an account.
2. Generate an API key in your account settings.
3. Paste the key into Zotero &rarr; **Preferences** &rarr; **llm-for-zotero** &rarr; **MinerU**.
4. Click **Test Connection** to verify.

When a personal API key is provided, the plugin calls the MinerU API directly at `https://mineru.net/api/v4`.

### Using a Local MinerU Server

Local MinerU server support was contributed by [@renyong18](https://github.com/renyong18) in [PR #152](https://github.com/yilewang/llm-for-zotero/pull/152).

Local mode sends PDFs to a self-hosted `mineru-api` server through `POST /file_parse` and stores the returned ZIP output in the same local cache format as cloud parsing. The default base URL is `http://127.0.0.1:8000`.

**Prerequisites for local mode:**

1. Install MinerU and run `mineru-api`; see the [MinerU docs](https://github.com/opendatalab/MinerU) for installation.
2. Make sure required models are downloaded. `mineru-api` lazy-loads on first request, so the first parse after starting the server or switching backend can take noticeably longer than steady state.

You can pick a `Backend` in the local section:

- `pipeline` (default) — general-purpose, multi-language, CPU-friendly.
- `vlm` — VLM-based, high accuracy on Chinese/English documents, requires GPU.
- `hybrid` — newer high-accuracy hybrid pipeline, multi-language, requires local compute.

`Test Connection` checks that the server process responds at `/health`; it does not guarantee that all models are warmed up.

**Start and stop the server automatically** (contributed by [@AkimioJR](https://github.com/AkimioJR) in [#530](https://github.com/yilewang/llm-for-zotero/pull/530)):

- Enter the command that starts the server, for example `mineru-api`.
- The plugin starts the server when it parses a PDF.
- It stops the server after a set idle time, to free memory and GPU memory. The default is 10 minutes.
- Preferences show the server status, with **Start** and **Stop** buttons.
- The server also stops when you quit Zotero.

With the default `127.0.0.1` address, PDFs stay on your machine. If you change the base URL to a LAN or remote server, PDFs are sent to that server.

**Pause / cancel limitation:** `mineru-api` exposes no cancel or DELETE endpoint, only `POST /file_parse`, `POST /tasks`, `GET /tasks/{id}`, `GET /tasks/{id}/result`, and `GET /health`. When you click Pause, the plugin stops the queue and aborts the HTTP wait, but the parse already running on the server keeps executing until it finishes, so GPU/CPU work will not stop immediately. Restart the `mineru-api` process yourself if you need to abort immediately, such as when switching backend without waiting.

### Managing MinerU Caches

The **MinerU** preferences tab includes a **Manage Files** panel for maintaining parsed PDF caches:

- Browse cached and uncached PDFs by collection, tag, title, author, year, and added date.
- Start parsing all visible files, only filtered files, or selected files.
- Repair local MinerU caches and synced packages when metadata or files drift.
- Delete all, filtered, selected, or single-item caches from the manager.
- Use tag filters, including automatic Zotero tags, to choose which papers are included in bulk actions.

Automatic cache management is event-driven. The plugin watches Zotero item additions, finds PDF attachments on regular items or standalone PDFs, and waits briefly before processing so Zotero can finish importing the file. If the Zotero item exists but the PDF file path or parent attachment list is not ready yet, the queue retries after short delays instead of failing immediately. Deleted attachments are removed from the queue, and already cached PDFs are skipped.

The queue respects the same filters as bulk parsing. It skips PDFs that already have a local MinerU cache or an available synced package, avoids duplicate queue entries, and shows live status through the MinerU dots: ready, processing, or failed. A normal metadata edit does not repeatedly reparse a finished PDF; modify events are mainly used to recover in-progress, failed, or file-readiness cases.

When a parse succeeds, the plugin writes a cache under Zotero's data directory in `llm-for-zotero-mineru/<attachmentId>/`. The canonical files include `full.md`, `manifest.json`, `content_list.json`, extracted assets such as images, and `_llm_source.json` provenance. The manifest is built for AI access: it maps section titles to character ranges, page hints, and section-level figures so the agent can read the relevant slice of `full.md` instead of loading the whole paper for every question.

After writing a MinerU cache, the plugin clears the stale in-memory text cache for that PDF. The next question can then use the better parsed text.
When a turn names a paper, paper reading keeps that paper's MinerU Markdown.

Advanced parsing filters can skip files before automatic or bulk parsing:

- **Skip files over N pages** controls the maximum page count used by Start All, Start Filtered, Start Selected, and auto-parse. The default is 100 pages.
- **Exclude PDFs by Filename** accepts comma-separated substrings, or regex patterns wrapped in `/slashes/`, for translated copies, supplements, or other files you do not want parsed automatically.

If **Sync MinerU cache with Zotero file sync** is enabled, the plugin can create companion ZIP attachments containing `full.md`, `manifest.json`, `content_list.json`, and extracted assets. Sync is optional and default-off. Existing local caches sync only when you request it from the MinerU tab, and synced packages can restore a missing local cache when needed. The repair path validates package metadata and content hashes, prunes duplicate packages for the same source PDF, removes orphaned local caches, and restores usable local cache folders from synced ZIP packages.

### Precise Figure Extraction

<figure class="rtd-doc-figure rtd-doc-figure--wide">
  <img src="/images/llm-for-zotero/figure_extraction.png" alt="Figures detected and cropped directly from source PDF pages, each outlined in red" width="1144" height="1968" loading="lazy" decoding="async">
</figure>

When Agent Mode answers a question about a figure — or saves a note that discusses one — it pulls a **precise, high-resolution crop straight from the source PDF**, using the MinerU cache only as an index.
Ask something like *"What does Figure 3 show?"* and the agent locates the figure from the MinerU parse, cuts a clean crop from the original PDF page, and reads that exact image, caption and panels included.

This is different from [Figure Interpretation](#figure-interpretation), where you take the screenshot yourself.
Here the agent finds and crops the figure for you, and those same crops are what get embedded when you save a figure to your notes.

| Step | What happens |
|---|---|
| **Index with MinerU** | The MinerU parse supplies figure labels, captions, and page hints. |
| **Crop from the PDF** | The figure image is cut directly from the original PDF page, not from MinerU's own images, so labels and panels stay sharp. |
| **Cache and reuse** | Each crop is fingerprinted against the PDF and reused by later questions and notes; the cache repairs itself when the source changes. |
| **Embed in notes** | Saving a figure note embeds the crop as `![Figure N](…)` and auto-imports it as a Zotero attachment. |

**Good to know:**

- **No setup.** Crops are produced by a small extraction runtime that the plugin downloads and manages per platform, so you never install Python or any other tool yourself.
- **Figures, not tables.** Tables are read as structured Markdown text from the MinerU parse, so figure extraction skips them by design.
- **Requires a MinerU cache.** Figure extraction needs the paper to be parsed by MinerU first. Without a cache, the agent falls back to captions and surrounding text and tells you it could not extract the figure image.
- **Figures inside the answer.** Since v3.9.22, an answer can place a paper figure inline, right in the text.
- **Every runtime sees the image.** Claude Code, Codex, and Antigravity see the figure crops and page images they read, not just text.
- **Cleaner crops.** A crop holds the whole figure, without page headers or body text. Detection finds captions beside the figure, captions without punctuation, and figures drawn inside a frame, and it stops at the gap between columns. Crops are also correct on Windows.

<div class="rtd-tip">
  <div class="rtd-admonition-title">Tip</div>
  Figure handling is governed by the <code>analyze-figures</code> skill, which requires <a href="#agent-mode-beta">Agent Mode</a>. Open the <a href="#skills">Skills</a> portal to tune how figures are located, interpreted, and embedded.
</div>

---

## Privacy and Data Flow

- In standard provider mode, paper content and user messages are sent to the model provider you configure.
- In local-model mode, requests go to the local OpenAI-compatible endpoint you configure.
- In WebChat mode, requests are relayed through the browser extension to `chatgpt.com`, `chat.deepseek.com`, or `gemini.google.com`.
- In cloud MinerU mode, PDFs selected for automatic or manual MinerU parsing are sent to MinerU.
- In local MinerU mode, PDFs selected for automatic or manual MinerU parsing are sent to the local or remote `mineru-api` server you configure.
- In Codex App Server and Claude Code modes, requests go through your local `codex` or Claude Code installation to OpenAI or Anthropic.
- In Antigravity mode, requests go through your local `agy` installation to Google.
- With general web search, search queries and the URLs the Agent reads are sent to the provider you select: Tavily, AnySearch, or DeepSeek.
- Scholarly search sends search terms and paper identifiers to OpenAlex, arXiv, Europe PMC, Crossref, and Semantic Scholar.
- Conversation history, cached paper context, the library index, usage statistics, and files the Agent saves are stored locally by the plugin.
- [Memory](#memory) files are stored locally, and their text is sent to your model as part of each chat.
- Other AI apps you connect through [Zotero MCP](#mcp-server) receive the library content they ask for, within the tools you allow.
- Agent Mode write operations are routed through reviewable actions and session undo where supported.

---

## Troubleshooting

| Symptom | What to check |
|---|---|
| **Test Connection fails** | Confirm the base URL, API key, model name, and provider protocol. |
| **The assistant cannot see a paper** | Reopen the PDF tab, then send a new message so the plugin can rebuild context. |
| **WebChat shows a red dot** | Keep the selected ChatGPT, DeepSeek, or Gemini tab open and confirm the latest Sync for Zotero extension is loaded. |
| **Gemini WebChat is rejected before sending** | Update both llm-for-zotero and Sync for Zotero, reload `gemini.google.com/app`, and confirm Gemini's composer is ready. |
| **Codex App Server fails** | Run `codex login`, confirm `codex` is on `PATH`, then click **Test connection** again. |
| **Claude Code mode hangs** | Read the **Bridge** status line in the Claude Code settings, press **Open log**, then press **Restart bridge**. See [If It Does Not Work](#3-if-it-does-not-work). |
| **Web search is unavailable** | In **Preferences** &rarr; **Agent** &rarr; **Web search**, test the selected provider. Web search works only in Agent chats, not in WebChat, Codex, or Claude Code. |
| **MinerU parsing fails** | Add a personal MinerU API key for cloud mode, or confirm your local `mineru-api` server responds at `/health`, then retry **Test Connection**. |
| **Another AI app cannot connect to Zotero** | Keep Zotero open, then copy the settings again from **Agent** &rarr; **Zotero MCP** &rarr; **Other AI apps**. A regenerated token disconnects apps that still use the old one. |
| **Library search misses papers it used to find** | Semantic Search was removed in v3.9.23. Check that **Library index** is on in **Customization**, and [open an issue](https://github.com/yilewang/llm-for-zotero/issues) with what you asked and what you expected to find. |

For bugs or unclear failures, please [open an issue](https://github.com/yilewang/llm-for-zotero/issues).

---

## Roadmap

- [x] Agent mode (beta)
- [x] MinerU PDF parsing
- [x] GitHub Copilot auth
- [x] WebChat mode (ChatGPT, DeepSeek, and Google Gemini web sync)
- [x] Standalone window mode ([#78](https://github.com/yilewang/llm-for-zotero/issues/78))
- [x] File-based notes (Obsidian, Logseq, any Markdown directory)
- [x] Claude Code integration
- [x] Codex App Server integration
- [x] Customized skills
- [x] Local MinerU support
- [x] Cross-device synchronization (MinerU cache)
- [x] Agent memory system
- [ ] Multiple-device chat history sync

---

## Community Plugins

- [Canvas Chat](https://github.com/ForsakenDelusion/zotero-canvas-chat) by [@ForsakenDelusion](https://github.com/ForsakenDelusion) adds a visual reading canvas where you can branch from paper chats or PDF excerpts and save selected paths as Zotero notes.
  It reuses LLM-for-Zotero's chat controls and the current chat's model.
  Updates to LLM-for-Zotero may affect compatibility.
- [Paper Translate for Zotero](https://github.com/Woif-sha/paper-translate-for-zotero) by [@Woif-sha](https://github.com/Woif-sha) translates selected text into Chinese in the Zotero reader.
  It reads the MinerU Markdown produced by LLM-for-Zotero for paper context and can translate selected or pasted text without a parsed paper.
  It can use the same local Codex CLI login as LLM-for-Zotero or use an API key.

These third-party plugins are maintained by their authors.
If you have built a plugin that works with LLM-for-Zotero, [open an issue](https://github.com/yilewang/llm-for-zotero/issues) or submit a PR to have it listed here.

---

## Frequently Asked Questions

**Is it free to use?**

Yes, the plugin is completely free and open source (AGPL v3). You only pay for API calls to your chosen provider. With Codex App Server, ChatGPT Plus subscribers can use their existing subscription without a separate API key.

**Does it work with local models?**

Yes. As long as the local model provides an OpenAI-compatible HTTP API, you can connect it by entering the appropriate API Base URL and key in settings.

**Is my data used to train models?**

The plugin does not train models. Data handling depends on the backend you choose: your configured API provider, local model, WebChat, Codex, Claude Code, or MinerU.

**How do I report a bug or request a feature?**

Please [open an issue](https://github.com/yilewang/llm-for-zotero/issues) on GitHub.

---

## Contributing & Support

Contributions are welcome! Whether it's bug reports, feature requests, or pull requests — feel free to [open an issue](https://github.com/yilewang/llm-for-zotero/issues) or submit a PR on [GitHub](https://github.com/yilewang/llm-for-zotero).

If you find this plugin helpful, consider:
- Leaving a star on [GitHub](https://github.com/yilewang/llm-for-zotero)
- [Buying me a coffee](https://buymeacoffee.com/yat.lok)
- Donating via Alipay QR code below:

<figure class="rtd-doc-figure rtd-doc-figure--qr">
  <img src="/images/llm-for-zotero/alipay.png" alt="Alipay donation QR code" width="200" height="221" loading="lazy" decoding="async">
</figure>

---

## Star History

[![Star History Chart](https://api.star-history.com/image?repos=yilewang/llm-for-zotero&type=date&legend=top-left)](https://www.star-history.com/?repos=yilewang%2Fllm-for-zotero&type=date&legend=top-left)
