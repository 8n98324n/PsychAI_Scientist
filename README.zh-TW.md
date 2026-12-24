<div align="center">

# PsychAI Scientist

**基於函式庫優先架構、人機協同與隱私稽核治理之行為科學端到端人工智慧科研工作台**

[English](./README.md) | **繁體中文** | [简体中文](./README.zh-CN.md)

</div>

---

PsychAI Scientist 是一套開源、本機優先、原生支援三語切換（**English / 繁體中文 / 简体中文**）之桌面與網頁端科研工作台，專為心理學、行為科學與計算社會科學研究者打造。

本系統採用**函式庫優先解耦架構（Library-First Architecture）**，將所有確定性多模態特徵萃取、統計檢定、心理計量、機器學習與模態路由大語言模型推論全數委派予獨立開源的 [`psychai`](https://github.com/8n98324n/psychai) Python 工具包執行——從根本上杜絕大語言模型即席寫碼幻覺，同時為不撰寫程式碼的研究者提供低認知負荷的雙欄卡片操作介面。

## 核心特色

- **五階段實證流程＋多軌道工作空間**：文獻發想與緒論草稿 → 實驗設計與 OSF 預註冊 → 跨節點數據收集與四平台自動獲取（HuggingFace、Zenodo、OSF、Kaggle）→ 六大工具箱委派 `psychai` 實算 → 數據鏈結成稿與多模型反過度宣稱聯審；同步整合 **PRISMA 系統性綜述**、**BabelDOC 版面保留雙語文獻精讀器**與 **期刊審稿回覆工作台**。
- **任意階段中途切入與本機資料夾直接綁定**：支援直接自階段 3 或階段 4 建立專案並綁定既有本機實驗資料夾，無須重複複製龐大多模態原始影音。
- **混合多供應商模型路由與硬性氣隙離線鎖定**：統一調度雲端 API、訂閱制 CLI、本機離線 GPU（Ollama）與遠端 SSH 節點；開啟頂部 **氣隙離線隱私模式** 後，後端將硬性阻斷一切外部連線，保護受倫理審查（IRB）管制之真人受試者數據。
- **雙軌持久化操作審計日誌**：自動記錄介面互動、後端 API 耗時（ms）與報錯軌跡至 JSONL／Markdown 審計日誌，並遞迴遮罩所有 API Key、密鑰與 Base64 資料。

## 快速啟動

### 方式一：Windows ／ Apple macOS 免安裝一鍵雙擊啟動（最推薦）

**完全無須預先安裝 Python、Anaconda、Git 或輸入任何指令**——所有執行環境皆隔離於本資料夾內的 `.runtime/`，刪除資料夾即可乾淨移除：

1. 在 GitHub 右上角點選 **`Code` → `Download ZIP`** 並解壓縮至任意資料夾。
2. 依您的作業系統雙擊啟動器：
   - **Windows 用戶**：直接雙擊 **`Start_PsychAI_RA.bat`**
   - **Apple macOS 用戶（支援 Apple Silicon 與 Intel）**：直接雙擊 **`Start_PsychAI_RA.command`** *（首次執行若跳出 macOS 未驗證開發者提示，請對檔案按右鍵 → 點選**「打開」**一次即可）*
3. 首次雙擊將自動下載輕量引擎 `uv`、建立獨立 Python 3.12、安裝預編譯套件（`dlib-bin`、MediaPipe、OpenSMILE、SciPy，若連線較慢會自動切換清華 PyPI 鏡像），並自動補齊 `psychai` 核心庫與模型後彈出瀏覽器進入 **`http://127.0.0.1:8767`**（首次約 1–2 分鐘；**第二次以後僅需約 3 秒**）。

### 方式二：開發者／既有 Python 環境啟動

```bash
# 1. 安裝底層核心函式庫 psychai
pip install -e ../psychai

# 2. （選填）指定外部個人資料目錄，保持開源倉庫 100% 乾淨
export PSYCHAI_DATA_DIR="/path/to/your/personal_psychai_data"

# 3. 啟動零第三方框架依賴之本機伺服器
python backend/server.py
# 以瀏覽器開啟 http://127.0.0.1:8767
```

## 倉庫結構

- `backend/` — 零第三方框架依賴之本機 HTTP 伺服器（85 項 REST API）、多模型路由、受控 ReAct 研究代理、四平台公開資料集獲取器、BabelDOC 版面萃取器與 `psychai` 橋接層
- `ui_prototype/` — 完整三語互動前端介面（`i18n/strings.json`、`psychai_i18n.js`、`psychai_app.js`、`psychai_extensions.js`）
- `config/` — 僅含去個人化 `.example` 範本（不含任何個人密鑰、專案或資料集）
- `designer/` — 通用系統工程與學術寫作規範 Skill
- `desktop/` 與 `*.bat`/`*.vbs` — Windows 桌面啟動器腳本
- `docs/` — 系統架構與設計文件


## 授權條款與引用方式

本專案採用 **GNU Affero General Public License v3.0（AGPL-3.0）** 開源授權，完整條款請參閱 [`LICENSE`](./LICENSE)。

若您在研究、軟體或學術論文中使用 PsychAI Scientist，請點擊 GitHub 右側的 **「Cite this repository」** 或參考 [`CITATION.cff`](./CITATION.cff) 引用本專案：

```bibtex
@software{liu2026psychaira,
  author  = {Liu, Ivan},
  title   = {PsychAI Scientist: An Open-Source End-to-End AI Workbench for Psychology \& Multimodal Behavioral Research},
  version = {0.2.0},
  year    = {2026},
  license = {AGPL-3.0},
  url     = {https://github.com/8n98324n/PsychAI_Scientist}
}
```
