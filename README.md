<div align="center">

# PsychAI Scientist

**A Library-First, Human-in-the-Loop, and Privacy-Auditable AI Research Workbench for Behavioral Science**

**English** | [繁體中文](./README.zh-TW.md) | [简体中文](./README.zh-CN.md)

</div>

---

PsychAI Scientist is an open-source, local-first, multi-language (**English / 繁體中文 / 简体中文**) desktop and web research workbench for psychology, behavioral science, and computational social science.

Built on a **Library-First Architecture**, it delegates all deterministic multimodal feature extraction, statistics, psychometrics, machine learning, and modality-routed LLM inference directly to the standalone [`psychai`](https://github.com/8n98324n/psychai) Python library — preventing ad-hoc LLM script hallucinations while providing a zero-code, low-cognitive-load split-pane workbench.

## Key Capabilities

- **5-Stage Empirical Pipeline + Multi-Track Workspace**: Brainstorming & Intro Drafting → Experimental Design & OSF Preregistration → Cross-Node Data Collection & 4-Platform Acquisition (HuggingFace, Zenodo, OSF, Kaggle) → Six-Toolbox Analysis delegated to `psychai` → Data-Chained Manuscript Drafting & Multi-Model Anti-StatTheater Review, plus **PRISMA Systematic Review**, **BabelDOC Bilingual PDF Reader**, and **Peer-Review Rebuttal Console**.
- **Mid-Stage Entry & Direct Local Folder Binding**: Start a project directly from Stage 3 or Stage 4 and bind an existing local experiment folder without duplicating large raw media files.
- **Hybrid Multi-Provider Model Router & Hard Air-Gap Privacy Lock**: Unified routing across Cloud APIs, Subscription CLIs, Local Offline GPU (Ollama), and Remote SSH nodes, with a server-enforced **Air-Gap Privacy Lock** blocking all external egress for IRB-protected human data.
- **Dual-Track Persistent Activity & Audit Log**: Automatically records UI interactions, API durations (ms), and error traces into JSONL/Markdown audit logs with recursive redaction of all API keys, secrets, tokens, and base64 payloads.

## Quick Start

### Option 1: Zero-Install One-Click Launch (Recommended for Windows & Apple macOS)

No Python, Conda, Git, or terminal commands required — everything runs in an isolated `.runtime/` folder inside this directory (delete the folder to uninstall cleanly):

1. Click **`Code` → `Download ZIP`** on GitHub and unzip it anywhere on your computer.
2. Double-click the launcher for your OS:
   - **Windows**: double-click **`Start_PsychAI_Scientist.bat`**
   - **Apple macOS (Apple Silicon & Intel)**: double-click **`Start_PsychAI_Scientist.command`** *(if macOS shows an unverified-developer warning on first run, right-click → **Open** once)*
3. On first launch, the launcher automatically downloads the lightweight `uv` engine, creates a portable Python 3.12 environment with precompiled packages (`dlib-bin`, MediaPipe, OpenSMILE, SciPy), fetches the `psychai` library and pre-trained models, and opens **`http://127.0.0.1:8767`** in your browser (~1–2 min first time; **~3 seconds** on subsequent launches).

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

## Repository Structure

- `backend/` — Zero-dependency local HTTP server (85 REST API endpoints), unified multi-LLM router, scoped ReAct agent, 4-platform dataset acquirer, BabelDOC layout extractor, and thin bridges to `psychai`
- `ui_prototype/` — Full 3-language web UI (`i18n/strings.json`, `psychai_i18n.js`, `psychai_app.js`, `psychai_extensions.js`)
- `config/` — Sanitized `.example` templates only (no personal keys, projects, or datasets)
- `designer/` — Generic engineering & academic writing design skills
- `desktop/` & `*.bat`/`*.vbs` — Windows desktop launcher scripts
- `docs/` — Architecture & design documentation


## License & Citation

This project is licensed under the **GNU Affero General Public License v3.0 (AGPL-3.0)** — see [`LICENSE`](./LICENSE) for full terms.

If you use PsychAI Scientist in your research, software, or publications, please cite the following papers (also available via GitHub's **"Cite this repository"** button / [`CITATION.cff`](./CITATION.cff)):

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
