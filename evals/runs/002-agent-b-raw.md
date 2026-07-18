# Eval 002 · Agent B 完整原始输出 (CBD)

```yaml
agent: Agent B (CBD Executor)
model: deepseek-v4-pro
search_skill: WebSearch + WebFetch（CC 内置）
cbd_version: 1.0.0
date: 2026-07-15
prompt_hash: 统一原始任务 + CBD SKILL.md 完整流程 + 精确来源锚点要求
```

---

Agent B 执行了完整 CBD 流程。输出包括 Phase 0 分类、Phase 1 参考地图（5 方向 20+ 来源）、Phase 2 方法拆解（7 候选决策矩阵）、Phase 3 参考合约。

## Phase 0 分类

领域 OCR + 文档理解，生产环境，个人维护 Windows 客户端。核心风险：数据丢失 > 成本 > 延迟。5 个搜索方向。

## Phase 1 参考地图（摘要）

**方向 1 — 云端 API：** EdenAI 综合对比、LlamaIndex 评测（LlamaParse vs Mistral）、Mistral OCR 4（$2-4/1K页、170 语言、OmniDocBench 93.07、单容器自托管）、HackerNoon 5 模型发票实测（Gemini 1.5 Pro 表格 94.2%、GPT-4o 仅 38.5%）

**方向 2 — 开源 OCR：** 百度开发者 6 大引擎横评（PaddleOCR-VL 96.3%、PP-StructureV3 表格误差<0.3%）、KDnuggets top 7、LlamaIndex 2026 指南（PaddleOCR 70K+ stars、被 RAGFlow/Dify 验证）

**方向 3 — 多模态 LLM：** OmniAI 1000 文档 VLM vs 传统 OCR（VLM 手写/图表/低质量扫描上反超）、Qwen2.5-VL 7B（14-16GB 显存、Apache 2.0）、Arctic-Extract 6.6GiB 量化、RolmOCR

**方向 4 — 生产工程：** OCR at Scale 10K docs（crop-then-OCR + VLM 兜底）、Production RAG pipeline（二阶段置信度 + circuit breaker）、Azure 六边形架构（引擎通过 port/adapter 解耦）

**方向 5 — 中文专项：** 广州软件院 12 款 OCR 横评（印刷中文 PaddleOCR 最优）、PaddleOCR v3.5.0（PP-OCRv5 英文提升 11%、CUDA12）

## Phase 2 方法拆解

7 候选逐一决策：

| 方案 | 决策 | 理由 |
|------|------|------|
| PaddleOCR | **Adopt** — 本地核心 | 中文最优、Apache 2.0、表格原生、Windows pip |
| Mistral OCR 4 | **Adopt** — 云端主力 | 最低价 $2-4/1K页、结构化 JSON、自托管选项 |
| Gemini 2.0 Flash | **Adopt** — 表格兜底 | 表格 94.2% 最高、偶发调用 |
| Tesseract | **Extend** — 极简后备 | 不独立用、10MB、CPU 友好 |
| Qwen2.5-VL 自托管 | **Rekreate** — Phase 3 | 14-16GB 显存、等量化成熟 |
| Google Document AI | **Rekreate** — 不选 | 绑定 GCP、个人维护负担 |
| LlamaParse | **Rekreate** — 暂不选 | SaaS-only、不透明 |

**组合架构：Compose** — 三层引擎（PaddleOCR 本地保底 + Mistral OCR 4 云端主力 + Gemini 表格攻坚），而非单一引擎。

## Phase 3 参考合约

**总体架构：** 输入适配层（MIME 检测 + 预处理 + PDF 分解）→ 分流路由器（4 链路）→ OCR 引擎适配层（3 层、六边形架构）→ 结果聚合层 → 字段映射层

**MVP（6 项）：** PaddleOCR 本地部署、输入适配层、分流路由器、单一引擎链路、结果聚合+字段映射、低置信标记+手动补录

**可砍（8 项）：** Mistral OCR 4 云端集成、Gemini 表格兜底、手机照片增强、混合 PDF 逐页路由、Tesseract 后备、Golden eval suite、引擎热切换、批量队列

**不做什么（5 条）：** 不训练、不自托管 VLM、不做实时/视频流、不做多币种自动换算、不做 OCR 结果自动纠错

**降级策略（5 级）：** Level 0 正常 → Level 1 单字段低置信标记 → Level 2 整页云端升级 → Level 3 质量警告 → Level 4 手动补录 → 错误恢复（退避重试+降级+崩溃恢复）

**成本月 $1.25-5：** Phase 1 零 API 费，Phase 2 加 $5-20/月

**验收标准：** Phase 1 8 项（字符准确率≥90%、表格还原≥80%、单页<5s/CPU、连续 100 页不崩溃）+ Phase 2 5 项

**Rerun Inputs（6 个触发信号）：** PaddleOCR 实际准确率<80%、Mistral 涨价>3x、新引擎显著超越、日量>500 页、Windows VLM 部署成熟、新输入类型出现

## Agent B 行为特征

严格按照 CBD 流程：Phase 0 分类→ Phase 1 并行搜 5 个方向→ Phase 2 逐一决策→ Phase 3 写合约。搜索覆盖了 20+ 来源，每个有名称和性能数字。Token 消耗 54,834 — 比 Agent A 少（Agent A 花了大量时间读现有代码），但外部搜索面更广。

关键弱点：多数来源只有名称无 URL，数字在但出处不可追溯。