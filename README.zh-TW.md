<div align="right"><sub>版本：v1.0.0 · 最後更新：2026-12-27</sub></div>

<div align="center">

# PsychAI Scientist

基於函式庫優先架構、人機協同與隱私稽核治理之行為科學端到端人工智慧科研工作台

[English](./README.md) | 繁體中文 | [简体中文](./README.zh-CN.md) | [📖 線上電子書與使用手冊](https://8n98324n.github.io/tutorials/zh-TW/)

</div>

---

> 📖 官方線上電子書（繁體中文版）：直接在瀏覽器閱讀完整 15 章 《PsychAI Scientist 完整使用手冊、74 項演算法原理指南與端到端多模態實戰案例》 — [https://8n98324n.github.io/tutorials/zh-TW/](https://8n98324n.github.io/tutorials/zh-TW/)（工具頂部亦內建 `📖 電子書` 按鈕，自動與線上最新版即時同步）。  
> 📦 內建開箱即用實戰範例：首次啟動自動於本機解壓載入 第 12–15 章完整多模態教學專案與十通道原始資料集（`PsychAI_OmniDemo_v1`），內含全部 75 張實證卡片、49 幅圖表與完整論文，打開即可直接瀏覽或點選重跑。

PsychAI Scientist 是一套開源、本機優先、原生支援三語切換（English / 繁體中文 / 简体中文）之桌面與網頁端科研工作台，專為心理學、情感計算、行為科學與計算社會科學研究者打造。本專案由北京師範大學灣區應用心理學院人工智能與積極心理課題組劉世群老師（[個人網頁](https://basaps.bnu.edu.cn/szdw/zrjs/fg/ae50d47a263f4df38ab9fb3bac33f336.htm)）製作。

本系統採用函式庫優先解耦架構（Library-First Architecture），將所有確定性多模態特徵萃取、統計方法、心理測量、機器學習、自然語言處理與計算機視覺流程全數委派予獨立開源的 [`psychai`](https://github.com/8n98324n/psychai) Python 工具包執行——從根本上杜絕大語言模型即席寫碼幻覺，同時提供免寫程式、低認知負荷的雙欄卡片式操作介面。

## 介面預覽

| 階段 1 · 靈感發想、文獻核查與緒論對話修稿 | 階段 4.1 · 九大分析工具箱與即時多模態可視化 |
| :---: | :---: |
| ![階段 1 緒論與發想](./docs/screenshots/zh/01_stage1_ideation.png) | ![階段 4 九大分析工具箱](./docs/screenshots/zh/02_stage4_toolboxes.png) |
| 階段 5 · 論文全文撰寫、參考文獻核查與一鍵投稿包 | 內建即時同步三語線上電子書閱讀器 |
| ![階段 5 論文與文獻核查](./docs/screenshots/zh/04_stage5_manuscript.png) | ![內建線上電子書](./docs/screenshots/zh/05_builtin_ebook.png) |

## 核心特色

- 五階段實證流程＋多軌道工作空間：
  - 階段 1：Brainstorming 發想、緒論與假設撰寫（支援個人化撰寫風格 Skill）與文獻 DOI／全文實核。
  - 階段 2：實驗設計、檢定力分析、方法章節撰寫與 OSF 預註冊。
  - 階段 3：本機資料夾免複製綁定，並內建四大公開平台資料集下載器（HuggingFace、Zenodo、OSF、Kaggle）。
  - 階段 4（8 大分析工具箱＋受控工具箱對話＋OpenScientist 4.3 證偽）：
    1. 數據預處理與降維：缺失值填補、離群值縮尾、標準化、VIF 特徵選擇，以及 PCA / t-SNE / LDA 2D＋360° 互動 3D 分類空間圖。
    2. 統計方法：ANOVA / LMM、階層迴歸、路徑分析 / SEM、中介與調節、相關／偏相關、無母數檢定、Bootstrap、Holm / FDR。
    3. 心理測量（9 項完整方法）：ICC / Cronbach's α、McDonald's ω / 折半信度、再測信度、EFA / CFA、收斂與區別效度（AVE / CR / HTMT）、效標關聯效度、測量恆等性、IRT / Rasch、心理測量網路分析。
    4. 機器學習：隨機森林、XGBoost、SVM、MLP、Ridge / Lasso、k-NN、K-Means、階層式分群。
    5. 自然語言處理（NLP 4 層進階）：14 大類中英開放心理詞典（POPL-v2）、詞袋與 N-gram、TF-IDF + SVD、主題模型（含每主題獨立彩色詞雲）、3D 標註原始文字互動 Word2Vec、FastText、RNN / Bi-LSTM、Transformer / 基礎大語言模型表徵。
    6. 計算機視覺（CV 4 層進階）：色彩／HSV、Canny / Sobel 邊緣、HOG、LBP / GLCM 紋理、ORB + BoVW、CNN 骨幹、ViT 圖塊嵌入。
    7. 單模態生理與行為：MediaPipe 478 點面部表情、微表情識別（≤500ms 光流應變與起始–峰值–消退偵測）、語音聲學、眼動追蹤、臉部紅外熱成像、身體姿態、步態、心搏／HRV、皮電 EDA、腦電 EEG（三頻段頭頂俯視腦地形圖 Topomap ＋ 360° 互動 3D 波形曲面）。
    8. 多模態融合：早期、晚期、混合、跨模態注意力融合（嚴格基於已保存之單模態成果）。
    - 另提供 💬 對話操作工具箱（受控白名單模式） 與 4.3 OpenScientist 科學證偽與假設證據樹。
  - 階段 5：目標期刊定位、防壓縮分章精寫（支援個人化撰寫風格 Skill）、全文文獻查核、多模型聯審、5.5 PaperPush 投稿前合規體檢，以及 5.6 投稿全套文件與 7 大出版社模板（Elsevier、Springer Nature、APA、SAGE、IEEE、ACM、Wiley/T&F）。
  - 另內建 PRISMA 系統性綜述、雙語 PDF 精讀器、審稿回覆工作台 與右上角 ⚡ 萬用助手 (檔案/腳本)。
- 混合多模型路由與硬性氣隙離線鎖定：支援雲端 API、訂閱制 CLI、本機離線 GPU（Ollama / vLLM）與遠端 SSH，開啟 氣隙離線模式 即硬性阻斷外部連線，保護受 IRB 管制之真人受試者數據。

---

## 安裝說明

### 方式一：Windows ／ macOS 免安裝一鍵雙擊啟動（最推薦）

完全無須預先安裝 Python、Anaconda 或 Git——所有執行環境皆隔離於本資料夾的 `.runtime/`（刪除資料夾即可乾淨移除）：

1. 在 GitHub 右上角點擊 `Code` → `Download ZIP` 並解壓縮至任意資料夾（建議避開含特殊符號之路徑）。
2. 依作業系統雙擊啟動器：
   - Windows 用戶：雙擊 `start_psychai_scientist.bat`（或雙擊 `PsychAI_Scientist_Desktop.bat` 以獨立視窗啟動）。
   - Apple macOS 用戶（Apple Silicon / Intel）：雙擊 `Start_PsychAI_Scientist.command` *（首次執行若跳出未驗證開發者提示，請對檔案按右鍵 → 點選「打開」一次即可）*。
3. 首次啟動會自動下載輕量引擎 `uv`、建立獨立 Python 3.12 環境、安裝 `requirements-portable.txt`（若直連較慢會自動切換清華 PyPI 鏡像），並自動補齊 `psychai` 核心函式庫與模型後開啟瀏覽器進入 `http://127.0.0.1:8767`（首次約 1–2 分鐘；第二次以後僅需約 3 秒）。

### 方式二：開發者／既有 Python / Conda 環境安裝（Windows / macOS / Linux / WSL）

需求：Python 3.10–3.12：

```bash
# 1. 將兩個倉庫並排 clone 在同一個父資料夾下
git clone https://github.com/8n98324n/psychai.git
git clone https://github.com/8n98324n/PsychAI_Scientist.git

# 2. 建立並啟用獨立虛擬環境（Conda 或 venv 皆可）
conda create -n psychai python=3.12 -y
conda activate psychai

# 3. 安裝依賴套件與核心函式庫 psychai
cd PsychAI_Scientist
pip install -r requirements-portable.txt
pip install -e ../psychai

# （中國大陸用戶可使用清華鏡像加速安裝）
# pip install -r requirements-portable.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
# pip install -e ../psychai -i https://pypi.tuna.tsinghua.edu.cn/simple

# 4. （建議）設定外部個人資料目錄，使開源倉庫保持 100% 乾淨無個人資料
export PSYCHAI_DATA_DIR="/path/to/your/personal_psychai_data"   # Linux / macOS / WSL
# Windows PowerShell：$env:PSYCHAI_DATA_DIR="D:\MyPsychAIData"

# 5. 啟動本機後端伺服器
python backend/server.py
```

啟動後以 Chrome 或 Edge 開啟 `http://127.0.0.1:8767` 即可使用。

### 大語言模型（LLM / MLLM）安裝與連線設定

PsychAI Scientist 支援四種大模型接入方式，可於右上角 `⚙ 設定` → `1. 模型連線池` 自由混搭，再到 `2. 任務角色指派` 為文獻、分析、寫作與審稿分別指定模型：

#### 方式 1：雲端 API Key（最推薦：免高階顯示卡、設定最快、推理與寫作能力最強）

內建支援：OpenAI、Google Gemini、Anthropic Claude、DeepSeek、阿里雲百煉（Qwen）、月之暗面 Kimi、智譜 GLM、字節豆包、硅基流動、MiniMax、魔搭 ModelScope 及任何 OpenAI 相容端點。

1. 至所選模型平台申請 API Key。
2. 於 `⚙ 設定` → `1. 模型連線池` 選擇對應廠商範本、貼上 API Key 並點擊「測試連線」。
3. 所有金鑰僅儲存於本機 `<PSYCHAI_DATA_DIR>/config/secrets.env`，絕不會寫入專案匯出檔或 Git 倉庫。

#### 方式 2：訂閱制 CLI 代理（直接沿用既有訂閱，免額外 API 計費）

支援：Claude Code（`claude`）、Codex CLI（`codex`）、Antigravity CLI（`agy`）、OpenCode（`opencode`）、Qwen Code（`qwen`）、Kimi CLI（`kimi`）、ZCode（`zcode`）、CodeBuddy（`codebuddy`）。先於本機終端安裝並完成一次登入，再於 `⚙ 設定` → `1. 模型連線池` 啟用對應 CLI 範本即可。

#### 方式 3：本機免費離線模型 Ollama（適合 IRB 隱私保護與離線環境）

適合受 IRB 保護的真人受試者資料、斷網環境或零 API 費用試用：

1. 前往 https://ollama.com/download 下載並安裝 Ollama（支援 Windows、macOS、Linux）。
2. 開啟終端機，依電腦顯存（VRAM）或記憶體容量下載合適的模型：
   ```bash
   # 輕量通用模型（8 GB 顯存 / 16 GB 記憶體即可流暢運行）
   ollama pull qwen2.5:7b

   # 進階學術寫作與推理模型（建議 12–16 GB 顯存）
   ollama pull qwen2.5:14b

   # 高精度長推理模型（建議 24 GB 以上顯存，如 RTX 3090 / 4090 / 5090 或 Apple Silicon 32 GB+）
   ollama pull qwen2.5:32b

   # 多模態視覺語言模型（用於圖表解讀與臉部影像分析）
   ollama pull qwen2.5vl:7b
   ```
3. 確認服務已啟動（執行 `ollama list`，預設監聽 `http://127.0.0.1:11434/v1`；Windows 桌面啟動器亦會自動拉起 Ollama）。
4. 回到介面 `⚙ 設定` → `1. 模型連線池` 啟用本機 Ollama 並點擊「測試連線」。若處理敏感臨床數據，可開啟頂部「氣隙離線隱私模式」硬性阻斷所有雲端外連。

#### 方式 4：遠端實驗室 GPU 伺服器（SSH 隧道 / vLLM / 遠端 Ollama）

若實驗室有大型 GPU 伺服器部署 32B–72B 開源模型，可透過 SSH 連接埠轉發直連：
```bash
# 將遠端 Ollama (11434) 或 vLLM (8000) 映射至本機
ssh -N -L 11434:127.0.0.1:11434 user@your-lab-gpu-server
```
接著在 `⚙ 設定` → `1. 模型連線池` 連線 `http://127.0.0.1:11434/v1`（或直接新增 SSH 節點）。

---

## 資料集下載與掛載說明

PsychAI Scientist 提供 三種方式 快速取得與掛載研究資料（支援免複製原檔直接分析）：

### 方法 1：使用系統內建「四大公開平台資料集下載器」

1. 進入 `階段 3（資料收集）` 或右上角 `⚙ 設定` → `4. 共用資料集總庫`。
2. 選擇平台並輸入關鍵字或資料集 ID 一鍵下載：
   - HuggingFace Hub（例：`dair-ai/emotion`、`go_emotions`、`meld`）— 免金鑰即可下載公開資料集（受限資料集可填 `HF_TOKEN`，並支援鏡像站點 `HF_ENDPOINT`）。
   - Zenodo（例：RAVDESS 記錄編號 `1188976`）— 免金鑰直接下載。
   - OSF (Open Science Framework)（例：5 碼專案 ID）— 免金鑰直接下載。
   - Kaggle（例：`ejlok1/cremad`）— 於設定填入 `KAGGLE_USERNAME` 與 `KAGGLE_KEY` 即可下載。
3. 下載完成後會自動存入 `<PSYCHAI_DATA_DIR>/datasets_downloads/`，可立即在階段 3 掛載分析。

### 方法 2：推薦快速試用之公開基準資料集

| 模態類型 | 推薦公開資料集 | 下載來源 | 常見檔案格式 |
|---|---|---|---|
| 面部表情 / 微表情 / 語音 | RAVDESS（視聽情緒語音與影片資料庫） | [Zenodo #1188976](https://zenodo.org/records/1188976) | `.mp4`、`.wav` |
| 多模態視聽情緒 | CREMA-D（多模態情緒表演資料集） | [GitHub / Kaggle](https://github.com/CheyneyComputerScience/CREMA-D) | `.flv/.mp4`、`.wav` |
| 腦電信號 (EEG) | UCI EEG Alcoholism / OpenNeuro / MNE 範例 | [UCI ML Repo](https://archive.ics.uci.edu/dataset/121/eeg+database) / `mne.datasets` | `.edf`、`.bdf`、`.mat`、`.csv` |
| 文本 / NLP 與心理測量 | GoEmotions / DAIR-AI Emotion | [HuggingFace `dair-ai/emotion`](https://huggingface.co/datasets/dair-ai/emotion) | `.csv`、`.txt` |

### 方法 3：直接綁定您本機的實驗資料夾（零複製）

1. 將實驗檔案放在任意本機資料夾，例如：
   ```text
   My_Experiment_Data/
   ├── survey_scores.csv          # 量表分數、應變項 DV 與人口學表格
   ├── transcripts/               # 選填：.txt 逐字稿（或放在 CSV 文字欄位中）
   ├── videos/                    # 選填：.mp4 / .avi 人臉或姿態影片
   ├── audio/                     # 選填：.wav / .mp3 語音錄音
   └── eeg/                       # 選填：.edf / .bdf / .fif / .mat / .csv 腦電檔
   ```
2. 在 `階段 3`（或 `📁 專案總管`）點擊 綁定本機資料夾 並選擇 `My_Experiment_Data/`。
3. 系統將原地讀取檔案（不佔額外硬碟空間），並將所有實算 CSV、300 DPI 圖表與互動 Plotly 圖檔統一輸出至 `My_Experiment_Data/psychai_outputs/`。

---

## 倉庫結構

- `backend/` — 零第三方框架依賴之本機 HTTP 伺服器、多模型路由、受控 ReAct 研究代理、受控工具箱對話調度器、個人化寫作風格 Skill 引擎、四平台公開資料集獲取器與 `psychai` 橋接層
- `ui_prototype/` — 完整三語互動前端介面（`i18n/strings.json`、`i18n/glossary.json`、`psychai_i18n.js`、`psychai_glossary.js`、`psychai_app.js`、`psychai_extensions.js`）
- `config/` — 僅含去個人化 `.example` 範本與 `journal_submission_templates.json`（不含任何個人密鑰、專案或資料集）
- `designer/` — 通用系統工程與學術寫作規範 Skill
- `desktop/` 與 `*.bat`/`*.vbs`/`*.command` — 跨平台啟動器腳本
- `docs/` — 系統架構與設計文件

## 第三方開源授權與版權宣告

本專案整合、封裝或改寫參考了多項開源科研專案與工具函式庫，包含 **ASReview**（Apache-2.0）、**OpenScientist**（Apache-2.0）、**BabelDOC**（AGPL-3.0）、**PaperPush**（GPL-3.0）、**IS2AI 紅外熱成像地標**（MIT）、**MediaPipe**（Apache-2.0）、**PyMuPDF**（AGPL-3.0）、**openSMILE**（Python 封裝為 MIT，惟底層引擎限**非商業學術研究免費使用**，商業用途需另向 audEERING GmbH 取得授權），以及公開教學資料集（**CREMA-D** ODbL v1.0、**BIDMC** ODC-By v1.0、**NeuroKit2** MIT、**GoEmotions** Apache-2.0、**KTH／UCI EEG** 學術研究授權）。

- 所有改寫或整合自 Apache-2.0、MIT、BSD、GPL-3.0 與 AGPL-3.0 專案之模組均與本倉庫授權條款完全相容，並依法保留原作者版權聲明與修改說明（不代表原作者或機構之背書）。
- 公開資料集一律保留其原始授權條款，**不適用**本倉庫的程式碼開源協議，僅供學術研究與教學示範。
- 完整第三方開源軟體、預訓練模型與資料集授權清冊請見 [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)。

## 授權條款與引用方式

本專案採用 GNU Affero General Public License v3.0（AGPL-3.0） 開源授權，完整條款請參閱 [`LICENSE`](./LICENSE)。

若您在研究、軟體或學術論文中使用 PsychAI Scientist，請引用以下文獻（亦可點擊 GitHub 右側的 「Cite this repository」 或參考 [`CITATION.cff`](./CITATION.cff)）：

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

## AI 輔助開發與作者貢獻說明

本專案秉持開放科學與學術透明原則，明確揭露人類作者與人工智慧（AI）在研發與運行中的分工：

- 人類作者核心主導（劉世群 / Ivan Liu）：提出全部研究構想、心理學與心理測量方法學規範、函式庫優先（Library-First） 解耦架構、五階段實證與 PRISMA 系統性綜述流程設計、防資料洩漏與隱私氣隙治理機制、全部互動需求與功能驗收，並對所有運算結果、統計報表與學術表述承擔最終責任。
- AI 程式助手的角色（開發期）：在人類作者的架構指令與逐項審查下，AI 程式代理（如 Antigravity/Gemini、Claude Code、Codex 等）參與了程式碼骨架實作、前端介面元件編寫、三語（英／繁／簡）在地化翻譯、自動化驗證腳本與文件草擬；所有由 AI 生成的程式碼皆經人工審閱、本機確定性腳本驗證與反覆實測除錯後方才合入倉庫。
- AI 在系統運行期的嚴格邊界：所有統計檢定、心理測量、多模態特徵萃取、機器學習與圖表面板皆由底層確定性 Python 函式庫（`psychai`）實算產出，嚴禁大語言模型編造任何數據或統計量；大語言模型僅在使用者明確授權的步驟中擔任受控的文獻輔助、工具箱白名單調度、文本潤飾或可選獨立對照評委角色（人機協同，Human-in-the-Loop）。

## 開源致謝與參考專案

PsychAI Scientist 在研發與方法學設計中參考並整合了以下優秀開源科研專案，特此致謝並列出原始倉庫與授權資訊：

| 專案名稱 | GitHub 倉庫 | 開源授權 | 在本系統中的應用 |
|---|---|---|---|
| OpenScientist | [openscientist-io/openscientist](https://github.com/openscientist-io/openscientist) | Open-Source | 啟發並用於 階段 4.3 科學證偽、反例壓力測試與假設證據樹稽核 |
| PaperPush（Pachter Lab） | [pachterlab/paperpush](https://github.com/pachterlab/paperpush) | BSD-2-Clause | 啟發並用於 階段 5.5 投稿前技術合規體檢（90+ 期刊規則、雙盲匿名洩漏掃描、`.sub` 元數據與 OpenAlex 無利益衝突審稿人檢索） |
| BabelDOC（沉浸式翻譯團隊） | [funstory-ai/BabelDOC](https://github.com/funstory-ai/BabelDOC) | Open-Source | 啟發並用於 雙語 PDF 精讀器 與雙欄學術論文版面保真萃取流程 |
| ASReview（van de Schoot et al., 2021） | [asreview/asreview](https://github.com/asreview/asreview) | Apache-2.0 | 啟發並用於 PRISMA 階段 3 主動學習文獻篩選排序引擎（TF-IDF + 動態雙重平衡 + Naive Bayes / LR / SVM + SAFE 停止規則與發現曲線；*Nature Machine Intelligence*, `10.1038/s42256-020-00287-7`） |
| 核心科研與執行底層庫 | [MediaPipe](https://github.com/google-ai-edge/mediapipe)、[openSMILE](https://github.com/audeering/opensmile-python)、[MNE-Python](https://github.com/mne-tools/mne-python)、[SHAP](https://github.com/shap/shap)、[scikit-learn](https://github.com/scikit-learn/scikit-learn)、[XGBoost](https://github.com/dmlc/xgboost)、[PyTorch](https://github.com/pytorch/pytorch)、[statsmodels](https://github.com/statsmodels/statsmodels)、[Plotly](https://github.com/plotly/plotly.py)、[OpenCV](https://github.com/opencv/opencv)、[Ollama](https://github.com/ollama/ollama)、[uv](https://github.com/astral-sh/uv) | Apache-2.0 / MIT / BSD | 確定性多模態特徵萃取、腦電地形圖、可解釋機器學習、互動視覺化、本機離線大模型與免安裝可攜環境 |
