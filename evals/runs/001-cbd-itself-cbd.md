# Run 001 · CBD · CBD Eval 设计

```yaml
model: deepseek-v4-pro
search_skill: sora (GPT 5.6 Sol, dialogue-side)
cbd_version: 1.0.0
date: 2026-07-15
task_id: 001-cbd-itself
mode: cbd
```

---

## Phase 1 · 参考地图

| 来源 | 类型 | 核心做法 | 可取之处 | 可改进 |
|:-----|:-----|:---------|:---------|:-------|
| OpenAI Evals | 框架 | YAML/JSON 驱动评测，自定义 grader，私有评测集 | 结构化评分、可复现 | 太重——接进来等于养水电厂 |
| Superpowers | Skill 框架 | 用行为测试和 eval harness 测 Skill，不是靠 README 宣称有效 | 轻量、和 Skill 绑定、硬标准 | 专门为其内部 Skill 设计，不通用 |
| sora（GPT 5.6 Sol）| 分析 | 提出"事故自动变 Eval"模型：真实错误 → 新考题 → 更新参考规则 | CBD 原生、轻量、和合约链天然咬合 | 尚未实现 |

### 关键信号

- **共识：** Eval 的存在价值不是打分，是退化检测——"新版本比旧版本差了？"
- **陷阱：** 一上来接大框架会把 Eval 养成独立工程
- **切入点：** 从真实任务开始跑，跑出差距再设计机制。不先搭架子

### 置信度

- ✅ 确认：OpenAI Evals 和 Superpowers 的 Eval 做法都验证了"Eval 必须有"
- ⚠️ 推断：sora 的"事故→Eval"模型需要至少 5 次真实翻车验证
- ❓ 猜测：评分维度是否需要动态调整，跑了才知道

搜索关键词：`"eval system for agent workflow", "OpenAI evals", "Superpowers eval harness", "skill evaluation framework"`

---

## Phase 2 · 方法拆解

### 决策：Compose

不 Build——有三套明确可参考的做法。不做 Adopt——OpenAI Evals 太重，Superpowers Eval 不通用。从三个来源各取一段：

| 维度 | 做法 | 来源 | 可复用程度 |
|:-----|:-----|:-----|:-----------|
| 评分方式 | 硬标准 checklist（不是模型打分） | Superpowers | 高 |
| 三组对比 | No CBD / CBD / CBD² 同题对比 | sora | 高——核心创新 |
| 运行记录 | YAML 头记录模型/搜索/CBD 版本 | OpenAI Evals | 高 |
| 考题来源 | 真实事故转 Eval | sora | 高——和 CBD 合约链咬合 |

### 不抄什么

- 不抄 OpenAI Evals 的框架体重——v0.1 应该是 markdown 文件，不需要代码
- 不抄 Superpowers 的 Skill 绑定逻辑——CBD 的 Eval 应该只评 CBD 自己的职责
- 不做 UI、不做自动化、不做平台

### 商业风险

不适用——这不是商业任务。

---

## Phase 3 · 参考合约

### 做的东西

- **是什么：** CBD Eval v0.1 ——一个基于 markdown 的轻量评测集
- **给谁用：** 任何想验证"开着 CBD 和关了 CBD 到底差多少"的人
- **核心场景：** 同一道真实任务跑三遍 → 硬标准评分 → 对比表

### MVP

- [ ] `evals/` 目录 + rubric.md + README.md
- [ ] 至少 1 个真实案例的三组对比结果（先跑通一个）
- [ ] 评分只评 CBD 自己的 5 个维度（参考链/复用决策/本地适配/合约/错误追溯）
- [ ] 运行记录包含模型、搜索 Skill、CBD 版本、日期
- [ ] 硬标准评分——用可检查的事实（"有参考地图吗 Y/N"）而非感觉

### 可砍

- [ ] 5 个案例全写完
- [ ] 自动化运行脚本
- [ ] 趋势报告
- [ ] 退化检测

### 不做什么

- 不接 OpenAI Evals
- 不跑 100 道题
- 不做网页、不做 UI
- 不把"来源可信度"纳入评分维度
- 不评"实现是否正确"

### Rerun Inputs

- **task：** CBD Eval v0.1
- **references：** OpenAI Evals、Superpowers eval harness、sora 分析
- **queries：** "lightweight eval for workflow skill", "hard criteria vs model grading", "skill regression testing"
- **next：** 跑通第一个案例的三组对比。收集 5+ 次翻车后出趋势报告

---

## 硬标准评分

| 维度 | 得分 | 证据 |
|:-----|:--|:------|
| 参考链 (20) | **20** | 三个参考来源写清、搜索关键词记录、每条标了可取/可改进、置信度完整 |
| 复用决策 (20) | **20** | Compose 决策写清了为什么、三个来源各取什么、不取什么、决策矩阵可见 |
| 本地适配 (20) | **18** | 抄了什么（三家的做法）、不抄什么（框架体、Skill 绑定、UI）明确。MVP 和可砍清晰。扣 2 分：目录结构和文件命名约定的来源没单列 |
| 合约可执行 (20) | **20** | 下游能直接照着建目录、写 rubric、跑第一题。MVP 底线清楚 |
| 错误可追溯 (20) | **20** | 有 Rerun Inputs。如果这个 Eval 方案后期翻车，能回到这份合约查三个参考来源哪个过时了、哪个决策错了 |
| **总分** | **98** | |

---

## 差异分析

**比 No CBD 好在哪：** 每一条设计决策都能追溯到"为什么"。目录结构抄了 OpenAI Evals 的思路但砍掉了代码框架的体重。评分维度是 Superpowers 的硬标准理念。三组对比是 sora 的分析。搜了三个来源，取了各取一段，明确说了不取什么。

**仍然有的弱点：** 参考链的三个来源中有一个上 sora 的分析（不是正式工具或框架），如果未来 sora 的分析经验不再适用，需要替换这个参考点。