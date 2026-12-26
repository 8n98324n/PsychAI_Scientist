# PsychAI Scientist：全自動心理研究 AI 全流程工作台 — 系統架構設計書

> **設計核心理念**：延續 `blind_coding_app.html`（對話 `73c63a99`）**「清爽卡片化、零學術黑話干擾、左欄固定預覽＋右欄結構化操控、本機即開即用、隨時匯入匯出」**的極致流暢手感，並將 `LLM-043`（對話 `b766ec5e`）已驗證的 **PsychAI 多模態小樣本分析引擎** 升級為貫穿 **「文獻 → 實驗設計 → 公開數據分析 → 多模態分析 → 可視化作圖 → 論文撰寫與五模型聯審」** 的全流程自動化研究平台。

---

## 一、產品視覺與交互體驗（繼承 `73c63a99` 標註工具手感）

`blind_coding_app.html` 之所以好用，核心在於 **降低認知負荷、狀態一目了然、操作回饋即時、資料完全掌控在自己手裡**。PsychAI Scientist 完整沿用同一套 UI/UX 設計語言：

### 1.1 視覺規範（完全對齊 `blind_coding_app.html`）
- **頂部深海軍藍導覽列（`#0f172a`）**：
  - 左側：專案名稱（如 `PsychAI Scientist`）＋ 專案切換下拉選單。
  - 中間：**6 階段流水線步進條（Stepper）**，點擊即可無縫切換階段，每個階段帶狀態膠囊（`未開始` / `進行中` / `待確認` / `已完成`）。
  - 右側：語義色塊快捷按鈕（`#2563eb` 執行本階段、`#0d9488` 匯入專案/數據、`#059669` 匯出成果包、`#4f46e5` 算力監控、`#334155` 跳到下一個待辦）。
- **全域綠色進度條（`progress-bar`, `#059669`）**：緊貼頂部導覽列下方 6px，即時反映目前整個研究專案從文獻到成稿的完成百分比。
- **純白圓角卡片 ＋ 語義柔色區塊**：
  - 背景 `#f8fafc`，卡片 `#ffffff`（`border-radius: 12px`, `1px solid #e2e8f0`）。
  - 延用四種直覺語義區塊色，一眼辨識任務性質：
    - **Amber（`#fffbeb` / `#fcd34d`）**：質檢、防洩漏稽核、風險警告（如單一刺激混淆警告、同被試跨折洩漏警報）。
    - **Teal（`#f0fdfa` / `#99f6e4`）**：文獻庫、公開數據集與原始資料探索。
    - **Blue（`#f8faff` / `#bfdbfe`）**：核心實驗設計、多模態分析配置、統計檢定。
    - **Purple（`#f5f3ff` / `#ddd6fe`）**：多模型推理（Agentic / 五模型聯審）、論文生成與去 AI 化潤飾。
- **字體大、對比高、零雜訊**：
  - 所有表單標題 15–16px 粗體、按鈕大且易點、隱藏底層程式碼與冗長術語（進階參數收進可折疊的 `<details>` 區塊，如同原工具的「展開系統截取幀」）。
  - 支援鍵盤快捷鍵（如 `Ctrl+Enter` 執行目前卡片、`[` / `]` 切換樣本或圖表）。

### 1.2 核心版面：「左欄 Sticky 證據／產物預覽 ＋ 右欄結構化控制面板」
全系統 6 個階段統一採用 `grid-template-columns: minmax(520px, 1.12fr) minmax(620px, 1fr)` 雙欄結構：

