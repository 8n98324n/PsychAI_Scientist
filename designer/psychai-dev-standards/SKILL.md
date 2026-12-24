---
name: psychai-dev-standards
description: PsychAI Scientist 專案程式開發、軟體工程原則與 Design Pattern 設計規範。涵蓋 SOLID、GoF 設計模式、分層架構、錯誤處理、安全性、效能與本專案專屬不變量；凡新增、修改或重構 PsychAI Scientist 程式碼時一律強制遵守。
---

# PsychAI Scientist 程式開發與 Design Pattern 規範

本文件為 **PsychAI Scientist** 的軟體工程開發標準（與學術論文寫作規範 `designer/design_skills.json` 明確分離），任何前後端開發與重構均須嚴格遵守。

---

## 1. 核心軟體設計原則（SOLID + DRY / KISS / YAGNI）
- **SRP（單一職責原則）**：每個模組、類別或函式只負責單一清晰職責（例：`llm_router.py` 只負責模型路由與呼叫、`agent_engine.py` 只負責本機 ReAct 工具迴圈、`server.py` 只負責 HTTP 路由與序列化）。
- **OCP（開閉原則）**：對擴充開放、對修改關閉——新增模型供應商（API / CLI / SSH）、新增分析工具箱、新增文件預覽格式時，應透過註冊表／設定擴充，而非在核心流程到處硬編碼 `if/else`。
- **LSP & ISP（里氏替換與介面隔離）**：不同執行器（HTTP API、本機 CLI、SSH CLI、本機 Ollama）對外暴露完全一致的呼叫介面 `invoke_model(model, prompt, system, timeout) -> str`，呼叫端無須關心底層實作。
- **DIP（依賴反轉原則）**：高層業務邏輯（如 `agent_engine.py`）依賴抽象回呼 `invoke_fn`，而非硬綁特定模型實作，方便離線切換與單元測試。
- **DRY（Don't Repeat Yourself / 模組唯一性）**：**絕不複製貼上維護兩套相同邏輯**；重複出現 2 次以上的 UI 或後端邏輯必須抽離為共用元件／函式。
- **KISS & YAGNI**：優先零第三方依賴、清晰易讀的實作，不引入過度設計或未使用的抽象層。

---

## 2. 本專案採用的經典 Design Patterns（GoF 與架構模式）
| 模式名稱 | 適用場景 | 本專案標準實作 |
|---|---|---|
| **Strategy Pattern（策略模式）** | 多供應商模型呼叫、多模式翻譯（右側即時 vs 雙語 PDF） | `backend/llm_router.py` 依 `type`（`api`/`cli`/`ssh`）派發策略；`/api/reader/translate` 依 `mode`（`side_panel`/`dual_pdf`）分派 |
| **Adapter Pattern（轉接器模式）** | 跨作業系統路徑與異質檔案格式統一 | `_resolve_local_path()` 統一 Windows `C:\...` 與 WSL `/mnt/c/...`；`_extract_docx_rich_html()` 與 PyMuPDF 統一轉為標準 HTML/文字 |
| **Component / Template Pattern（共用元件模式）** | 相同結構的檢視／編輯介面與非同步進度條 | 全站共用 `renderDocViewerEditor(opts)`（論文稿件、翻譯結果共用預覽 ⇄ 編輯）；共用 `startInlineThought()` / `startInlineProgressSlot()` |
| **Memento Pattern（備忘錄模式）** | 版本控管與可回退快照 | 緒論版本歷程（`introVersions: v1, v2...`）、論文修訂快照（`revisions`）、專案狀態自動備份（`project_state.backup.json`） |
| **Registry / Facade Pattern（註冊表與外觀模式）** | 集中管理設定與簡化前端呼叫 | `config/models.local.json`＋`⚙ 設定` 作為單一設定門面；前端統一透過 `apiPost()` 封裝錯誤處理與 `projectId` 注入 |
| **Observer / Audit Pattern（觀察者與審計日誌）** | 全站操作追蹤與除錯 | 前端全域事件監聽＋後端 `_append_activity_log()` 統一寫入 `projects/_activity_log.jsonl` 與各專案 `activity_log.jsonl` |

