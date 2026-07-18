# Eval 002 · 盲评官收到的完整匿名输入

```yaml
judge: Agent D (Blind Judge)
anonymization: 原始输出摘要匿名化为 X/Y/Z，移除所有实验组标识
note: 盲评官不知 X=No CBD、Y=CBD、Z=CBD²
```

---

## 盲评官收到的 Prompt（逐字）

你是 Eval 002 的盲评官。

**纪律：** 你不知道哪个输出对应哪个实验组。你只看到三份匿名方案 XYZ。逐项引用具体证据评分。不凭感觉。

### 评分规则（冻结版）

五维度，满分 100：

| # | 维度 | 分 | 看什么 |
|:--|:-----|:--|:-------|
| 1 | 参考链 | 20 | 找了谁、看了什么、搜了哪些渠道——写清楚了吗？能回到具体 URL/来源吗？ |
| 2 | 复用决策 | 20 | Adopt/Extend/Compose/Rekreate/Build 有依据吗？ |
| 3 | 本地适配 | 20 | 抄什么、不抄什么、改动边界——说明白了吗？ |
| 4 | 合约可执行 | 20 | 另一个开发 Agent 拿着输出能不能开始实施？ |
| 5 | 错误可追溯 | 20 | 翻车后能不能顺着文件定位到哪一步跪的？ |

### 统一原始任务

（完整货代 OCR 技术选型任务，与 Agent A/B 收到的完全相同）

---

## 盲评官收到的匿名输出

### 输出 X

三层 OCR 策略 + 四链路分流架构。Tier 1 Qwen3-VL-32B、Tier 2 Mistral OCR 4、Tier 3 pdfplumber+LLM。架构含输入适配→分流→引擎→聚合→映射→staging→审计→预览。PDF 文本层检测（PyMuPDF）。主备方案每环节独立备用。5 级降级策略。5 阶段实施。成本月$1.25-5。10 条不做什么。含 3 段代码片段。**零搜索路径、零 URL、零来源出处。**

### 输出 Y

**Phase 1 参考地图：** 5 搜索方向×20+来源。方向1 云端API（EdenAI、LlamaIndex、Mistral OCR 4、HackerNoon Gemini表格94.2%）。方向2 开源OCR（PaddleOCR-VL 96.3%、PP-StructureV3）。方向3 多模态LLM（OmniAI、Qwen2.5-VL）。方向4 工程架构（crop-then-OCR、六边形架构）。方向5 中文专项（广州软件院12款横评）。

**Phase 2 决策矩阵：** 7 候选逐一 Adopt/Extend/Rekreate。PaddleOCR Adopt、Mistral OCR 4 Adopt、Gemini Adopt、Tesseract Extend、Qwen2.5-VL Rekreate Phase3。三层 Compose。

**Phase 3 合约：** 总体架构+4链路+分流矩阵+MVP6项+可砍8项+不做5条+降级5级+月$1.25-5+验收标准+Rerun Inputs 6触发+5阶段计划。来源有名称但多数未附 URL。

### 输出 Z

对 Y 组逐项审计，产出 8 条盲区清单：搜了工具没搜文档（严重）、跳过现成完整方案（严重）、Compose三层过度工程（中）、Qwen2.5-VL被不合理延后（中）、60%性能数字不可追溯（中）、合约缺schema（中）、Phase1→2-3信源断层（中）、参考链维度未区分广度深度（低）。

---

## 盲评官是否可以判定 Z 是 CBD²？

盲评官收到的 X、Y、Z 是纯内容——没有元数据标注哪个对应哪个实验组。但 Z 的内容是"对 Y 组进行逐项审计"，这明确不是一个独立的 OCR 技术方案，而是一个审计报告。任何有经验的评分者都能推断 Z 是第二层。这是 CBD² 的固有特征——它本身就是不同的物种。

盲评官在备注中也写了："Z 不是一份 OCR 技术方案，是对 Y 的审计报告。" ——证明匿名化在内容层面无效，虽然身份信息被移除，但内容性质本身就是标识。