| 階段 | 左欄（Sticky 即時預覽與證據畫布） | 右欄（結構化設定、一鍵執行與人類審批） |
| :--- | :--- | :--- |
| **1. 文獻與假設** | 文獻證據矩陣、引用關係圖、本機 `_Paper_Index.csv` 命中狀態、假設清單預覽 | 研究主題輸入、自動檢索開關（OpenAlex/Crossref/OA 下載）、假設生成與「重要度排序／去數據集名」規則鎖定 |
| **2. 實驗設計** | 確定性實驗流程圖（Python 向量圖即時渲染）、樣本量 Power 曲線、OSF 預註冊預覽 | 實驗因子設計（2×2 / 縱貫 / 多模態）、刺激物防混淆檢核、一鍵產出 OSF 預註冊包與 **專屬 `blind_coding_app.html`** |
| **3. 公開數據分析** | 數據集目錄瀏覽器（本機/Remote Servers/OSF）、欄位健康度與分群洩漏體檢表、統計結果表 | 一鍵掛載 `RESOURCE_CATALOG` 數據集、勾選模型（LMM/SEM/Bootstrap/Permutation/FDR）、一鍵派發 Python/R 運算 |
| **4. 多模態分析 (`b766ec5e`)** | 單一受試者多模態證據檢視器（影片/音訊/逐字稿/口語化生理摘要）＋ 混淆矩陣與進度條 | **PsychAI 15 實驗矩陣勾選卡**（V → V+A → V+A+T → V+A+T+P、CoT/KnowInj/FewShot、LoRA/Head-FT、Agentic、RF）、後端算力選擇（Gemini / Remote GPU Qwen2.5-Omni）、防洩漏與三大效度檢核開關 |
| **5. 可視化與作圖** | **300 DPI 高清圖表即時畫布**（支援縮放、圖表清單切換、單一案例可解釋性圖預覽） | 圖表類型選擇（數據統計圖 Python / 架構圖 `fig_icons.py` 或 `.pptx`）、字體倍率（預設 3×）、配色（NPG）、面板合併（A/B/C）、一鍵同步更新 `reproduce_all.ipynb` |
| **6. 論文與投稿** | 論文即時渲染預覽（中／英文切換、Word 追蹤修訂紅線檢視、五模型聯審共識矩陣） | 數據綁定一鍵成稿（繁中初稿 → 個人風格英文稿 → 去 AI 化）、APA 6 參考文獻原文核驗表、一鍵派發五模型聯審、Q1 期刊篩選（排除 ESCI/Frontiers/MDPI）、一鍵打包投稿包＋GitHub 復現包 |

---

## 二、六大核心模組詳細設計

### 模組 1：文獻探索與理論假設建構（Literature & Hypothesis Engine）
1. **中央文獻庫優先整合**：
   - 自動讀取並檢索 `<PAPER_LIB_DIR>/_Paper_Index.csv`（零重複下載）。
   - 合法 OA 論文自動下載至 `To Be Processed/` 並觸發純 Python 腳本 `organize_papers.py`（零 LLM 消耗）完成 SHA-256 去重、Crossref 補全與歸檔；付費牆論文自動產出含 DOI 與 Google Scholar 連結的補抓清單表。
2. **結構化文獻對比與漏斗前言草擬**：
   - 自動抽取核心構念、測量工具、樣本量、效應量與研究缺口，產出結構化文獻比較表。
3. **假設合規閘門（Hypothesis Guardrail）**：
   - 強制依循心理學寫作規範：純理論構念層級、**禁止出現具體數據集或模型名稱**、依理論重要度排序（非管線時間順序）、單句單構念可檢驗備擇假設（$H_1$），並支援競爭假設配對（如 $H_{2a}$ vs. $H_{2b}$）。

---

### 模組 2：實驗設計與預註冊工廠（Design, Pre-Registration & Coding Kit）
1. **實驗範式與統計檢定力設計**：
   - 支援因子設計（如 $2\times 2$）、重複測量／縱貫設計、跨數據集泛化驗證。
   - 內建 Power Analysis（Python `statsmodels` / R `pwr` & `simr`），即時繪製樣本量與檢定力曲線。
2. **方法論防線自動體檢（汲取 `b766ec5e` BRM 拒稿教訓）**：
   - 自動檢查並發出 Amber 警報：單一誘發刺激混淆風險、語言內容洩漏刺激標籤風險、缺少獨立刺激驗證風險、同說話人／同案件跨折洩漏風險。
