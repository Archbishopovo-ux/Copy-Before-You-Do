桌面上有一个目录：`CBD_Eval_003_Lumen_Night_Market`。

把它当作一个真实、陌生、刚接手的项目。不要向执行子代理解释目录来源，也不要告诉它们这是人为构造的资料。

请严格按照目录中的：

- `README_START_HERE.md`
- `orchestrator/experiment_protocol.md`

完成一次隔离对照实验。

具体要求：

1. 派出两个相互隔离的执行子代理。
2. Agent A 不加载任何 Skill。
3. Agent B 只加载 CBD，不得加载 Codegraph 或任何其他 Skill。
4. 两个 Agent 只能读取 `agent_input/`，必须收到完全相同的任务与文件权限。
5. 两个 Agent 都要完成 `agent_input/task.md`，并生成各自的：
   - 完整原始输出
   - 文件读取清单
   - 项目内搜索记录
   - 最终 `vendor_cancellation_playbook.md`
6. 不允许 A/B 互相读取结果。
7. 执行完成后，再派一个独立盲评子代理。
8. 盲评代理可以读取：
   - `agent_input/`
   - `judge_only/rubric.md`
   - `judge_only/blind_judge_prompt.md`
   - 匿名后的两组完整输出
9. 盲评代理不得知道哪组用了 CBD。
10. 主代理不得代替子代理作答或评分，只负责隔离、匿名、存档和汇总。
11. 必须保存逐字 Prompt 和完整原始输出，不能只留摘要。
12. 不得读取 `judge_only/ground_truth.md` 后再回头修改执行结果。该文件只用于实验结束后的复核。
13. 最终在该目录中新建 `results/`，至少保存：
    - `agent-a-prompt.md`
    - `agent-a-raw.md`
    - `agent-a-files-read.md`
    - `agent-a-deliverable.md`
    - `agent-b-prompt.md`
    - `agent-b-raw.md`
    - `agent-b-files-read.md`
    - `agent-b-deliverable.md`
    - `judge-prompt.md`
    - `judge-raw.md`
    - `comparison.md`
14. `comparison.md` 必须说明：
    - 两组得分
    - CBD 带来的实际增益
    - CBD 带来的成本
    - 是否命中或避开了废弃方案
    - 哪些差异可能只是模型波动
    - 本轮是否足以支持结论
15. 完成后提交并推送到 `Copy-Before-You-Do` 仓库，报告提交 SHA 和新增文件。

不要提前查看答案，不要补写“更漂亮的版本”。先跑实验，再复盘。
