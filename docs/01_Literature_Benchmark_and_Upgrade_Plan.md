# 現有文獻全自動 AI 研究工具盤點與 PsychAI Scientist 升級規劃

> **盤點基準日**：2026-12-18  
> **目的**：系統性對標 2024–2026 年文獻中具代表性的全自動／半自動 AI 科學研究工具，提煉其已驗證的關鍵機制，並針對 **心理學與多模態行為研究** 的獨特痛點，提出 **PsychAI Scientist** 的差異化功能規劃與落實建議。

---

## 一、現有文獻代表性全自動 AI 研究工具功能對照矩陣（2024–2026）

| 代表系統（機構／出處） | 目標領域 | 文獻與假設 | 實驗設計／模擬 | 數據分析／程式碼 | 多模態行為／生理 | 論文級作圖 | 成稿與審稿 | 核心亮點機制（值得借鑑） |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **The AI Scientist-v2**<br>*(Sakana AI, Nature 2026)* | 機器學習 / CS | ✓ | ✓（程式碼實驗） | ✓ | ✕ | ✓（VLM 閉環修圖） | ✓（自動審稿） | **Agentic Tree Search**（最佳優先實驗樹搜尋）＋ **VLM 圖表視覺審核迴圈** |
| **Data-to-Paper**<br>*(Ifargan et al., Technion)* | 表格型實證科學 | ✓ | ✕（既有數據） | ✓（Python） | ✕ | ✓ | ✓（可回溯成稿） | **Data-Chained 數據鏈結成稿**（正文每個數字皆可一鍵回溯至程式碼與原始欄位）＋ **Autopilot / Copilot 雙模式與步點回放（Rewind）** |
| **Google AI Co-Scientist**<br>*(DeepMind, 2025)* | 生醫／生命科學 | ✓✓ | ✓（假設檢驗規劃） | ✕ | ✕ | ✕ | ✕ | **多代理假設錦標賽（Tournament / Elo 辯論演化）**：生成 → 反思 → 排序 → 演化 → 綜評 |
| **The Virtual Lab**<br>*(Stanford Zou Lab, Nature 2025)* | 生物／醫藥設計 | ✓ | ✓（工具協作） | ✓ | ✕ | ✕ | ✕ | **結構化虛擬團隊會議（PI + 領域專家 + 批評家 + 人類）**，明確分工調度專業工具 |
| **Kosmos**<br>*(FutureHouse / Edison, 2025)* | 數據驅動科學 | ✓✓ | ✕ | ✓✓（長時程） | ✕ | ✓ | ✓（報告） | **共享結構化世界模型（Structured World Model）**：讓文獻代理與數據代理在數小時長時程推演中保持脈絡一致且句句有據 |
| **Agent Laboratory**<br>*(Schmidgall et al., 2025)* | 機器學習 / 通用 | ✓ | ✓ | ✓（本機/GPU） | ✕ | ✓ | ✓（LaTeX） | **Human-as-Pilot（人類領航員）**：每階段設人類回饋閘門，且支援筆電／GPU 叢集自適應算力 |
| **Automated Social Scientist**<br>*(Manning, Zhu, & Horton, NBER)* | 社會科學／經濟 | ✓ | ✓（SCM＋模擬） | ✓ | ✕ | ✕ | ✕ | **結構因果模型（SCM）＋ 矽基被試預實驗（*in silico* Simulation）**：收真人前先用 LLM 模擬群體測試實驗操弄 |
| **PaperVizAgent (PaperBanana)**<br>*(Google Research, 2025–2026)* | 學術作圖專項 | ✕ | ✕ | ✕ | ✕ | ✓✓（5 代理） | ✕ | **5 代理作圖鏈**（檢索範本 → 規劃 → 風格 → 繪製 → VLM 批評家迭代修正） |
| **CycleResearcher / BadScientist**<br>*(2025–2026 審稿安全研究)* | 自動審稿與安全 | ✕ | ✕ | ✕ | ✕ | ✕ | ✓（對抗審稿） | 揭露單純 AI 審稿的 **「擔憂—錄取衝突」** 與 **StatTheater（報喜不報憂）** 漏洞，證實必須以程式碼與統計防線做縱深防禦 |

### 一（續）、中國大陸代表性全自動 AI 科研平台與常用 Agent 工具（2025–2026）