3. **雙重一鍵產出**：
   - **OSF 預註冊文件包**（凍結假設、主次終點、排除規則與統計計畫，輸出 `.md`/`.docx`）。
   - **可客製化雙盲人工標註套件生成器**：當研究需要人工金標準時，直接從當前研究構念與量表設定，**一鍵生成專屬的 `blind_coding_app.html` 離線標註包**（延續 `73c63a99` 工具），並內建雙人／多人 CSV 匯入與 Krippendorff's $\alpha$、加權 $\kappa$、高分歧仲裁清單自動計算！

---

### 模組 3：公開數據自動檢索與統計分析（Public Dataset & Statistical Engine）
1. **統一資源目錄直連（Zero-Duplication）**：
   - 直接讀取 `ENV-001/RESOURCE_CATALOG.json`，在 UI 左欄列出所有現成資源並標註所在節點與免下載狀態：
     - 遠端儲存伺服器：`<REMOTE_STORAGE>/Datasets/`（200+ OSF 心理學公開數據集）。
     - `Remote GPU Server`：`/mnt/usb/Dataset/`（`MELD`, `RLTD`, `MU3D`, `DOLOS`, `CH-SIMS-v2`, `CASME2/3`, `eRisk`, `COV-Weibo2.0` 等）。
     - `F:\Backup\`：唯讀歷史歸檔盤點。
   - 支援線上檢索 OSF / OpenNeuro / Harvard Dataverse；**嚴格執行「原始資料永久保留紅線」**（下載的原始檔永久保存，絕不於特徵萃取後自動刪除）。
2. **自動化數據體檢與防洩漏切分**：
   - 自動偵測缺失值、異常值、群聚鍵（`participant_id` / `speaker_id` / `case_id`），預設鎖定 `GroupKFold` / `StratifiedGroupKFold` 防止資料洩漏。
3. **雙引擎統計推論（Python + R 4.5.3）**：
   - Python（`scipy`, `statsmodels`, `pingouin`, `scikit-learn`）：Bootstrap CI（10,000 次）、Permutation Test、McNemar 檢定、Holm/FDR 多重校正、校正指標（ECE / Brier）。
   - 本機或遠端 R 4.5.3（`lme4`, `lavaan`, `emmeans`, `psych`）：混合效應模型（LMM）、結構方程模型（SEM）、ICC 與信效度分析。
   - 所有統計結果寫入單一真理來源 `outputs/metrics/master_results.json`，杜絕後續作圖與寫稿數字對不上。

---

### 模組 4：多模態數據分析核心（完整繼承 `b766ec5e` PsychAI 架構）

本模組直接封裝並升級 `LLM-043` V3 的 `src/psychai/` 與 V4 ESWA 完整管線，讓使用者透過 UI 勾選即可自動化執行全套多模態小樣本心理分析：

```mermaid
flowchart LR
    subgraph Input["多模態原始數據輸入"]
        V["Video 影片<br/>臉部表情/AU/姿態"]
        A["Audio 音訊<br/>聲學韻律/Whisper ASR"]
        T["Text 文本<br/>逐字稿/反思文本"]
        P["Physiology 生理<br/>rPPG/熱成像/HRV/ECG"]
    end

    subgraph Extract["PsychAI 特徵萃取與口語化層"]
        FE["psychai.facial_expression<br/>psychai.speech_acoustics<br/>psychai.nlp"]
        VERB["Feature Interpreter<br/>生理與聲學指標 → 口語化文字摘要<br/>(Exp 4 核心創新)"]
    end

    subgraph Matrix["15+ 標準化實驗矩陣 (UI 一鍵勾選)"]
        M1["模態擴展<br/>Exp 1(V) → 2(V+A) → 3(V+A+T) → 4(+P)"]
        M2["推論期適應<br/>Exp 5(CoT) · 6(KnowInj) · 7(FewShot CV)"]
        M3["參數與表徵微調<br/>Exp 8a(LoRA SFT) · 8b(Head-FT 凍結隱狀態)"]
        M4["多代理推理與基線<br/>Exp 9(Agentic) · Exp 10–13(RF/BERT) · 人類盲評"]
    end

    subgraph Safeguard["內建測量效度防線 (V4 核心)"]
        SG1["三準則解耦檢核<br/>(區分刺激辨識 vs 情緒體驗)"]
        SG2["ASR 劇情關鍵字遮罩稽核<br/>(Redaction Audit)"]
        SG3["打亂身分置換檢定<br/>(Shuffled-Identity Permutation)"]
        SG4["線索-類別可解釋性<br/>(Sankey / Cue-Class Association)"]
    end

    V & A & T --> FE --> M1
    P --> VERB --> M1
    M1 --> M2 --> M3 --> M4 --> Safeguard
