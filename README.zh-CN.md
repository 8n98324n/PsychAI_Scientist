<div align="right"><sub>版本：v1.0.0 · 最后更新：2026-12-27</sub></div>

<div align="center">

# PsychAI Scientist

基于函数库优先架构、人机协同与隐私稽核治理的行为科学端到端人工智能科研工作台

[English](./README.md) | [繁體中文](./README.zh-TW.md) | 简体中文 | [📖 在线电子书与使用手册](https://8n98324n.github.io/tutorials/zh/)

</div>

---

> 📖 官方在线电子书（简体中文版）：直接在浏览器阅读完整 15 章 《PsychAI Scientist 完整使用手册、74 项算法原理指南与端到端多模态实战案例》 — [https://8n98324n.github.io/tutorials/zh/](https://8n98324n.github.io/tutorials/zh/)（工具顶部亦内置 `📖 电子书` 按钮，自动与线上最新版实时同步）。  
> 📦 内置开箱即用实战范例：首次启动自动于本地解压载入 第 12–15 章完整多模态教学项目与十通道原始数据集（`PsychAI_OmniDemo_v1`），内含全部 75 张实证卡片、49 幅图表与完整论文，打开即可直接浏览或点击重跑。

PsychAI Scientist 是一套开源、本地优先、原生支持三语切换（English / 繁體中文 / 简体中文）的桌面与网页端科研工作台，专为心理学、情感计算、行为科学与计算社会科学研究者打造。本项目由北京师范大学湾区应用心理学院人工智能与积极心理课题组刘世群老师（[个人网页](https://basaps.bnu.edu.cn/szdw/zrjs/fg/ae50d47a263f4df38ab9fb3bac33f336.htm)）制作。

本系统采用函数库优先解耦架构（Library-First Architecture），将所有确定性多模态特征提取、统计方法、心理测量、机器学习、自然语言处理与计算机视觉流程全数委派予独立开源的 [`psychai`](https://github.com/8n98324n/psychai) Python 工具包执行——从根本上杜绝大语言模型即席写码幻觉，同时提供免写代码、低认知负荷的双栏卡片式操作界面。

## 界面预览

| 阶段 1 · 灵感发想、文献核查与绪论对话修稿 | 阶段 4.1 · 九大分析工具箱与实时多模态可视化 |
| :---: | :---: |
| ![阶段 1 绪论与发想](./docs/screenshots/zh/01_stage1_ideation.png) | ![阶段 4 九大分析工具箱](./docs/screenshots/zh/02_stage4_toolboxes.png) |
| 阶段 5 · 论文全文撰写、参考文献核查与一键投稿包 | 内置实时同步三语在线电子书阅读器 |
| ![阶段 5 论文与文献核查](./docs/screenshots/zh/04_stage5_manuscript.png) | ![内置在线电子书](./docs/screenshots/zh/05_builtin_ebook.png) |

## 核心特色

- 五阶段实证流程＋多轨道工作空间：
  - 阶段 1：Brainstorming 发想、绪论与假设撰写（支持个性化撰写风格 Skill）与文献 DOI／全文实核。
  - 阶段 2：实验设计、检定力分析、方法章节撰写与 OSF 预注册。
  - 阶段 3：本地文件夹免复制绑定，并内置四大公开平台数据集下载器（HuggingFace、Zenodo、OSF、Kaggle）。
  - 阶段 4（8 大分析工具箱＋受控工具箱对话＋OpenScientist 4.3 证伪）：
    1. 数据预处理与降维：缺失值填补、离群值缩尾、标准化、VIF 特征选择，以及 PCA / t-SNE / LDA 2D＋360° 互动 3D 分类空间图。
    2. 统计方法：ANOVA / LMM、阶层回归、路径分析 / SEM、中介与调节、相关／偏相关、非参数检定、Bootstrap、Holm / FDR。
    3. 心理测量（9 项完整方法）：ICC / Cronbach's α、McDonald's ω / 折半信度、再测信度、EFA / CFA、收敛与区别效度（AVE / CR / HTMT）、效标关联效度、测量恒等性、IRT / Rasch、心理测量网络分析。
    4. 机器学习：随机森林、XGBoost、SVM、MLP、Ridge / Lasso、k-NN、K-Means、阶层式分群。
    5. 自然语言处理（NLP 4 层进阶）：14 大类中英开放心理词典（POPL-v2）、词袋与 N-gram、TF-IDF + SVD、主题模型（含每主题独立彩色词云）、3D 标注原始文字互动 Word2Vec、FastText、RNN / Bi-LSTM、Transformer / 基础大语言模型表征。
    6. 计算机视觉（CV 4 层进阶）：色彩／HSV、Canny / Sobel 边缘、HOG、LBP / GLCM 纹理、ORB + BoVW、CNN 骨干、ViT 图块嵌入。
    7. 单模态生理与行为：MediaPipe 478 点面部表情、微表情识别（≤500ms 光流应变与起始–峰值–消退侦测）、语音声学、眼动追踪、脸部红外热成像、身体姿态、步态、心搏／HRV、皮电 EDA、脑电 EEG（三频段头顶俯视脑地形图 Topomap ＋ 360° 互动 3D 波形曲面）。
    8. 多模态融合：早期、晚期、混合、跨模态注意力融合（严格基于已保存的单模态成果）。
    - 另提供 💬 对话操作工具箱（受控白名单模式） 与 4.3 OpenScientist 科学证伪与假设证据树。
  - 阶段 5：目标期刊定位、防压缩分章精写（支持个性化撰写风格 Skill）、全文文献查核、多模型联审、5.5 PaperPush 投稿前合规体检，以及 5.6 投稿全套文件与 7 大出版社模板（Elsevier、Springer Nature、APA、SAGE、IEEE、ACM、Wiley/T&F）。
  - 另内置 PRISMA 系统性综述、双语 PDF 精读器、审稿回复工作台 与右上角 ⚡ 万能助手 (文件/脚本)。
- 混合多模型路由与硬性气隙离线锁定：支持云端 API、订阅制 CLI、本地离线 GPU（Ollama / vLLM）与远程 SSH，开启 气隙离线模式 即硬性阻断外部连接，保护受 IRB 管制的真人受试者数据。

---

## 安装说明

### 方式一：Windows ／ macOS 免安装一键双击启动（最推荐）

完全无须预先安装 Python、Anaconda 或 Git——所有运行环境均隔离在本文件夹的 `.runtime/`（删除文件夹即可干净卸载）：

1. 在 GitHub 右上角点击 `Code` → `Download ZIP` 并解压至任意文件夹（建议避开含特殊符号的路径）。
2. 按操作系统双击启动器：
   - Windows 用户：双击 `start_psychai_scientist.bat`（或双击 `PsychAI_Scientist_Desktop.bat` 以独立窗口启动）。
   - Apple macOS 用户（Apple Silicon / Intel）：双击 `Start_PsychAI_Scientist.command` *（首次运行若弹出未验证开发者提示，请右键文件 → 点击“打开”一次即可）*。
3. 首次启动会自动下载轻量引擎 `uv`、创建独立 Python 3.12 环境、安装 `requirements-portable.txt`（中国大陆直连较慢会自动切换清华 PyPI 镜像），并自动补齐 `psychai` 核心函数库与模型后打开浏览器进入 `http://127.0.0.1:8767`（首次约 1–2 分钟；第二次以后仅需约 3 秒）。

### 方式二：开发者／既有 Python / Conda 环境安装（Windows / macOS / Linux / WSL）

要求：Python 3.10–3.12：

```bash
# 1. 将两个仓库并排 clone 在同一个父文件夹下
git clone https://github.com/8n98324n/psychai.git
git clone https://github.com/8n98324n/PsychAI_Scientist.git

# 2. 创建并激活独立虚拟环境（Conda 或 venv 均可）
conda create -n psychai python=3.12 -y
conda activate psychai

# 3. 安装依赖包与核心函数库 psychai（推荐中国大陆用户使用清华镜像）
cd PsychAI_Scientist
pip install -r requirements-portable.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
pip install -e ../psychai -i https://pypi.tuna.tsinghua.edu.cn/simple

# 4. （建议）指定外部个人数据目录，保持开源仓库 100% 干净无个人数据
export PSYCHAI_DATA_DIR="/path/to/your/personal_psychai_data"   # Linux / macOS / WSL
# Windows PowerShell：$env:PSYCHAI_DATA_DIR="D:\MyPsychAIData"

# 5. 启动本地后端服务器
python backend/server.py
```

启动后在 Chrome 或 Edge 打开 `http://127.0.0.1:8767` 即可使用。

### 大语言模型（LLM / MLLM）安装与连接配置

PsychAI Scientist 支持四种大模型接入方式，可在右上角 `⚙ 设置` → `1. 模型连接池` 自由混搭，再到 `2. 任务角色指派` 为文献、分析、写作与审稿分别指定模型：

#### 方式 1：云端 API Key（最推荐：免高端显卡、配置最快、推理与写作能力最强）

内置支持：DeepSeek、阿里云百炼（Qwen）、月之暗面 Kimi、智谱 GLM、字节豆包、硅基流动、MiniMax、魔搭 ModelScope、OpenAI、Google Gemini、Anthropic Claude 及任何 OpenAI 兼容端点。

1. 前往所选模型平台申请 API Key。
2. 在 `⚙ 设置` → `1. 模型连接池` 选择对应厂商模板、粘贴 API Key 并点击“测试连接”。
3. 所有密钥仅保存在本地 `<PSYCHAI_DATA_DIR>/config/secrets.env`，绝不会写入项目导出文件或 Git 仓库。

#### 方式 2：订阅制 CLI 代理（直接沿用现有订阅，免额外 API 计费）

支持：Claude Code（`claude`）、Codex CLI（`codex`）、Antigravity CLI（`agy`）、OpenCode（`opencode`）、Qwen Code（`qwen`）、Kimi CLI（`kimi`）、ZCode（`zcode`）、CodeBuddy（`codebuddy`）。先在本地终端安装并完成一次登录，再在 `⚙ 设置` → `1. 模型连接池` 启用对应 CLI 模板即可。

#### 方式 3：本地免费离线模型 Ollama（适合 IRB 隐私保护与离线环境）

适合受 IRB 保护的真人被试数据、断网环境或零 API 费用试用：

1. 前往 https://ollama.com/download 下载并安装 Ollama（支持 Windows、macOS、Linux）。
2. 打开终端，按电脑显存（VRAM）或内存容量拉取合适的模型：
   ```bash
   # 轻量通用模型（8 GB 显存 / 16 GB 内存即可流畅运行）
   ollama pull qwen2.5:7b

   # 进阶学术写作与推理模型（建议 12–16 GB 显存）
   ollama pull qwen2.5:14b

   # 高精度长推理模型（建议 24 GB 以上显存，如 RTX 3090 / 4090 / 5090 或 Apple Silicon 32 GB+）
   ollama pull qwen2.5:32b

   # 多模态视觉语言模型（用于图表解读与面部图像分析）
   ollama pull qwen2.5vl:7b
   ```
3. 确认服务已启动（执行 `ollama list`，默认监听 `http://127.0.0.1:11434/v1`；Windows 桌面启动器也会自动拉起 Ollama）。
4. 回到界面 `⚙ 设置` → `1. 模型连接池` 启用本地 Ollama 并点击“测试连接”。若处理敏感临床数据，可开启顶部“气隙离线隐私模式”硬性阻断所有云端外连。

#### 方式 4：远程实验室 GPU 服务器（SSH 隧道 / vLLM / 远程 Ollama）

若实验室有大型 GPU 服务器部署 32B–72B 开源模型，可通过 SSH 端口转发直连：
```bash
# 将远程 Ollama (11434) 或 vLLM (8000) 映射到本地
ssh -N -L 11434:127.0.0.1:11434 user@your-lab-gpu-server
```
接着在 `⚙ 设置` → `1. 模型连接池` 连接 `http://127.0.0.1:11434/v1`（或直接添加 SSH 节点）。

---

## 数据集下载与挂载说明

PsychAI Scientist 提供 三种方式 快速获取与挂载研究数据（支持免复制原文件直接分析）：

### 方法 1：使用系统内置“四大公开平台数据集下载器”

1. 进入 `阶段 3（数据收集）` 或右上角 `⚙ 设置` → `4. 共用数据集总库`。
2. 选择平台并输入关键字或数据集 ID 一键下载：
   - HuggingFace Hub（例：`dair-ai/emotion`、`go_emotions`、`meld`）— 免密钥即可下载公开数据集（中国大陆可配置 `HF_ENDPOINT=https://hf-mirror.com` 镜像加速；受限数据集可填 `HF_TOKEN`）。
   - Zenodo（例：RAVDESS 记录编号 `1188976`）— 免密钥直接下载。
   - OSF (Open Science Framework)（例：5 位项目 ID）— 免密钥直接下载。
   - Kaggle（例：`ejlok1/cremad`）— 在设置填入 `KAGGLE_USERNAME` 与 `KAGGLE_KEY` 即可下载。
3. 下载完成后会自动存入 `<PSYCHAI_DATA_DIR>/datasets_downloads/`，可立即在阶段 3 挂载分析。

### 方法 2：推荐快速试用的公开基准数据集

| 模态类型 | 推荐公开数据集 | 下载来源 | 常见文件格式 |
|---|---|---|---|
| 面部表情 / 微表情 / 语音 | RAVDESS（视听情绪语音与视频数据库） | [Zenodo #1188976](https://zenodo.org/records/1188976) | `.mp4`、`.wav` |
| 多模态视听情绪 | CREMA-D（多模态情绪表演数据集） | [GitHub / Kaggle](https://github.com/CheyneyComputerScience/CREMA-D) | `.flv/.mp4`、`.wav` |
| 脑电信号 (EEG) | UCI EEG Alcoholism / OpenNeuro / MNE 示例 | [UCI ML Repo](https://archive.ics.uci.edu/dataset/121/eeg+database) / `mne.datasets` | `.edf`、`.bdf`、`.mat`、`.csv` |
| 文本 / NLP 与心理测量 | GoEmotions / DAIR-AI Emotion | [HuggingFace `dair-ai/emotion`](https://huggingface.co/datasets/dair-ai/emotion) | `.csv`、`.txt` |

### 方法 3：直接绑定您本地的实验文件夹（零复制）

1. 将实验文件放在任意本地文件夹，例如：
   ```text
   My_Experiment_Data/
   ├── survey_scores.csv          # 量表分数、因变量 DV 与人口学表格
   ├── transcripts/               # 选填：.txt 逐字稿（或放在 CSV 文本列中）
   ├── videos/                    # 选填：.mp4 / .avi 人脸或姿态视频
   ├── audio/                     # 选填：.wav / .mp3 语音录音
   └── eeg/                       # 选填：.edf / .bdf / .fif / .mat / .csv 脑电文件
   ```
2. 在 `阶段 3`（或 `📁 项目总管`）点击 绑定本地文件夹 并选择 `My_Experiment_Data/`。
3. 系统将原地读取文件（不占额外硬盘空间），并将所有实算 CSV、300 DPI 图表与互动 Plotly 图档统一输出至 `My_Experiment_Data/psychai_outputs/`。

---

## 仓库结构

- `backend/` — 零第三方框架依赖的本地 HTTP 服务器、多模型路由、受控 ReAct 研究代理、受控工具箱对话调度器、个性化写作风格 Skill 引擎、四平台公开数据集获取器与 `psychai` 桥接层
- `ui_prototype/` — 完整三语互动前端界面（`i18n/strings.json`、`i18n/glossary.json`、`psychai_i18n.js`、`psychai_glossary.js`、`psychai_app.js`、`psychai_extensions.js`）
- `config/` — 仅含去个性化 `.example` 模板与 `journal_submission_templates.json`（不含任何个人密钥、项目或数据集）
- `designer/` — 通用系统工程与学术写作规范 Skill
- `desktop/` 与 `*.bat`/`*.vbs`/`*.command` — 跨平台启动器脚本
- `docs/` — 系统架构与设计文档


## 开源许可与引用方式

本项目采用 GNU Affero General Public License v3.0（AGPL-3.0） 开源许可，完整条款请参阅 [`LICENSE`](./LICENSE)。

若您在研究、软件或学术论文中使用 PsychAI Scientist，请引用以下文献（也可直接点击 GitHub 右侧的 “Cite this repository” 或参考 [`CITATION.cff`](./CITATION.cff)）：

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

## AI 辅助开发与作者贡献说明

本项目秉持开放科学与学术透明原则，明确披露人类作者与人工智能（AI）在研发与运行中的分工：

- 人类作者核心主导（刘世群 / Ivan Liu）：提出全部研究构想、心理学与心理测量方法学规范、函数库优先（Library-First） 解耦架构、五阶段实证与 PRISMA 系统综述流程设计、防数据泄漏与隐私气隙治理机制、全部交互需求与功能验收，并对所有计算结果、统计报表与学术表述承担最终责任。
- AI 编程助手的角色（开发期）：在人类作者的架构指令与逐项审查下，AI 编程代理（如 Antigravity/Gemini、Claude Code、Codex 等）参与了代码骨架实现、前端界面组件编写、三语（英／繁／简）本地化翻译、自动化验证脚本与文档草拟；所有由 AI 生成的代码均经人工审阅、本地确定性脚本验证与反复实测纠错后方才合入仓库。
- AI 在系统运行期的严格边界：所有统计检验、心理测量、多模态特征提取、机器学习与图表面板均由底层确定性 Python 库（`psychai`）实算产生，严禁大语言模型编造任何数据或统计量；大语言模型仅在用户明确授权的步骤中担任受控的文献辅助、工具箱白名单调度、文本润色或可选独立对照评委角色（人机协同，Human-in-the-Loop）。

## 开源致谢与参考项目

PsychAI Scientist 在研发与方法学设计中参考并整合了以下优秀开源科研项目，特此致谢并列出原始仓库与许可信息：

| 项目名称 | GitHub 仓库 | 开源许可 | 在本系统中的应用 |
|---|---|---|---|
| OpenScientist | [openscientist-io/openscientist](https://github.com/openscientist-io/openscientist) | Open-Source | 启发并用于 阶段 4.3 科学证伪、反例压力测试与假设证据树审计 |
| PaperPush（Pachter Lab） | [pachterlab/paperpush](https://github.com/pachterlab/paperpush) | BSD-2-Clause | 启发并用于 阶段 5.5 投稿前技术合规体检（90+ 期刊规则、双盲匿名泄漏扫描、`.sub` 元数据与 OpenAlex 无利益冲突审稿人检索） |
| BabelDOC（沉浸式翻译团队） | [funstory-ai/BabelDOC](https://github.com/funstory-ai/BabelDOC) | Open-Source | 启发并用于 双语 PDF 精读器 与双栏学术论文版面保真提取流程 |
| ASReview（van de Schoot et al., 2021） | [asreview/asreview](https://github.com/asreview/asreview) | Apache-2.0 | 启发并用于 PRISMA 阶段 3 主动学习文献筛选排序引擎（TF-IDF + 动态双重平衡 + Naive Bayes / LR / SVM + SAFE 停止规则与发现曲线；*Nature Machine Intelligence*, `10.1038/s42256-020-00287-7`） |
| 核心科研与运行底层库 | [MediaPipe](https://github.com/google-ai-edge/mediapipe)、[openSMILE](https://github.com/audeering/opensmile-python)、[MNE-Python](https://github.com/mne-tools/mne-python)、[SHAP](https://github.com/shap/shap)、[scikit-learn](https://github.com/scikit-learn/scikit-learn)、[XGBoost](https://github.com/dmlc/xgboost)、[PyTorch](https://github.com/pytorch/pytorch)、[statsmodels](https://github.com/statsmodels/statsmodels)、[Plotly](https://github.com/plotly/plotly.py)、[OpenCV](https://github.com/opencv/opencv)、[Ollama](https://github.com/ollama/ollama)、[uv](https://github.com/astral-sh/uv) | Apache-2.0 / MIT / BSD | 确定性多模态特征提取、脑电地形图、可解释机器学习、互动可视化、本地离线大模型与免安装便携运行环境 |

---

## 第三方开源授权与版权宣告

本项目整合、封装或改写参考了多项开源科研项目与工具函数库，包括 **ASReview**（Apache-2.0）、**OpenScientist**（Apache-2.0）、**BabelDOC**（AGPL-3.0）、**PaperPush**（GPL-3.0）、**IS2AI 红外热成像地标**（MIT）、**MediaPipe**（Apache-2.0）、**PyMuPDF**（AGPL-3.0）、**openSMILE**（Python 封装为 MIT，但底层引擎仅限**非商业学术研究免费使用**，商业用途需另向 audEERING GmbH 获取授权），以及公开教学数据集（**CREMA-D** ODbL v1.0、**BIDMC** ODC-By v1.0、**NeuroKit2** MIT、**GoEmotions** Apache-2.0、**KTH / UCI EEG** 学术研究授权）。

- 所有改写或整合自 Apache-2.0、MIT、BSD、GPL-3.0 与 AGPL-3.0 项目的模块均与本仓库授权条款完全兼容，并依法保留原作者版权声明与修改说明（不代表原作者或机构的背书）。
- 公开数据集一律保留其原始授权条款，**不适用**本仓库的代码开源协议，仅供学术研究与教学示范。
- 完整第三方开源软件、预训练模型与数据集授权清册请见 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。
