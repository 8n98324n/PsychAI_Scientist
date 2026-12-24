<div align="center">

# PsychAI Scientist

**基于函数库优先架构、人机协同与隐私稽核治理的行为科学端到端人工智能科研工作台**

[English](./README.md) | [繁體中文](./README.zh-TW.md) | **简体中文**

</div>

---

PsychAI Scientist 是一套开源、本地优先、原生支持三语切换（**English / 繁體中文 / 简体中文**）的桌面与网页端科研工作台，专为心理学、行为科学与计算社会科学研究者打造。

本系统采用**函数库优先解耦架构（Library-First Architecture）**，将所有确定性多模态特征提取、统计检验、心理计量、机器学习与模态路由大语言模型推理全数委派予独立开源的 [`psychai`](https://github.com/8n98324n/psychai) Python 工具包执行——从根本上杜绝大语言模型即席写码幻觉，同时为不编写代码的研究者提供低认知负荷的双栏卡片操作界面。

## 核心特色

- **五阶段实证流程＋多轨道工作空间**：文献发想与绪论草稿 → 实验设计与 OSF 预注册 → 跨节点数据收集与四平台自动获取（HuggingFace、Zenodo、OSF、Kaggle）→ 六大工具箱委派 `psychai` 实算 → 数据链接成稿与多模型反过度宣称联审；同步整合 **PRISMA 系统性综述**、**BabelDOC 版面保留双语文献精读器**与 **期刊审稿回复工作台**。
- **任意阶段中途切入与本地文件夹直接绑定**：支持直接自阶段 3 或阶段 4 建立项目并绑定既有本地实验文件夹，无须重复复制庞大多模态原始影音。
- **混合多供应商模型路由与硬性气隙离线锁定**：统一调度云端 API、订阅制 CLI、本地离线 GPU（Ollama）与远程 SSH 节点；开启顶部 **气隙离线隐私模式** 后，后端将硬性阻断一切外部连接，保护受伦理审查（IRB）管制的真人受试者数据。
- **双轨持久化操作审计日志**：自动记录界面互动、后端 API 耗时（ms）与报错轨迹至 JSONL／Markdown 审计日志，并递归遮罩所有 API Key、密钥与 Base64 数据。

## 快速启动

### 方式一：Windows ／ Apple macOS 免安装一键双击启动（最推荐）

**完全无须预先安装 Python、Anaconda、Git 或输入任何命令**——所有运行环境均隔离在本文件夹内的 `.runtime/`，删除文件夹即可干净卸载：

1. 在 GitHub 右上角点击 **`Code` → `Download ZIP`** 并解压至任意文件夹。
2. 按您的操作系统双击启动器：
   - **Windows 用户**：直接双击 **`Start_PsychAI_RA.bat`**
   - **Apple macOS 用户（支持 Apple Silicon 与 Intel）**：直接双击 **`Start_PsychAI_RA.command`** *（首次运行若弹出 macOS 未验证开发者提示，请右键文件 → 点击**“打开”**一次即可）*
3. 首次双击将自动下载轻量引擎 `uv`、创建独立 Python 3.12、安装预编译依赖包（`dlib-bin`、MediaPipe、OpenSMILE、SciPy，如直连较慢会自动切换清华 PyPI 镜像），并自动补齐 `psychai` 核心库与模型后弹出浏览器进入 **`http://127.0.0.1:8767`**（首次约 1–2 分钟；**第二次以后仅需约 3 秒**）。

### 方式二：开发者／既有 Python 环境启动

```bash
# 1. 安装底层核心函数库 psychai
pip install -e ../psychai

# 2. （选填）指定外部个人数据目录，保持开源仓库 100% 干净
export PSYCHAI_DATA_DIR="/path/to/your/personal_psychai_data"

# 3. 启动零第三方框架依赖的本地服务器
python backend/server.py
# 在浏览器打开 http://127.0.0.1:8767
```

## 仓库结构

- `backend/` — 零第三方框架依赖的本地 HTTP 服务器（85 项 REST API）、多模型路由、受控 ReAct 研究代理、四平台公开数据集获取器、BabelDOC 版面提取器与 `psychai` 桥接层
- `ui_prototype/` — 完整三语互动前端界面（`i18n/strings.json`、`psychai_i18n.js`、`psychai_app.js`、`psychai_extensions.js`）
- `config/` — 仅含去个人化 `.example` 模板（不含任何个人密钥、项目或数据集）
- `designer/` — 通用系统工程与学术写作规范 Skill
- `desktop/` 与 `*.bat`/`*.vbs` — Windows 桌面启动器脚本
- `docs/` — 系统架构与设计文档


## 开源许可与引用方式

本项目采用 **GNU Affero General Public License v3.0（AGPL-3.0）** 开源许可，完整条款请参阅 [`LICENSE`](./LICENSE)。

若您在研究、软件或学术论文中使用 PsychAI Scientist，请点击 GitHub 右侧的 **“Cite this repository”** 或参考 [`CITATION.cff`](./CITATION.cff) 引用本项目：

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