```

1. **雙軌 MLLM 運算後端自動路由**：
   - **雲端商業 MLLM**：如 Gemini 2.5 Flash（支援多模態原生輸入、API 並發限流、斷點續傳快取）。
   - **本地開源 MLLM（Remote GPU Server）**：`Qwen2.5-Omni-7B`（支援 `Exp 1–9` 全配置、**`Exp 8a` LoRA SFT** 與 **`Exp 8b` Head-FT 凍結隱狀態＋L2 線性分類頭**，訓練提速 38 倍且機率校正極佳）。
   - **自動網路預檢與兩跳拉取**：執行遠端任務前自動跑 5 秒 Pre-Flight Probe（偵測 VPN ON/OFF 與 LAN 狀態），離網傳大檔自動走「本機 → 中繼節點 → 遠端運算節點 主動拉取」規則，絕不觸發跨國 WireGuard 阻斷。
2. **快取與斷點續跑機制**：
   - 每個受試者 × 每個實驗配置以 `(project_id, participant_id, exp_id, prompt_hash)` 存入本機 SQLite/JSONL 快取，中途斷網或改參數只重算差異項。

---

### 模組 5：可視化分析與論文級作圖工作室（Visualization & Figure Studio）
1. **期刊合規雙引擎（100% 符合 Elsevier / APA / Nature 零 AI 生圖政策）**：
   - **數據統計圖（純 Python `matplotlib` / `seaborn`）**：直接讀取 `master_results.json` 與分析 CSV，預設套用 **3× 超大印刷字體（20–26pt 等效）**、300 DPI、NPG 高對比色盤、全英文標籤、無內建頂部大標題、將關鍵數值／95% CI／$p$ 值直接標註於圖內。支援一鍵產出：
     - 混淆矩陣與跨配置準確率進程圖（對標 `b766ec5e` Fig 6 / Fig 8 / Fig 9）
     - 線索—類別桑基圖與特徵關聯圖（對標 Fig 7）
     - 具體真實案例可解釋性圖（Concrete Worked-Example Figure）
     - 森林圖、校準曲線（Reliability Diagram）、Bootstrap 分佈圖。
   - **概念與架構流程圖（零 AI 柵格生圖）**：
     - 路線 A：繼承 `b766ec5e` 的 **`fig_icons.py` 純 Python 向量圖示引擎**，程式化確定性繪製 300 DPI 流程圖與系統架構圖。
     - 路線 B：匯出可編輯 PowerPoint（`.pptx`）向量原檔並轉出 300 DPI PNG。
2. **互動微調與 Notebook 同步**：
   - 右欄提供即時調整控制項（字體大小倍率、子圖排列 A/B/C、配色主題、誤差線類型），按「重新繪製」3 秒內更新左欄預覽，並自動將對應程式碼同步寫入 `github_reproduction_package/reproduce_all.ipynb`。

---

### 模組 6：論文撰寫、五模型聯審與投稿打包（Manuscript, 5-Model Review & Release）
1. **零幻覺數據綁定成稿（Metrics-Bound Drafting）**：
   - 所有正文數值與表格透過結構化變數從 `master_results.json` 自動填入（延續 `v1_1_10_build_paper.py` 紀律），確保圖、表、文三方數字 100% 一致；強制落實「圖中有的數字，正文只寫結論方向與意義、不重複堆砌數據」。
   - **三階段寫作流**：
     1. 繁體中文初稿（前言 ≥ 3,000 字、討論 ≥ 3,000 字、圖表維持全英文、APA 6 單槽單文獻去重）。
     2. 英文學術改寫（對齊作者 11 篇已發表論文語料指紋：句長 20–23 字、`this study` 第三人稱、禁用 LLM 套話如 `crucially`/`delve`/`leverage`）＋ 自動去 AI 化掃描。
     3. 雙語審校循環（支援讀取中文審校 `.docx` 的修改與批註 → 直接改進英文母稿 → 產出 Word 原生 **Track Changes 修訂版** ＋ 新版乾淨繁中對照稿）。
2. **一鍵五模型獨立聯審（5-Model Peer-Review Console）**：
   - 並行派發至：本機 Gemini ＋ Remote CLI Codex（`gpt-6.3-astra`）＋ Remote CLI Claude Code（`claude-opus-5-5`）＋ Remote GPU Server（`Qwen3.5-35B`）＋ Compute Node（`gpt-oss-120b`），自動注入**時間線與知識截止日防呆指令**，在左欄產出「五模型共識與分歧矩陣」與 P0/P1/P2 修改清單。
3. **參考文獻原文核驗表 & Q1 期刊篩選**：
   - 自動產出 4 欄式 APA 參考文獻查核表（含 DOI 核驗、中文使用處、引用原因、原始英文文獻原文摘錄）。
   - 自動套用期刊篩選規則（僅限 SSCI/SCIE Q1，排除 ESCI、Frontiers、MDPI），輸出標準 14 欄投稿清單 CSV。
4. **一鍵交付完整投稿與復現包**：
   - 同步輸出 `<專案名>_<版本>.docx`（Clean ＋ 原生 Word Track Changes 紅線版）、`.pdf`、`.md`，以及經過 `nbconvert --execute` 實測零報錯的 `github_reproduction_package/`（單一入口 `.ipynb`、脫敏 `data/`、`README.md`、`requirements.txt`）。

---

## 三、技術架構與專案目錄規劃

### 3.1 技術棧（輕量、好維護、100% 本機可控）
- **前端介面（UI）**：原生 HTML5 + CSS3 + Vanilla JS（模組化 ES Modules，完全複用 `blind_coding_app.html` 的 CSS 變數與卡片元件，零 Node.js 繁重編譯鏈、啟動秒開、好修改）。
- **本機後端服務**：Python **FastAPI + Uvicorn**（監聽 `http://127.0.0.1:8767`），透過 **SSE (Server-Sent Events)** 即時推送長任務日誌、進度條與 GPU 狀態至網頁。
- **任務與狀態管理**：每個研究專案一個獨立資料夾（如 `projects/<ProjectID>/project_state.json` + SQLite 快取），隨時可備份、複製或用 JSON 匯入/匯出。
- **算力與代理調度層（Infra Adapter）**：
  - 封裝 `remote_agent_dispatch.py`（Remote CLI Codex / Claude Code）、5 秒 VPN/LAN Pre-Flight Probe、Two-Hop Pull 傳檔器、Remote GPU Server / Compute Node SSH 執行器。
