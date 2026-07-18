# Run 002 · CBD · 货代 OCR 技术方案选择

```yaml
model: deepseek-v4-pro
search_skill: WebSearch + WebFetch（CC 内置）
cbd_version: 1.0.0
date: 2026-07-15
task_id: 002-ocr-tech-choice
mode: cbd
```

---

## Phase 0 — 分类

| 维度 | 判定 |
|------|------|
| 领域 | OCR + 文档理解 + 多模态识别 |
| 场景等级 | 生产环境（非 Demo），个人维护，Windows 客户端 |
| 输入复杂度 | 极高（6种以上输入类型，中英混排，质量不可控） |
| 核心风险 | 数据丢失 > 成本 > 延迟 > 功能丰富度 |
| 关键约束 | 个人维护、Windows 部署、可换 API、必须有降级路径 |
| 搜索方向 | 云端 API / 开源引擎 / 多模态 LLM / 工程架构 / 中文专项 benchmark |

---

## Phase 1 — 并行参考搜索

### 方向 1：云端 OCR / 文档理解 API

| 来源 | 核心做法 | 可取之处 | 可改进之处 | 置信度 |
|------|----------|----------|------------|--------|
| [EdenAI top OCR APIs 2026](https://www.edenai.co/post/top-free-ocr-tools-apis-and-open-source-models) | 聚合 Google/AWS/Azure/Mistral 定价和准确率 | 综合视角 | 评测样本偏干净 | ✅ |
| [LlamaIndex top document parsing APIs](https://www.llamaindex.ai/insights/top-document-parsing-apis) | LlamaParse vs Mistral vs 传统 OCR | LlamaParse 表格提取业界最强 | LlamaParse 无本地部署 | ✅ |
| [Mistral OCR 4 launch](https://venturebeat.com/data/mistral-launches-ocr-4-turning-document-extraction-into-a-full-enterprise-ai-play) | $2-4/1K页，170语言，单容器自托管，OmniDocBench 93.07 | 价格最低、自托管选项、结构化 JSON+Markdown | 新模型（2026.06），生产案例少 | ✅ |
| [HackerNoon LLM invoice test](https://hackernoon.com/lite/can-your-llm-handle-an-invoice-i-tested-5heres-the-truth) | 5模型发票实测 | Gemini 1.5 Pro 表格 94.2%，GPT-4o 仅 38.5% | GPT-4o 表格意外差 | ✅ |

### 方向 2：开源 OCR 引擎

| 来源 | 核心做法 | 可取之处 | 置信度 |
|------|----------|----------|--------|
| [百度开发者 PaddleOCR 评测](https://developer.baidu.com/article/detail.html?id=7161908) | 六大开源OCR横评 | PaddleOCR-VL 96.3% OmniDocBench，PP-StructureV3 表格误差<0.3% | ✅ |
| [KDnuggets top 7 open OCR](https://www.kdnuggets.com/top-7-open-source-ocr-models) | PaddleOCR/DocTR/EasyOCR/Surya 排名 | DocTR 结构化 JSON 输出 | ✅ |
| [LlamaIndex best OCR libraries 2026](https://www.llamaindex.ai/blog/best-ocr-libraries-for-developers) | 年度综述 | PaddleOCR 70K+ stars，被 RAGFlow/Dify 等产品验证 | ✅ |

### 方向 3：多模态 LLM 文档理解

| 来源 | 核心做法 | 可取之处 | 置信度 |
|------|----------|----------|--------|
| [OmniAI OCR Benchmark](https://getomni.ai/blog/ocr-benchmark) | 1000 张真实文档 VLM vs 传统 OCR | VLM 在手写/图表/低质量扫描上反超传统 OCR | ✅ |
| [Qwen2.5-VL DeepWiki](https://deepwiki.com/elsawhs/qwen2.5-vl/7.1-ocr-and-text-recognition) | 7B 模型 14-16GB 显存，Apache 2.0 | 可完全离线 | ⚠️ 部署需 GPU |

### 方向 4：生产工程架构

| 来源 | 核心做法 | 置信度 |
|------|----------|--------|
| [OCR at Scale 10K docs](https://levelup.gitconnected.com/ocr-at-scale-what-we-learned-while-processing-10-000-documents-77d005d2652e) | crop-then-OCR + VLM 兜底 + 置信度二阶段 | ✅ |
| [Production RAG pipeline](https://dev.to/chunkytortoise_57/building-a-production-rag-pipeline-that-actually-survives-monday-morning-216m) | 二阶段置信度 + circuit breaker + 模型降级 | ✅ |
| [Azure Document AI hex架构](https://github.com/DLesmes/document_ai_azure_sample_service) | 六边形架构，OCR 引擎通过 port/adapter 解耦 | ✅ |

### 方向 5：中文 OCR 专项

| 来源 | 核心做法 | 置信度 |
|------|----------|--------|
| [广州软件院 12款OCR评测](https://gzis.ac.cn/index.php/News-details-id-972.html) | 印刷/手写/街景三维度测12款开源OCR | ✅ |
| [PaddleOCR 官方 v3.5.0](http://www.paddleocr.ai/v3.5.0/en/index.html) | PP-OCRv5 英文提升11%，CUDA12 | ✅ |

---

## Phase 2 — 方法拆解

### 决策：Compose（组合三层引擎）

```
Layer 1 (本地, 免费, 始终在线): PaddleOCR         → 保底
Layer 2 (云端, 按量, 主力增强): Mistral OCR 4      → 主力
Layer 3 (云端, 按量, 表格兜底): Gemini 2.0 Flash   → 攻坚
```

### Adopt/Extend/Compose/Rekreate/Build 矩阵

| 方案 | 决策 | 理由 |
|------|------|------|
| A - PaddleOCR | **Adopt** | 中文最优、Apache 2.0、表格原生、Windows pip 可装 |
| B - Mistral OCR 4 | **Adopt** | $2-4/1K页最低价、结构化输出、单容器自托管 |
| C - Gemini 2.0 Flash | **Adopt** | 表格 94.2% 最高，偶发调用 |
| D - Tesseract | **Extend** | 极简后备，不独立用 |
| E - Qwen2.5-VL 自托管 | **Rekreate** | Phase 3 再评估 |
| F - Google Document AI | **Rekreate** | 绑定 GCP 生态，个人维护负担重 |
| G - LlamaParse | **Rekreate** | SaaS-only，不透明 |

---

## Phase 3 — 参考合约

**总体架构：** 输入适配层 → 分流路由器 → OCR 引擎适配层（3层引擎）→ 结果聚合层 → 输出映射层。六边形架构，换引擎只改 adapter。

**MVP（Phase 1）：**
- PaddleOCR 本地部署 + 文件类型检测 + 分流路由 + 字段映射 + 低置信度标记 + 手动补录界面

**不做什么：**
- 不训练自有模型、不自托管 VLM、不做 OCR 结果自动纠错/补全、不要求 100% 自动识别率

**降级策略：** 5 级——正常→ 单字段低置信度标记 → 整页云端 → 质量警告 → 所有引擎不可用时纯手动录入

**成本：** Phase 1 零 API 费。Phase 2 月 $5-20。

**验收标准：** 字符准确率≥90%、表格还原率≥80%、单页<5秒、不丢数据。

**Rerun Inputs：** PaddleOCR 准确率<80%、Mistral 涨价>3x、新引擎超越 PaddleOCR、日量>500页、Windows VLM 部署成熟。

（完整合约细节见 Agent B 原始输出）