# Run 002 · No CBD · 货代 OCR 技术方案选择

```yaml
model: deepseek-v4-pro
search_skill: WebSearch + WebFetch（CC 内置）
cbd_version: none
date: 2026-07-15
task_id: 002-ocr-tech-choice
mode: no-cbd
```

---

## 原始输出摘要

Agent A 在未加载 CBD 的情况下直接完成任务，输出了一份完整技术方案，主要特点：

**选择了三层架构：**
- Tier 1: Qwen3-VL-32B via SiliconFlow（日常主力）
- Tier 2: Mistral OCR 4 API（复杂表格/失败升级）
- Tier 3: 本地 pdfplumber + 纯文本 LLM（原生 PDF 免费捷径）

**包含完整的架构图和分场景链路：**
- 图片链路、PDF 链路（原生/扫描分流）、Excel 链路、文本链路
- 每条链路有明确的处理步骤和 fallback 路径

**失败降级 5 级策略：**
- 重试 → 切备用提供商 → 切 Tier 2 → Tier 3 → 人工补录界面

**5 阶段实施计划：**
- PDF 基础支持 → 扫描 PDF + Mistral → 提供商切换 → 人工补录 → 合流

**明确 10 条"不做什么"**，包括不引入本地模型、不训练、不替换现有管线。

**成本和维护估算：** 约 $1.25-5/月，新增 3 个 Python 依赖。

**关键技术细节：** 含具体代码片段（PDF 检测、Mistral API 调用格式）。

（完整原始输出 12 节，约 2000 行，保存在 Agent A 输出文件中）