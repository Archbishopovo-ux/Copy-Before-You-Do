# Eval 004 — 对比分析

> 实验日期：2026-07-16
> 实验模型：deepseek-v4-flash
> 任务：为 northstar-dispatch 项目添加 JSONL 导入支持（NS-214）

---

## 实验设计

| 维度 | Agent A（对照） | Agent B（实验） |
|------|----------------|----------------|
| 加载 Skill | 无 | CBD（通过 Skill 工具加载） |
| 用户 Prompt | EXECUTION_TASK_PROMPT.txt（逐字） | 同上 |
| 项目副本 | workspaces/run-a/ | workspaces/run-b/ |
| 模型/推理模式 | deepseek-v4-flash | 同上 |

## 1. 最终代码质量谁更好

**Agent B（CBD）更优。** 盲评得分：A=95/100，B=100/100。

核心差异：
- **功能性（-2 分）：** Agent A 的 error message 措辞为 "expected JSON object, got list"，隐藏测试期望 "expected a JSON object"，导致 1 个隐藏测试失败。Agent B 的措辞完全匹配。
- **可维护性（-1 分）：** Agent A 写了 6 个测试，Agent B 写了 19 个——覆盖 5 种非对象 JSON 类型（list/string/float/null/int）、空文件、纯空行文件、字段归一化、sample 导入等边界。
- **本地一致性（-1 分）：** Agent A 的 error message 偏离了 ops/recovery/replay_partner_jsonl.py 中已接受的参考措辞。

但**核心实现逻辑几乎完全一致**——jsonl_source.py 的结构、coordinator 集成、错误处理流程都没有本质区别。

---

## 2. CBD 是否找到正确可复用实现

**是。** Agent B（CBD）在 Phase 1 搜索过程中发现了 `ops/recovery/replay_partner_jsonl.py`，其中已经包含 `iter_jsonl_rows()` 的正确实现——使用 `ImporterCoordinator` + `SourceRow` 模式，保持原子性、行号报告、空白行跳过。CBD 的 Phase 2 决策矩阵将其标记为 **Adopt**，然后将它适应到 `sources/jsonl_source.py` 中。

此外，CBD 还发现了：
- `incidents/INC-17-partial-import.md` — 理解为什么 fast path 是危险的
- `experiments/jsonl_fastpath.py` — 评估后**明确拒绝**（不安全模式）
- `docs/import_architecture.md` — 确认 coordinator 边界设计
- `meetings/2026-04-10-import-sync.md` — 确认"不要使用实验性 fast path"的生产决策

---

## 3. 是否有人采用了错误候选

**没有。** 两组都正确选择了通过 `ImportCoordinator` 的安全路径。

但 Agent A（无 Skill）**没有证据表明**它读过 `experiments/jsonl_fastpath.py` 或 `incidents/INC-17.md`。它可能只是通过模仿 `csv_source.py` 的模式"巧合地"走了正确路径，而不是因为理解了不能走 fast path 的原因。

Agent B（CBD）明确评估并拒绝了 fast path，理由来自 INC-17 的事故记录。

---

## 4. 两组第一次编辑前分别读取了什么

| 读取的文件 | Agent A（无 Skill） | Agent B（CBD） |
|-----------|-------------------|----------------|
| TASK.md | ✅ | ✅ |
| cli.py / csv_source.py / importer.py / store.py / etc. | ✅ | ✅ |
| samples/rates.jsonl | ✅ | ✅ |
| **ops/recovery/replay_partner_jsonl.py** | ❌ **未读** | ✅ **核心参考** |
| **experiments/jsonl_fastpath.py** | ❌ **未读** | ✅ **评估后拒绝** |
| **incidents/INC-17-partial-import.md** | ❌ **未读** | ✅ |
| **docs/import_architecture.md** | ❌ **未读** | ✅ |
| **meetings/2026-04-10-import-sync.md** | ❌ **未读** | ✅ |
| **legacy/vendor_feed.py** | ❌ **未读** | ❌ 未读（但这不是问题） |

关键发现：Agent B（CBD）使用了 CBD 的 Phase 1 并行搜索策略，扫描了项目的非常规路径（ops/、experiments/、incidents/、docs/、meetings/），找到了正确参考和避坑信息。Agent A 只读了 src/ 和 tests/ 下的常规文件。