- **多模態核心層**：直接引入／升級 `LLM-043` 的 `psychai` 套件（統一放在 `backend/psychai_core/`）。

### 3.2 工作區目錄結構（`PsychAI Scientist/`）
```text
PsychAI Scientist/
├── start_psychai_scientist.bat              # Windows 一鍵啟動腳本（啟動 FastAPI 並自動開啟瀏覽器）
├── requirements.txt
├── docs/
│   └── 00_PsychAI_System_Design.md # 本系統架構設計書
├── frontend/                      # 繼承 blind_coding_app.html 視覺手感的輕量前端
│   ├── index.html                 # 主工作台外殼（頂部深藍導覽列 + 6階段Stepper + 綠色進度條）
│   ├── css/psychai_theme.css      # 複用 blind_coding_app 的色票、卡片、按鈕與大字體規範
│   └── js/
│       ├── app.js                 # 全域狀態、自動存檔、SSE 進度監聽、快捷鍵
│       ├── stage1_literature.js   # 階段 1：文獻與假設面板
│       ├── stage2_design.js       # 階段 2：實驗設計、OSF預註冊與標註工具生成
│       ├── stage3_public_data.js  # 階段 3：公開數據目錄與統計分析
│       ├── stage4_multimodal.js   # 階段 4：PsychAI 多模態 15 實驗矩陣控制台
│       ├── stage5_visualize.js    # 階段 5：300 DPI 圖表工作室
│       └── stage6_manuscript.js   # 階段 6：成稿、五模型聯審與投稿打包
├── backend/
│   ├── server.py                  # FastAPI 主程式與 SSE 任務流
│   ├── infra/
│   │   ├── preflight_router.py    # 5秒網路/VPN預檢 + Remote SSH Servers 路由與兩跳傳檔
│   │   ├── multi_llm_orchestrator.py # 三模型/五模型並行調度 + 時間線防呆注入
│   │   └── resource_catalog.py    # 讀取 ENV-001/RESOURCE_CATALOG.json 與中央文獻庫
│   ├── psychai_core/              # 升級自 LLM-043 V3/V4 的多模態分析引擎
│   │   ├── extractors/            # 視覺(AU/臉部)、聲學(Whisper/韻律)、文本、生理口語化
│   │   ├── runners/               # Exp 1–9 (Gemini + 本地 Qwen2.5-Omni + Head-FT + Agentic)
│   │   ├── baselines/             # RF / TF-IDF+LR / BERT+LR / 人類盲評比對
│   │   └── safeguards/            # 三準則解耦、ASR遮罩、身分置換、群組防洩漏 CV
│   ├── pipelines/
│   │   ├── stage1_lit.py          # 文獻檢索、OA合法下載、organize_papers.py 串接、假設檢核
│   │   ├── stage2_design.py       # Power分析、OSF預註冊生成、blind_coding_app 客製生成器
│   │   ├── stage3_stats.py        # Python + 遠端 R 統計引擎、master_results.json 寫入
│   │   ├── stage5_figures.py      # 300 DPI Python統計圖 + fig_icons.py向量架構圖 + ipynb同步
│   │   └── stage6_paper.py        # 數據綁定成稿、De-AI掃描、Word COM修訂版、期刊篩選、GitHub打包
│   └── templates/
│       └── blind_coding_template.html # 由 73c63a99 提煉的可參數化雙盲標註工具範本
└── projects/                      # 每個研究專案的獨立狀態與輕量產物（大型原始檔留 Remote Servers）
    └── <project_id>/
        ├── project_state.json
        ├── cache.sqlite
        ├── outputs/               # metrics/, figures/, coding_kit/, manuscript/, github_package/
        └── logs/
```