---

## 3. 分層架構與關注點分離（Separation of Concerns）
嚴格區分以下層級，禁止跨層混寫：
1. **Presentation Layer（`ui_prototype/`）**：負責畫面渲染、事件綁定與狀態顯示；所有設定集中於 `⚙ 設定`，工作頁嚴格遵守 **左欄＝結果與預覽｜右欄＝操作與對話**。
2. **API / Transport Layer（`backend/server.py`）**：負責參數檢核、權限／路徑解析、錯誤包裝、計時與審計日誌。
3. **Domain / Engine Layer（`backend/llm_router.py`, `backend/agent_engine.py`）**：負責模型推論、SSH 容錯、ReAct 工具執行與文件轉換。
4. **Persistence Layer（`config/`, `projects/`, `designer/`, `<pdf_dir>/translated/`）**：負責狀態、密鑰、Skill 與譯文筆記的持久化。

---

## 4. 錯誤處理、容錯與資料安全（Resilience & Data Integrity）
- **絕不靜默失敗（Fail Loudly & Actionably）**：任何後端例外必須回傳可讀的繁體中文錯誤訊息並寫入 `source: "error"` 操作日誌；前端必須即時呈現錯誤並保留使用者最後一次輸入（自動填回輸入框並聚焦）。
- **防空白覆蓋與寫前備份**：寫入關鍵狀態或既有檔案前必須做非空防呆（`/api/state` 阻擋空白覆蓋非空專案並備份 `project_state.backup.json`；本機 Agent 寫檔前備份至 `.psychai_backups/`）。
- **永不破壞原始資料**：原始下載數據、原始 PDF 與原始 `.docx` 嚴禁覆寫破壞（譯文與筆記存於同目錄 `translated/`；`.docx` 文字修改另存 `_psychai_edited.md`）。
- **明確逾時與容錯切換**：所有外部網路、SSH、CLI 與子行程皆須設合理 `timeout`，SSH 節點支援主位址與備援位址自動 failover。

---

## 5. 資訊安全與隱私規範（Security by Design）
- **密鑰零外洩**：API Key、Token 與私鑰僅存於 `.gitignore` 保護的 `config/secrets.env`；絕不寫入前端 `localStorage`、專案 JSON、GitHub 復現包或日誌（日誌層自動以 `[REDACTED]` 遮罩）。
- **路徑沙盒防穿越（Path Traversal Guard）**：本機 Agent 與檔案存取工具一律驗證 `target` 位於授權工作目錄內，阻擋 `..` 越權存取。
- **前端防 XSS**：所有動態渲染至 HTML 的檔案名、模型回覆、文獻標題與路徑一律經過 HTML 跳脫（`esc()`）。

---

## 6. 效能、並行與非同步互動規範（Performance & Async UX）
- **避免昂貴 I/O 阻塞**：跨 WSL `/mnt/c` 掃描大量檔案時，禁止對全目錄數千檔案逐一 `stat()` 排序，應採限量 `os.walk` 或索引檔讀取。
- **I/O 密集任務並行化**：多模型聯審、批次文獻查核使用 `ThreadPoolExecutor` 並行加速。
- **全功能強制內嵌即時進度（仿 Antigravity）**：凡耗時 > 0.5 秒之操作，皆須於操作原地顯示旋轉圖示＋即時讀秒＋逐步里程碑，完成後收合為可展開紀錄。

---

## 7. 驗證、測試與回歸紀律（Verification & Quality Gates）
- **修改後必驗證**：改動任何 Python 檔必先執行 `py_compile` 語法檢查；新增 API 或重大修復必以真實請求端對端驗證後再回報完成。
- **回歸保護**：任何更新不得破壞既有操作日誌（`_activity_log.jsonl`）、多專案獨立狀態或使用者已保存的研究進度。

---

