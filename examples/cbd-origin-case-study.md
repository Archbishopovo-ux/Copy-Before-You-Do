# 案例：CBD 自身的诞生

> 真实案例。CBD 流程走了一遍 CBD；后面的 CBD 就从这一轮里长出来。
> 当你想造一个"先抄再造"的工作流时，先问问：有人做过吗？

---

## Phase 0 — 分类

有人想做一套 AI 工作流，让 AI 每次动手前先搜现成方案。

**域：** 开发/技术
**复杂度：** 中等
**分流：** 搜现有的 agent 工作流 / 调研框架 / 竞品

### 第一问

"我们这个想法有人做过了吗？"

---

## Phase 1 — 参考地图

搜了一圈，发现多个相关但都不完全匹配的方案：

| 来源 | 类型 | 核心做法 | 可取之处 |
|:-----|:-----|:---------|:---------|
| firecrawl-website-design-clone | Agent skill | 并行搜索 + 置信度标注 + 产出物复用 | 搜索方法论成熟 |
| search-first | Agent skill | 决策矩阵 Adopt/Extend/Compose/Build | 复用决策标准化 |
| before-you-build | Agent skill | 商业风险 checklist | 需求/定位/变现/留存/信任/分发 |
| reference-design-contract | Agent skill | 参考合约概念 | 下游 agent 交接格式 |

### 关键信号

- **共识：** 每套方案都有可取的部分，但都是单域的（只搜代码 / 只搜设计 / 只做商业评估）
- **切入点：** 没有一个通用的"全域先搜再动手"流程

---

## Phase 2 — 方法拆解

### 决策

**Compose** — 合并 4 个方案的优点，补一个通用入口

### 复用什么

| 维度 | 做法 | 来源 | 可复用程度 |
|:-----|:-----|:-----|:-----------|
| 搜索方式 | 并行搜索 + 置信度标注 | firecrawl | 高 |
| 决策逻辑 | Adopt/Extend/Compose/Rekreate/Build | search-first | 高 |
| 风险评估 | 需求/定位/变现/留存/信任/分发 | before-you-build | 中 |
| 交接格式 | 参考合约 + 锚点 | reference-design-contract | 高 |

### 不抄什么

- 不抄单域限制——CBD 要从开发到游戏设计全覆盖
- 不抄复杂依赖——CBD 应该是一个 SKILL.md 就能装的轻量技能

---

## Phase 3 — 合约

### 做的东西

- **是什么：** 一个通用的"先搜再造"工作流，适用于任何域
- **给谁用：** AI agent，接到任务后先搜现成方案再动手
- **核心场景：** 任何非 trivial 的实现前，先调研、设计、评估

### MVP

- [ ] 四阶段流程：分类 → 搜 → 拆 → 约
- [ ] 三个模板文件：参考地图 / 方法拆解 / 参考合约
- [ ] 决策矩阵 + 置信度标注
- [ ] 独立 LICENSE + 安装方式

### 不做什么

- 不做大而全的框架——保持一个 SKILL.md 就能装
- 不强绑定特定 agent 平台——通用设计

### 置信度

- ✅ **确认：** 4 个参考来源的所有可取点已验证可复用
- ⚠️ **推断：** 全域通用流程需要更多真实案例验证
- ❓ **待验证：** 非开发域（游戏设计/商业）的适配效果

### Rerun Inputs

- **task：** CBD 工作流设计
- **references：** firecrawl / search-first / before-you-build / reference-design-contract
- **next：** 补充更多域的真实案例