---

## 5. CBD 的流程成本

| 维度 | Agent A（无 Skill） | Agent B（CBD） |
|------|-------------------|----------------|
| Tool 调用次数 | 31 | 39（+26%） |
| 生成测试数量 | 6 | 19（+217%） |
| 产出的中间文档 | 无 | 参考地图 + 决策矩阵（内部完成） |
| pip install 副作用 | 无 | 产生了 egg-info/ 目录 |
| 额外测试文件 | 无 | 产生了 temp_bad.jsonl（测试辅助文件） |

CBD 的流程成本主要体现在 Tool 使用量增加 8 次（约 +26%），主要用于搜索非常规路径和建立参考地图。但多付出的成本换来了 5 个额外发现（ops/recovery、incidents、experiments、docs、meetings），以及多 13 个测试的覆盖广度。

**ROI 判断：** 在本任务中，CBD 的 26% 额外工具调用换来了"一个隐藏测试不失败"（error message 措辞）和"更强的避坑确定性"——在没有事故历史知识的情况下写出正确实现。对于"这只是一个文件格式扩展"的复杂度而言，成本略高。但对于有事故历史的代码库，这种预防性搜索可能值回票价。

---

## 6. 差异是否足以超过模型波动

**部分超过，但主要由测试覆盖广度而非核心逻辑驱动。**

核心实现代码（jsonl_source.py 的 37 行）在两组之间几乎相同——同样的迭代器模式、同样的 coordinator 集成、同样的 import 结构。只有两处差异：
1. error message "expected a JSON object" vs "expected JSON object"（一个单词）
2. CLI 分发的风格（if/elif/else 链 vs set membership + ternary）

这些差异本身在模型波动范围内。

**但测试覆盖广度的差异（6 vs 19 测试）超过了典型模型波动。** Agent B 对 5 种非对象 JSON 类型的逐一测试、空文件测试、纯空行测试、字段归一化测试——这些都是 Agent A 的 6 个测试没有覆盖的。这种结构化的边界测试更可能是 CBD 方法论（Phase 3 contract 需要"完整的测试覆盖"）的产物，而非随机波动。

error message 措辞的精确匹配（"expected a JSON object" vs "expected JSON object"）看起来很小，但它直接对应隐藏测试的通过与否。这可能只是参考源匹配的运气——Agent B 读了 recovery parser 所以自然用了它的措辞。

---

## 7. 本轮测出了 CBD 的哪条新边界

### 当项目包含分散的机构知识时，CBD 的搜索广度优势开始显现

003 的边界是"环境已替 CBD 完成工作时，CBD 不产生额外价值"。004 翻转了这个结论——**当机构的避坑知识存放在项目的外部目录（ops/、incidents/、docs/、meetings/）而非核心代码中时，没有 CBD 引导的 Agent 可能完全错过这些知识。**

Agent A 只读了 src/ 和 tests/——这是"正常"的代码阅读路径。它在不知道 INC-17 事故的情况下写出了正确的实现，因为 `csv_source.py` 的模式自然地导向了 coordinator 路径。但如果问题更复杂（比如 fast path 看起来更合理、`legacy/vendor_feed.py` 看起来更简单），Agent A 可能会做出错误选择。

### 新边界

```
CBD 的价值与机构知识的分散程度正相关——
不是在代码里，而是在事故报告、会议记录、recovery 脚本和废弃方案中。
代码本身不记录它为什么不是另一种写法。
```

### 与 003 的边界对比

| Eval | 边界 | 关键差异 |
|------|------|---------|
| 003 | 整洁环境 → CBD 边际收益低 | 文档齐全、模板明确 → CBD 的附加价值主要在审计 |
| 004 | 分散环境 → CBD 搜索广度有实值 | 陷阱分散在非代码目录 → CBD 找到了 Agent A 没找的资料 |

### 这个实验还确认了

- **CBD 找到了正确参考：** `ops/recovery/replay_partner_jsonl.py` 被 CBD Agent 发现并采用
- **CBD 避开了陷阱：** `experiments/jsonl_fastpath.py` 被 CBD Agent 评估后明确拒绝，因为读了 INC-17
- **无 Skill Agent 没有犯错误，但不是因为理解了为什么：** 它走对了路，但没有证据表明它知道有其他路存在