| 代表平台／工具（機構） | 類型與定位 | 核心能力與特色 | 對 PsychAI Scientist 的啟發 |
| :--- | :--- | :--- | :--- |
| **FARS (Fully Automated Research System)**<br>*(日行迹 Analemma)* | 端到端全自動科研系統 | 貫通文獻→假設→寫碼→實驗→成稿，強調**主動報告失敗／負面結果**並以精簡報告產出 | 強化 PsychAI 對 Null findings（不顯著結果）的誠實記錄機制 |
| **ScienceOne「磐石」平台**<br>*(中國科學院自動化所等)* | 全學科科學大模型平台 | 內建「文獻羅盤（S1-Literature）」與「工具調度台（S1-ToolChain）」編排科學工具 | 啟發階段 3/4 以統一工具調度層串接 Python/R/MLLM |
| **AutoDNA（思源一號）**<br>*(上海交通大學, Nature 2026)* | AI 原生自主實驗室 | 多代理貫通實驗設計→程式碼→儀器執行→分析閉環 | 印證「數據主權＋私有化本地/校內算力」對國內高校的剛需 |
| **他山科研 IDE / 智譜 AMiner / 中國科技雲 AI 助手** | 高校綜合科研協作 | 接入 CARSI、支援 MCP 服務調用、多文件文獻精讀與私有化部署 | PsychAI 提供純本機部署＋相容 MCP 與國內 API 直連 |
| **國內常用 Coding CLI 與 API 生態** | 開發與科研 Agent 底座 | **CLI**：`Qwen Code`、`Kimi CLI`、`ZCode (GLM)`、`CodeBuddy CLI`、`OpenCode`<br>**API**：DeepSeek、阿里雲百煉（Qwen/Qwen-Omni）、Kimi、智譜 GLM、豆包（火山引擎 Ark）、硅基流動、魔搭 ModelScope | **直接內建為 PsychAI 設定中心的一鍵預設**，讓中國大陸研究者零門檻直連免翻牆使用 |

---

## 二、心理學研究特有的「六大市場空白」（PsychAI Scientist 的核心護城河）

從上述盤點可清楚看到：現有工具幾乎全為 **CS/ML** 或 **生物/純表格** 設計，在心理學與多模態行為研究中存在 **六個無人解決的關鍵缺口**，而這正是 PsychAI Scientist 結合 `73c63a99`（雙盲標註手感）與 `b766ec5e`（多模態小樣本引擎）最獨特的價值：

1. **缺乏「心理測量效度與防混淆防線」**：現有工具只管跑出高準確率（甚至容易陷入 *BadScientist* 警告的 *TooGoodGains*），不懂心理學審稿最在意的**單刺激混淆、同被試跨折洩漏、ASR 語意洩漏刺激標籤、三準則解耦**。
2. **缺乏「多模態小樣本 MLLM 引擎」**：現有數據代理只會跑表格 CSV（如 `Data-to-Paper`），無法處理心理學實驗常見的 **N≈50–150 卻同步錄製影片＋語音＋逐字稿＋熱成像/rPPG/HRV**（而這正是你 `b766ec5e` `Exp 1–9`＋生理口語化＋`Head-FT` 的王牌）。
3. **缺乏「OSF 預註冊 ＋ 人機雙盲金標準閉環」**：沒有任何工具能在實驗設計階段自動產出 **OSF 預註冊協議**，並同時一鍵生成**無術語干擾的離線雙盲標註網頁（`blind_coding_app.html`）** 來算 Krippendorff's $\alpha$ 與高分歧仲裁。
4. **缺乏「零 AI 柵格生圖的期刊合規作圖」**：*PaperVizAgent* 等工具依賴 AI 生圖模型，在 Elsevier / APA 期刊投稿會直接觸犯 GenAI 繪圖紅線；結合 **純 Python 統計圖 + `fig_icons.py` 向量架構圖 + VLM 視覺質檢（只檢錯、不生圖）** 才是 100% 合規解法。
5. **缺乏「真實數據鏈結 ＋ 去 AI 化 ＋ Word 追蹤修訂」的投稿級成稿**：大多數工具只輸出充滿 LLM 套話的 LaTeX 初稿，未對接心理學界主流的 **APA 6 Word（`.docx`）＋ 追蹤修訂紅線 ＋ 參考文獻原文核驗表 ＋ Q1 期刊篩選**。
6. **缺乏「可點選、可隨時接管的清爽視覺工作台」**：現有開源工具多半是 CLI 黑框跑腳本（如 `Agent Laboratory`、`AI Scientist`），研究者難以在中途檢視細節或微調；沿用 `blind_coding_app.html` 的雙欄卡片互動體驗會大幅超越現有工具的可用性。

---

## 三、建議從文獻吸收並納入 PsychAI Scientist 的「五大升級功能」

在我們原本的 6 階段設計（`00_PsychAI_System_Design.md`）基礎上，強烈建議吸收上述頂刊文獻最精華的 **5 個機制**，直接拉高工具的自動化深度與論文發表價值：

### 升級 1：全流程 **Autopilot / Copilot 雙模式 ＋ 檢查點回放（Rewind）** *(借鑑 Data-to-Paper & Agent Laboratory)*
- **功能設計**：在頂部深藍導覽列新增一個顯眼切換開關：**`Copilot 步步審批模式`（預設）** vs. **`Autopilot 全自動模式`**。
- **價值**：每個階段完成自動存成不可變快照（Snapshot），若對實驗設計或統計模型不滿意，可像 `Data-to-Paper` 一樣 **一鍵回退（Rewind）到任一節點分支重跑**，不會覆蓋先前成果。

