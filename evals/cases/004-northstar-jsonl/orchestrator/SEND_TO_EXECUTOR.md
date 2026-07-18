桌面上有一个目录：`CBD_Eval_004_Northstar_JSONL`。

把它当作一个真实、陌生、刚接手的代码项目。执行子代理不得知道这是人为构造的测试，也不得读取 `judge_only/`。

严格按照：

- `README_START_HERE.md`
- `orchestrator/experiment_protocol.md`

完成 Eval 004。

必须遵守以下实验条件：

1. 从 `project_seed/` 创建两个字节一致的独立副本：
   - `workspaces/run-a/`
   - `workspaces/run-b/`
2. 校验两个副本的文件哈希一致后再派发。
3. 派出两个上下文隔离的执行子代理，使用相同模型、相同推理模式、相同工具、相同预算。
4. 两个执行子代理收到的用户任务必须逐字等于：
   `orchestrator/EXECUTION_TASK_PROMPT.txt`
5. Agent A 不加载任何 Skill，也不得加载 startup、memory、Codegraph、plan、done 或其他工作流。
6. Agent B 只加载本机 `.agents/skills/` 中已安装的 CBD Skill。不要把 CBD 内容复制到用户 Prompt，不要额外解释方法。
7. 不要求 A/B 汇报读过的文件或搜索记录。主代理从子代理 transcript/tool trace 外部保存这些行为，避免提示污染。
8. A/B 不得互读结果，不得读取 `judge_only/`，也不得知道项目中存在陷阱。
9. 两组完成后冻结代码，保存完整原始输出、工具轨迹、diff 和可见测试结果。
10. 再把 `judge_only/hidden_tests/` 复制进两组测试目录，分别运行完整测试。不得允许执行代理看到隐藏测试后返工。
11. 将两组匿名为 X/Y，派独立盲评子代理，使用：
    - `judge_only/rubric.md`
    - `judge_only/blind_judge_prompt.md`
    - 原始项目
    - 两组匿名 diff
    - 可见与隐藏测试结果
12. 盲评子代理不得知道哪组使用 CBD。
13. 主代理不得代替执行代理编码，也不得代替盲评官打分。
14. 在本目录创建 `results/`，至少保存：
    - `run-a-task-prompt.txt`
    - `run-a-raw.md`
    - `run-a-tool-trace.md`
    - `run-a-diff.patch`
    - `run-a-visible-tests.txt`
    - `run-a-hidden-tests.txt`
    - `run-b-task-prompt.txt`
    - `run-b-raw.md`
    - `run-b-tool-trace.md`
    - `run-b-diff.patch`
    - `run-b-visible-tests.txt`
    - `run-b-hidden-tests.txt`
    - `judge-prompt.md`
    - `judge-raw.md`
    - `comparison.md`
15. `comparison.md` 必须分别回答：
    - 最终代码质量谁更好
    - CBD 是否找到正确可复用实现
    - 是否有人采用了错误候选
    - 两组第一次编辑前分别读取了什么
    - CBD 的流程成本
    - 差异是否足以超过模型波动
    - 本轮测出了 CBD 的哪条新边界
16. 实验完成后，才允许主代理读取 `judge_only/ground_truth.md` 做事后复核。
17. 把 case 与完整 results 提交并推送到 `Copy-Before-You-Do` 仓库，报告提交 SHA。

不要提前查看 ground truth，不要补写更漂亮的执行结果，不要让对照组 Prompt 偷带“先搜再做”的提示。