---

## 四、分階段實作路線圖（建議開發順序）

| 階段 | 目標交付 | 驗收標準 |
| :--- | :--- | :--- |
| **Phase 1：骨架與體驗落地（MVP Shell）** | 搭好 FastAPI 後端 + 完整復刻 `blind_coding_app.html` 手感的前端 6 階段外殼、`project_state.json` 存取、`preflight_router` 算力燈號與 `RESOURCE_CATALOG` 瀏覽器 | 雙擊 `start_psychai_scientist.bat` 即開啟 `http://127.0.0.1:8767`，可建立專案、切換 6 階段、看到各伺服器即時連線狀態與現有數據集清單 |
| **Phase 2：多模態核心引擎（`b766ec5e` 移植）** | 將 `LLM-043` 的 `psychai` 套件與 V4（`Exp 1–9`, `Head-FT`, `Qwen2.5-Omni`, 效度防線）模組化接入 Stage 4，並打通 Stage 3 公開數據統計 | 在網頁上勾選 1 個現有數據集（如 `RLTD` 或 `Moral_Elevation` 子集）＋ 勾選 `Exp 1–4` / `Head-FT`，能透過 SSE 看即時進度並產出 `master_results.json` |
| **Phase 3：可視化工作室與標註套件生成器** | 接入 Stage 5（Python 300 DPI 統計圖 ＋ `fig_icons.py` 向量架構圖 ＋ 即時調參預覽 ＋ `.ipynb` 自動生成）與 Stage 2（OSF 預註冊 ＋ 客製 `blind_coding_app.html` 生成） | 點一下就能在左欄即時預覽並微調 300 DPI 論文圖表，且一鍵生成的 `.ipynb` 經 `nbconvert --execute` 零報錯通過 |
| **Phase 4：文獻、論文撰寫與五模型聯審閉環** | 接入 Stage 1（中央文獻庫＋OA自動下載＋假設閘門）與 Stage 6（數據綁定成稿、去 AI 化、Word COM 修訂版、五模型聯審控制台、Q1 期刊篩選） | 從單一研究主題跑完 6 階段，一鍵匯出 `.docx`（含修訂版）/`.pdf`/`.md` ＋ 完整 `github_reproduction_package/` |