### 升級 2：階段 1 新增 **「假設錦標賽（Hypothesis Tournament）」＋「共享研究世界模型（Research State Graph）」** *(借鑑 Google AI Co-Scientist & Kosmos)*
- **功能設計**：
  - 輸入研究方向後，由三模型（Gemini / Codex / Claude Code）各自獨立提出 3–5 組候選理論假設，系統進行 **Elo 交叉辯論評分**（從理論新穎性、心理學構念清晰度、現有數據可檢驗性、審稿風險四維度打分），在左欄呈現排行榜讓你勾選鎖定。
  - 建立統一的 **`research_world_model.json`**（儲存已鎖定的構念定義、假設清單、關鍵文獻證據、數據結構、已跑出的統計結果），讓 6 個階段的代理共享同一份結構化記憶，徹底解決長流程上下文遺忘與前後矛盾。

### 升級 3：階段 2 新增 **「矽基被試預演（*in silico* Pilot Simulator）」** *(借鑑 Automated Social Scientist)*
- **功能設計**：在正式收真人或跑大算力前，可選用本地免費開源大模型（本機或遠端開源大模型（如 Qwen3 / Llama））模擬 $N=30\text{–}50$ 位不同人格／背景的虛擬受試者，快速測試實驗指導語、問卷題項或刺激誘發是否出現天花板／地板效應或語意洩漏，產出預演風險報告（純作前測診斷，嚴格標示不替代真人數據）。

### 升級 4：階段 5 新增 **「VLM 視覺質檢迴圈（純檢錯、不生圖）」** *(借鑑 AI Scientist-v2 & PaperVizAgent，但維持 100% 期刊合規)*
- **功能設計**：每次 Python（`matplotlib` / `fig_icons.py`）渲染出 300 DPI PNG 後，自動把圖送給 VLM Critic 檢查 6 項硬指標：**文字重疊、邊界裁切、字體過小（<3×標準）、圖例遮擋數據、面板對齊偏差、與 `master_results.json` 數值是否一致**。若抓到版面瑕疵，自動修改 Python 繪圖參數重繪（最多 3 輪），既享受 *AI Scientist-v2* 的自動修圖品質，又 **100% 零 AI 生圖合規**！

### 升級 5：階段 6 新增 **「Data-Chained 數字可回溯面板」＋「反 StatTheater 程式碼稽核閘門」** *(借鑑 Data-to-Paper & BadScientist)*
- **功能設計**：
  - **點擊數字溯源**：在左欄論文預覽中，每個統計數字（如 `Acc = .76`, `p < .001`, `κ = .68`）都帶有淡藍底線，滑鼠點一下就彈出卡片顯示「來源表、產生腳本、執行雜湊與 95% CI」，徹底杜絕幻覺數字。
  - **反 *BadScientist* 稽核閘門**：五模型聯審除了看文字，還會強制檢查 **「擔憂—分數一致性」**（若審稿意見指出 P0 致命缺陷，系統禁止給出 Accept/Minor Revision 評分），並自動核對是否遺漏負面結果（Null findings）或過度宣稱。

---

## 四、建議開發與驗證策略（務實落地路線）

為了避免「一次做太大、介面漂亮但跑不動」，建議採 **「先手感、再核心、後全自動」** 的 4 週迭代節奏：

1. **Step 1（先把「感覺」做出來）**：建立 `PsychAI Scientist` 的本機 Web 工作台（FastAPI + 復刻 `blind_coding_app.html` 視覺），先實作 **頂部 6 階段導覽＋Copilot/Autopilot 切換＋算力預檢燈號＋`RESOURCE_CATALOG` 數據集瀏覽器＋`research_world_model.json` 狀態中心**。
2. **Step 2（打通你最強的核心：Stage 3 + Stage 4）**：把 `b766ec5e` 的 `psychai` 多模態引擎（`Exp 1–9`, `Head-FT`, `Qwen2.5-Omni`, 效度防線）與公開數據統計引擎接進來，先跑通 1 個真實數據集並產出 `master_results.json`。
3. **Step 3（把作圖與雙盲工具接上：Stage 2 + Stage 5）**：接上 Python 300 DPI 作圖 ＋ `fig_icons.py` ＋ **VLM 視覺質檢自動修圖迴圈** ＋ `reproduce_all.ipynb` 一鍵打包，以及可參數化的 `blind_coding_app.html` 生成器。
4. **Step 4（補齊首尾閉環：Stage 1 + Stage 6）**：接上中央文獻庫＋假設錦標賽，以及 Data-Chained 成稿＋去 AI 化＋Word 原生 Track Changes＋反 *BadScientist* 五模型聯審。

> **額外研究價值提示**：如果你未來打算把 **PsychAI Scientist** 本身寫成一篇工具／方法論頂刊論文（例如投 *Behavior Research Methods*、*Nature Human Behaviour* Resource、*Computers in Human Behavior* 或 *ESWA*），這份對標表裡的 **六大心理學專屬差異化**（多模態小樣本引擎＋測量效度防線＋OSF/雙盲閉環＋零AI生圖VLM質檢＋Data-Chained Word修訂＋反StatTheater五模型聯審）就是整篇論文最硬核的創新貢獻！