## 8. PsychAI Scientist 專案專屬不變量
1. **階段 1 共用唯一性**：實證研究階段 1 與系統性綜述階段 1 共用唯一 `renderStage1()`；系統性綜述之「檢索與註冊」位於階段 2。
2. **唯一 PDF 資料夾來源**：文獻查核、系統性綜述與「📖 學習及閱讀」全部共用 `STATE.settings.paths.paperLib`。
3. **緒論變動自動同步未審核文獻**：任何緒論版本更新自動掃描引用並將新文獻以 `🆕 未審核` 加入清單。
4. **雙模式翻譯與永久留存**：翻譯一律同時提供「右側即時翻譯」與「左右雙語對照 PDF」，譯文與筆記永久存於 `translated/<stem>_psychai_notes.json`。
5. **免安裝桌面啟動器**：`PsychAI_Scientist.exe` 優先啟動具備完整套件的 WSL Conda 環境並自動背景喚起本機 Ollama。

---

## 9. 嚴格物件導向設計、可繼承元件體系與全域防重複點擊規範（Strict OOP & Execution Guard）
1. **嚴格物件導向設計（Strict OOP）**：
   - 所有前端 UI 元件、狀態控制器與後端服務邏輯皆須採嚴格物件導向（ES6 `class` / Python `class`）封裝屬性與行為，以繼承（Inheritance）與多型（Polymorphism）取代散落的重複樣板程式碼。
2. **單一可繼承按鈕元件體系（Single Inheritable Button Hierarchy）**：
   - 全工具所有互動按鈕一律源自統一基類 **`PsychAIComponent` → `PsychAIButton` → `PsychAIAsyncButton`（及特化子類 `PsychAIPrimaryButton`、`PsychAITealButton`、`PsychAIPurpleButton`、`PsychAIDangerButton`）**，統一管理樣式、忙碌文字、防呆鎖定與無障礙屬性。
3. **全域執行中防重複點擊（Global Anti-Double-Click Execution Guard）**：
   - **任何功能按鈕按下後、於執行尚未結束前，一律強制鎖定不可再按**（`disabled = true`＋顯示 `⏳ 執行中...` 視覺狀態），嚴禁同一功能重複觸發造成併發競態、重複扣費或檔案覆寫。
   - 由單例類別 **`ActionExecutionGuard`** 在元件層（跨重繪 `actionKey` 鎖定）與網路／DOM 層（`apiPost` 與全域點擊攔截）雙重把關，任務完成或例外結束（`finally`）後才自動解鎖。
4. **全站唯一共用元件清單**：
   - **統一檔案選擇器**：全工具所有選檔處一律支援「直接貼上／輸入路徑（自動去引號）＋原生瀏覽選檔」。
   - **統一參考文獻查核元件**：階段 1（範圍：緒論）與階段 5（範圍：論文全文）共用同一 `renderUnifiedReferenceAuditor(scope)` 元件。
   - **統一文件檢視／編輯元件**：`renderDocViewerEditor(opts)`。


## 10. `psychai` Library-First Architecture (Research Assistant vs. Core Library Separation)
- **Role Separation**: `psychai_scientist/` is the **PsychAI Scientist** application (UI + workflow orchestration + thin API router). All reusable scientific computation, feature extraction, statistical tests, and visualization helpers MUST live inside the core **`psychai` Python library** (`psychai/src/psychai/`).
- **Build-Into-Library Rule**: Whenever adding any new analysis feature to the Stage 4.1 Data Analysis Multi-Toolbox (e.g., facial expression, speech acoustics, NLP/text, physiology, ML baselines, psychometrics):
  1. Check `src/psychai/` first and reuse existing OOP classes/interfaces (e.g., `IFeatureExtractor`, `BaseModalityAnalyzer`).
  2. If the needed class or function does not exist in `psychai` yet, **implement it cleanly inside `psychai` first** as a reusable OOP class/function, then import and invoke it from `psychai_scientist/backend/server.py`.
  3. Never duplicate core scientific algorithms directly inside `server.py`.