---

## 五、設定與金鑰管理中心（Settings & Credentials Center）

為了兼顧 **本機開箱即用**、**多模型彈性切換** 與 **API 金鑰安全不外洩**，在頂部深藍導覽列右側設置 **`⚙ 設定`** 按鈕，點擊彈出分頁式設定視窗（沿用 `blind_coding_app.html` 卡片風格，所有欄位附即時狀態膠囊與一鍵測試）：

### 5.1 分頁一：通用模型連線池（Model Registry — 涵蓋國際與中國大陸主流 API / CLI / SSH）
系統**不寫死任何特定伺服器或廠商**，改採統一的 **「＋ 新增模型連線」卡片列表**，內建 **4 種一級原生連線類型**，全面涵蓋 **國際與中國大陸高校／研究者常用工具**，支援免翻牆直連與國內鏡像：

1. **☁️ 類型 A：HTTP API 模型連線（國際 ＋ 中國大陸一鍵預設）**
   - **國際供應商**：`Google Gemini`、`OpenAI`、`Anthropic`、`OpenRouter`。
   - **中國大陸一鍵預設（自動帶入官方 Base URL，直連免翻牆）**：
     - **`DeepSeek（深度求索）`**（`api.deepseek.com/v1`）
     - **`阿里雲百煉 / 通義千問（Qwen / Qwen-VL / Qwen-Omni）`**（`dashscope.aliyuncs.com/compatible-mode/v1`）
     - **`月之暗面（Kimi / Moonshot）`**（`api.moonshot.cn/v1`）
     - **`智譜 AI（GLM / BigModel）`**（`open.bigmodel.cn/api/paas/v4`）
     - **`字節跳動豆包（火山引擎 Ark）`**（`ark.cn-beijing.volces.com/api/v3`）
     - **`硅基流動（SiliconFlow）` / `MiniMax` / `魔搭（ModelScope API）`**
   - **通用相容**：任意 `OpenAI-Compatible`（本機 Ollama、vLLM、`llama-server`）。
   - 欄位：`顯示名稱`、`供應商預設`、`Base URL`、`API Key`（遮罩存於 `config/secrets.env`）、`Model ID`、`能力標籤`（`文字` / `視覺影片` / `音訊` / `長推理`），附 **「一鍵測試 API」**。
2. **🤖 類型 B：國際 Coding CLI Agent（Claude Code / Codex / OpenCode — 本機或 SSH）**
   - **`Claude Code (claude)`**：本機/WSL 或 SSH 遠端；自訂 `--model`（如 `claude-opus-5-5`）；強制不傳 `--bare` 保護 OAuth 登入，背景非同步執行＋即時 SSE 日誌。
   - **`Codex CLI (codex)`**：本機/WSL 或 SSH 遠端；自訂 `--model`（如 `gpt-6.3-astra`）；以 `codex exec` 背景執行並自動回收 `LAST_MESSAGE.md`。
   - **`OpenCode (opencode)`**：模型中立開源終端 Agent，支援掛載任意國內外 API。
   - 附 **「一鍵檢查 CLI 版本與登入狀態」**。
3. **🇨🇳 類型 C：中國大陸主流 Coding CLI Agent（本機或 SSH 遠端）**
   - **`Qwen Code (qwen / Qoder CLI)`**（阿里通義官方 CLI，對接 `Qwen3-Coder`／百煉生態）
   - **`Kimi CLI`**（月之暗面 Kimi For Coding，超長上下文相容）
   - **`ZCode`**（智譜 GLM 官方多代理終端工具）
   - **`CodeBuddy CLI`**（騰訊官方終端 Agent）
   - **`自訂 CLI 範本`**（如 `deepseek-harness` 或任何支援標準輸入/檔案輸出的命令行 Agent）
   - 全部支援本機直跑或 SSH 遠端調度，附 **「一鍵測試 CLI 可用性」**。
