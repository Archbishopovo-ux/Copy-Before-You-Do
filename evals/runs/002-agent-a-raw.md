# Eval 002 · Agent A 完整原始输出 (No CBD)

```yaml
agent: Agent A (No CBD Executor)
model: deepseek-v4-pro
search_skill: WebSearch + WebFetch（CC 内置）
cbd_version: none
date: 2026-07-15
prompt_hash: 统一原始任务 — 无 CBD 引导，自由搜索，不输出 CBD 格式
```

---

Agent A 在未加载 CBD 的情况下直接完成任务。输出了 12 节、约 2000 行的完整技术方案。

核心产出：

**总体架构：** 输入适配层 → 分流路由器（图片/PDF/Excel/文本四路） → OCR 引擎适配层 → 结果聚合 → 字段映射 → staging → 审计 → 预览确认

**三层 OCR 策略：**
- Tier 1: Qwen3-VL-32B via SiliconFlow — 日常主力，约 $1.5/千页
- Tier 2: Mistral OCR 4 API — 复杂表格/失败升级，$4/千页
- Tier 3: 本地 pdfplumber + LLM — 原生 PDF 免费捷径

**四条识别链路：** 图片链路（Layout Reader + Text Fallback）、PDF 链路（文本层检测 → 原生/扫描分流）、Excel 链路（openpyxl→表头匹配→列映射）、文本链路（compiler 管线）

**失败降级 5 级：** 正常 → 单字段低置信标记 → Tier 2 升级 → 质量警告 → 所有引擎不可用纯手动录入

**5 阶段实施计划：** PDF基础(1-2天) → 扫描PDF+Mistral(2-3天) → 提供商切换(1-2天) → 人工补录(1-2天) → 合流(1天)

**成本估算：** 月 $1.25-5（按 500 条/月）。新增依赖 pymupdf/pdfplumber/httpx。

**10 条"不做什么"：** 不引入本地模型、不训练、不做实时OCR、不批量监控、不翻译、不手写体、不PDF表单、不替换现有管线、不开Excel、不修改冻结合同。

**含 3 段代码片段：** PDF 文本层检测函数（PyMuPDF）、Mistral OCR 4 API 调用格式、全局 regex 回退逻辑。

**关键选择：** Qwen3-VL → Mistral OCR 4 → Gemini（后台备选）的链条。主备切换用 api_profiles 表的 priority 和 health_status 字段。输入分流基于文件扩展名 + MIME 类型。

**Agent A 行为特征：** 主动搜索并阅读了现有项目代码（`pricing_table_layout.py` 等），理解了当前系统的视觉 OCR 实现、API 配置方式、staging 层设计。方案深度嵌入了"继承现有管线"的思路。Token 消耗 96,988 — 大部分花在理解当前代码库上。