<div align="right"><sub>Version: v1.0.0 · Last Updated: 2026-12-27</sub></div>

<div align="center">

# PsychAI Scientist

A Library-First, Human-in-the-Loop, and Privacy-Auditable AI Research Workbench for Behavioral Science

English | [繁體中文](./README.zh-TW.md) | [简体中文](./README.zh-CN.md) | [📖 Online Book & User Manual](https://8n98324n.github.io/tutorials/)

</div>

---

> 📖 Official Online Book (English Edition): Read the complete 15-chapter User Manual, Algorithm Principles Guide (74 Modules), and End-to-End Multimodal Worked Case Study directly in your browser at [https://8n98324n.github.io/tutorials/](https://8n98324n.github.io/tutorials/) (also accessible offline-free via the built-in `📖 eBook` button in the top toolbar, automatically synced with the latest online edition).  
> 📦 Pre-Loaded Worked Example Included: First launch automatically unpacks the complete Chapters 12–15 Multimodal Demo Project & Raw Dataset (`PsychAI_OmniDemo_v1`) — including all 75 analysis cards, 49 figures, and the full empirical manuscript — ready to inspect or re-run immediately.

PsychAI Scientist is an open-source, local-first, multi-language (English / 繁體中文 / 简体中文) desktop and web research workbench for psychology, behavioral science, and computational social science. This project is developed by Prof. Shiqun Liu (Ivan Liu), Artificial Intelligence and Positive Psychology Research Group, Bay Area School of Applied Psychology, Beijing Normal University ([Personal Webpage](https://basaps.bnu.edu.cn/szdw/zrjs/fg/ae50d47a263f4df38ab9fb3bac33f336.htm)).

Built on a Library-First Architecture, it delegates all deterministic multimodal feature extraction, statistics, psychometrics, machine learning, and modality-routed LLM inference directly to the standalone [`psychai`](https://github.com/8n98324n/psychai) Python library — preventing ad-hoc LLM script hallucinations while providing a zero-code, low-cognitive-load split-pane workbench.

## Interface Showcase

| Stage 1 · Ideation, Literature & Intro Drafting | Stage 4.1 · 9 Analysis Toolboxes & Live Multimodal Preview |
| :---: | :---: |
| ![Stage 1 Ideation and Intro](./docs/screenshots/en/01_stage1_ideation.png) | ![Stage 4 Nine Toolboxes](./docs/screenshots/en/02_stage4_toolboxes.png) |
| Stage 5 · Manuscript Drafting, Citation Audit & Submission Kit | Built-In Live-Synced Trilingual Online eBook Reader |
| ![Stage 5 Manuscript and Citations](./docs/screenshots/en/04_stage5_manuscript.png) | ![Built-in Online eBook Reader](./docs/screenshots/en/05_builtin_ebook.png) |

## Key Capabilities

- 5-Stage Empirical Pipeline + Multi-Track Workspace: Brainstorming & Intro Drafting → Experimental Design & OSF Preregistration → Cross-Node Data Collection & 4-Platform Acquisition (HuggingFace, Zenodo, OSF, Kaggle) → Six-Toolbox Analysis delegated to `psychai` → Data-Chained Manuscript Drafting & Multi-Model Anti-StatTheater Review, plus PRISMA Systematic Review, BabelDOC Bilingual PDF Reader, and Peer-Review Rebuttal Console.
- Mid-Stage Entry & Direct Local Folder Binding: Start a project directly from Stage 3 or Stage 4 and bind an existing local experiment folder without duplicating large raw media files.
- Hybrid Multi-Provider Model Router & Hard Air-Gap Privacy Lock: Unified routing across Cloud APIs, Subscription CLIs, Local Offline GPU (Ollama), and Remote SSH nodes, with a server-enforced Air-Gap Privacy Lock blocking all external egress for IRB-protected human data.
- Dual-Track Persistent Activity & Audit Log: Automatically records UI interactions, API durations (ms), and error traces into JSONL/Markdown audit logs with recursive redaction of all API keys, secrets, tokens, and base64 payloads.

## Quick Start

### Option 1: Zero-Install One-Click Launch (Recommended for Windows & Apple macOS)

No Python, Conda, Git, or terminal commands required — everything runs in an isolated `.runtime/` folder inside this directory (delete the folder to uninstall cleanly):

1. Click `Code` → `Download ZIP` on GitHub and unzip it anywhere on your computer.
2. Double-click the launcher for your OS:
   - Windows: double-click `Start_PsychAI_Scientist.bat`
   - Apple macOS (Apple Silicon & Intel): double-click `Start_PsychAI_Scientist.command` *(if macOS shows an unverified-developer warning on first run, right-click → Open once)*
3. On first launch, the launcher automatically downloads the lightweight `uv` engine, creates a portable Python 3.12 environment with precompiled packages (`dlib-bin`, MediaPipe, OpenSMILE, SciPy), fetches the `psychai` library and pre-trained models, and opens `http://127.0.0.1:8767` in your browser (~1–2 min first time; ~3 seconds on subsequent launches).

### Option 2: Developer / Existing Python Environment

```bash
# 1. Install the companion psychai library
pip install -e ../psychai

# 2. (Optional) Point to an external personal data directory so this repo stays 100% clean
export PSYCHAI_DATA_DIR="/path/to/your/personal_psychai_data"

# 3. Start the zero-dependency local server
python backend/server.py
# Open http://127.0.0.1:8767
```

## Large Language Model (LLM / MLLM) Installation & Setup

PsychAI Scientist supports four flexible ways to connect Large Language Models. You can mix and match them in `⚙ Settings` → `1. Model Connection Pool`, then assign models to specific roles (Literature, Analysis, Drafting, Review) in `2. Task Role Assignment`.

### Method 1: Cloud API Keys (Recommended — Fastest Setup & Highest Reasoning Quality)

Supported out of the box: Google Gemini, OpenAI, Anthropic Claude, DeepSeek, Alibaba DashScope (Qwen), Moonshot Kimi, Zhipu GLM, Volcengine Doubao, SiliconFlow, MiniMax, ModelScope, and any OpenAI-compatible API.

1. Obtain an API key from your preferred provider.
2. Open `⚙ Settings` → `1. Model Connection Pool`, choose the provider preset, paste your API key, and click `Test Connection`.
3. All keys are saved strictly locally in `<PSYCHAI_DATA_DIR>/config/secrets.env` and are never written into project exports or Git repositories.

### Method 2: Subscription CLI Agents (No Separate API Billing)

If you already subscribe to coding/research CLI tools, you can route tasks through them directly without separate API billing:
- Supported CLIs: Claude Code (`claude`), Codex CLI (`codex`), Antigravity CLI (`agy`), OpenCode (`opencode`), Qwen Code (`qwen`), Kimi CLI (`kimi`), ZCode (`zcode`), and CodeBuddy (`codebuddy`).
- Install the CLI globally, complete one-time login in your terminal, and enable the corresponding CLI preset in `⚙ Settings` → `1. Model Connection Pool`.

### Method 3: Local Free Offline Models via Ollama (For IRB Privacy & Offline Use)

Best for IRB-protected human-subject data, air-gapped offline environments, or zero API cost:

1. Download and install Ollama from https://ollama.com/download (Windows, macOS, or Linux).
2. Open a terminal and pull a model that fits your GPU VRAM or system RAM:
   ```bash
   # Lightweight general model (8 GB VRAM / 16 GB RAM)
   ollama pull qwen2.5:7b

   # Balanced academic writing & reasoning model (12–16 GB VRAM)
   ollama pull qwen2.5:14b

   # High-accuracy reasoning model (24 GB+ VRAM, e.g. RTX 3090 / 4090 / 5090 or Apple Silicon 32 GB+)
   ollama pull qwen2.5:32b

   # Multimodal vision-language model (for figure & facial image analysis)
   ollama pull qwen2.5vl:7b
   ```
3. Verify the local service is running (`ollama list` — Ollama listens on `http://127.0.0.1:11434/v1` by default).
4. In PsychAI Scientist, open `⚙ Settings` → `1. Model Connection Pool`, enable the local Ollama entry, and click `Test Connection`. You can also click `Air-Gap Privacy Mode` in the top bar to hard-block all external cloud traffic.

### Method 4: Remote Lab GPU Server (SSH Tunnel / vLLM / Remote Ollama)

To run large open-weight models (32B–72B) hosted on a university or lab GPU server:
```bash
# Forward the remote Ollama (11434) or vLLM (8000) port to localhost
ssh -N -L 11434:127.0.0.1:11434 user@your-lab-gpu-server
```
Then connect to `http://127.0.0.1:11434/v1` (or configure the SSH node directly in `⚙ Settings` → `1. Model Connection Pool`).

## Repository Structure

- `backend/` — Zero-dependency local HTTP server (85 REST API endpoints), unified multi-LLM router, scoped ReAct agent, 4-platform dataset acquirer, BabelDOC layout extractor, and thin bridges to `psychai`
- `ui_prototype/` — Full 3-language web UI (`i18n/strings.json`, `psychai_i18n.js`, `psychai_app.js`, `psychai_extensions.js`)
- `config/` — Sanitized `.example` templates only (no personal keys, projects, or datasets)
- `designer/` — Generic engineering & academic writing design skills
- `desktop/` & `*.bat`/`*.vbs` — Windows desktop launcher scripts
- `docs/` — Architecture & design documentation

## Third-Party Licenses & Compliance Notice

This project integrates, wraps, or adapts workflows and libraries from the open-source research community—including **ASReview** (Apache-2.0), **OpenScientist** (Apache-2.0), **BabelDOC** (AGPL-3.0), **PaperPush** (GPL-3.0), **IS2AI Thermal Landmarks** (MIT), **MediaPipe** (Apache-2.0), **PyMuPDF** (AGPL-3.0), **openSMILE** (MIT wrapper; underlying binary is **non-commercial academic research only** unless separately licensed from audEERING GmbH), and public benchmark datasets (**CREMA-D** ODbL v1.0, **BIDMC** ODC-By v1.0, **NeuroKit2** MIT, **GoEmotions** Apache-2.0, **KTH / UCI EEG** Open Research).

- All adapted/modified Apache-2.0, MIT, BSD, GPL-3.0, and AGPL-3.0 components are FSF-compatible with this repository's license, retain their original upstream copyright notices, and clearly document our modifications.
- Public datasets retain their own original licenses and are **not** covered by this repository's software license.
- See [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) for the complete license matrix, modification disclosures, and non-endorsement notice.

## License & Citation

This project is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0) — see [`LICENSE`](./LICENSE) for full terms.

If you use PsychAI Scientist in your research, software, or publications, please cite the following papers (also available via GitHub's "Cite this repository" button / [`CITATION.cff`](./CITATION.cff)):

1. Liu, I. (2026). PsychAI: An open-source data science toolkit for psychology researchers. *PsyArXiv*. https://doi.org/10.31234/sftna
2. Liu, I., Zhong, Q., Lin, L., Qiu, T., Lu, B., Kao, M.-H., & Ni, S. (2026). Addressing the psychological small-sample problem with multimodal large language models: Evidence from moral emotion recognition studies. *PsyArXiv*. https://doi.org/10.31234/wzffu_v1

```bibtex
@article{liu2026psychai_toolkit,
  author  = {Liu, Ivan},
  title   = {PsychAI: An Open-Source Data Science Toolkit for Psychology Researchers},
  journal = {PsyArXiv},
  year    = {2026},
  doi     = {10.31234/sftna},
  url     = {https://doi.org/10.31234/sftna}
}

@article{liu2026psychai_mllm,
  author  = {Liu, Ivan and Zhong, Qi and Lin, Lufeng and Qiu, Tong and Lu, Bin and Kao, Ming-Hung and Ni, Shiguang},
  title   = {Addressing the Psychological Small-Sample Problem with Multimodal Large Language Models: Evidence from Moral Emotion Recognition Studies},
  journal = {PsyArXiv},
  year    = {2026},
  doi     = {10.31234/wzffu_v1},
  url     = {https://doi.org/10.31234/wzffu_v1}
}
```

## AI Assistance & Authorship Disclosure

In accordance with open-science transparency standards, we clearly disclose the respective roles of the human author and AI tools in developing and operating this repository:

- Human Author Leadership (Prof. Shiqun Liu / Ivan Liu): Conceived the research vision, psychological and psychometric methodology, Library-First decoupled architecture, 5-stage empirical and PRISMA systematic review workflows, methodological guardrails, and privacy governance design; directed all feature iterations, conducted domain-level scientific auditing, and assumes full responsibility for the software and all scientific claims.
- Role of AI Coding Assistants (Development Time): Under continuous human architectural direction and review, AI coding agents (e.g., Antigravity/Gemini, Claude Code, Codex) assisted with implementation scaffolding, frontend UI components, trilingual (EN / zh-TW / zh-CN) localization, automated verification scripts, and documentation drafting. Every AI-assisted contribution was audited, executed against deterministic tests, and iteratively corrected by the human author prior to inclusion.
- Strict Runtime Boundaries of AI: All statistical tests, psychometrics, multimodal feature extraction, machine learning models, and figures are computed deterministically by the underlying Python library (`psychai`); LLMs never fabricate empirical numbers or statistical outputs. At runtime, LLMs operate strictly under human-in-the-loop checkpoints for literature assistance, whitelisted toolbox orchestration, manuscript drafting support, or optional blinded comparison.

## Open-Source Acknowledgments & Referenced Projects

PsychAI Scientist builds upon and adapts methodological workflows from several outstanding open-source scientific projects, which we gratefully acknowledge:

| Project | GitHub Repository | License | Role in PsychAI Scientist |
|---|---|---|---|
| OpenScientist | [openscientist-io/openscientist](https://github.com/openscientist-io/openscientist) | Open-Source | Inspires Stage 4.3 autonomous hypothesis falsification, counter-example stress testing, and evidence-tree auditing |
| PaperPush (Pachter Lab) | [pachterlab/paperpush](https://github.com/pachterlab/paperpush) | BSD-2-Clause | Powers Stage 5.5 pre-submission technical auditing (90+ venue profiles, double-blind leak scan, `.sub` metadata, OpenAlex reviewer finder) |
| BabelDOC (Immersive Translate) | [funstory-ai/BabelDOC](https://github.com/funstory-ai/BabelDOC) | Open-Source | Inspires the Bilingual PDF Reader and dual-column layout-preserving PDF extraction workflow |
| ASReview (van de Schoot et al., 2021) | [asreview/asreview](https://github.com/asreview/asreview) | Apache-2.0 | Inspires the PRISMA Stage 3 active-learning literature prioritization engine (TF-IDF + Double-Balance + Naive Bayes / LR / SVM + SAFE stopping rule & discovery curve; *Nature Machine Intelligence*, `10.1038/s42256-020-00287-7`) |
| Core Scientific & Runtime Backbones | [MediaPipe](https://github.com/google-ai-edge/mediapipe), [openSMILE](https://github.com/audeering/opensmile-python), [MNE-Python](https://github.com/mne-tools/mne-python), [SHAP](https://github.com/shap/shap), [scikit-learn](https://github.com/scikit-learn/scikit-learn), [XGBoost](https://github.com/dmlc/xgboost), [PyTorch](https://github.com/pytorch/pytorch), [statsmodels](https://github.com/statsmodels/statsmodels), [Plotly](https://github.com/plotly/plotly.py), [OpenCV](https://github.com/opencv/opencv), [Ollama](https://github.com/ollama/ollama), [uv](https://github.com/astral-sh/uv) | Apache-2.0 / MIT / BSD | Deterministic multimodal feature extraction, EEG topography, explainable ML, interactive visualization, local offline LLM serving, and zero-install portable environments |