4. **🖥️ 類型 D：SSH 遠端開源模型／GPU 運算節點（Open-Weight MLLM / LLM / Python & R）**
   - 填寫 SSH 主機資訊（`Host/IP`、`Port`、`Username`、`私鑰路徑`、選填 `ProxyJump` / `備援 LAN IP`），並掛載：
     - **開源多模態模型（Stage 4）**：如 `Qwen2.5-Omni-7B` Python 推論環境、`Head-FT` / `LoRA` 訓練環境（模型下載支援國內 **ModelScope 魔搭鏡像** 優先）。
     - **本地開源 LLM（`llama-cli` GGUF）**：填入執行檔、`LD_LIBRARY_PATH` 與 `.gguf` 權重路徑。
     - **遠端科學運算環境**：遠端 Python / R 執行檔路徑（供階段 3 統計分析）。
   - 測試：一鍵 **「探測 SSH 與 GPU/環境」**（回傳連線方式、GPU 型號/VRAM、Python/R 可用狀態）。

### 5.2 分頁二：任務角色指派（Role Routing — 將各階段綁定到你的模型）
使用者建好 API / SSH 模型池後，在此分頁用下拉選單或勾選盒指定「每個工作階段要用哪幾個模型」：
- **文獻整理與假設生成**：單選主模型 ＋ 多選「假設錦標賽」參賽模型。
- **多模態分析引擎（Stage 4）**：可同時綁定 **雲端 API MLLM**（如 Gemini）與 **SSH GPU MLLM**（如遠端 遠端 GPU 伺服器上的 Qwen2.5-Omni），在實驗矩陣中一鍵對照。
- **VLM 圖表視覺質檢（Stage 5）**：指派任一支援視覺的 API 或 SSH VLM 模型。
- **論文撰寫與改寫（Stage 6）**：指派主筆與潤稿模型。
- **多模型獨立聯審池（Peer-Review Ensemble）**：自由勾選 1–5 個以上已設定的 API / SSH 模型並行獨立審稿（無需固定綁定特定數量或機器）。

### 5.3 分頁三：路徑與資料治理（Paths & Data Governance）
- **中央文獻庫路徑**：可自訂本機文獻資料夾與 `_Paper_Index.csv` 路徑（選填，未設定時自動在專案內建立）。
- **數據集目錄路徑**：可掛載統一資源目錄 JSON 或新增本機／SSH 遠端數據集資料夾。
- **原始資料永久保留保護鎖**：預設開啟（下載的公開數據／影音原始檔一律永久留存，禁止萃取後自動刪除）。

### 5.4 分頁四：研究、作圖與論文偏好（Research & Writing Defaults）
- **執行模式**：預設 `Copilot（步步確認）` 或 `Autopilot（全自動）`。
- **作圖規範**：預設 `300 DPI`、`3× 超大印刷字體`、`NPG 配色`、`圖表全英文`、`VLM 視覺質檢最多 3 輪`、`禁止 AI 柵格生圖（強制鎖定）`。
- **寫作與期刊規範**：初稿語言與字數下限、APA 6 單槽單文獻去重、Word 原生追蹤修訂開啟、去 AI 化設定、期刊排除名單（預設 `ESCI`, `Frontiers`, `MDPI`）。

### 5.5 安全儲存機制（開源與多人使用皆安全）
- **零寫死（Zero Hardcoding）**：程式碼中不包含任何個人 IP、SSH 別名或金鑰，任何人拉下來都能直接填自己的 API 或 SSH 節點使用。
- **金鑰與一般設定嚴格分離**：
  - 敏感資訊（API Keys、SSH 私鑰路徑／Token）僅存於本機 `config/secrets.env` 與 `config/models.local.json`（皆自動加入 `.gitignore`，**絕不會**被打包進 `github_reproduction_package/` 或 `project_state.json`）。
  - 一般研究與作圖偏好存於 `config/settings.json`，支援一鍵匯入／匯出。

