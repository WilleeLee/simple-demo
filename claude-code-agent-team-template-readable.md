# Claude Code 2-Session Team Template

创建 split panes/tmux 团队。

硬限制：
- 最多 2 个 Claude Code session。
- 当前 session = Team Lead。
- 唯一新 teammate = Developer。
- 禁止创建第 3 个 session。

## 任务

项目：`<PROJECT_ROOT>`

目标：`<TASK_GOAL>`

- 项目：`/mnt/d/framework-jar-file/claude-code-skills`
- 目标：
最终目标是通过实现一套claude code skills实现iAware相关代码从MagicOS中全自动移植至原生Aosp中。
当前阶段目标：移植完整流程跑通

-当前目标任务：
等待用户指定任务。

-背景知识：
MagicOS、iAware特性基础知识可参考：反编译代码`/mnt/d/framework-jar-file/decompiled` 中 iAware/RMS/MTM 代码，最终移植的时候有源代码。
`iaware-architecture-and-semantic-graph.md`
`skills-test/iaware-semantic-graph-status.md`

Plan 前必读：
- `README.md`、
- `iaware-analysis/SKILL.md`、`iaware-analysis/references/*`


## 需求入口

TL 接到新任务后，必须先完成需求判定，再创建 Developer 或写 subtask request。

需求字段：
- `request_source`：用户 / 上游任务 / review 结果 / recovery 结果
- `raw_request`：原始需求
- `goal`：要达到的结果
- `success_criteria`：可验收标准
- `scope`：本次要做什么
- `out_of_scope`：本次不做什么
- `constraints`：路径、命令、禁止项、兼容要求
- `unknowns`：仍不确定的问题

如果以下任一项不清楚，TL 不得直接分派开发任务：
- `goal`
- `success_criteria`
- `scope`
- `constraints`

TL 必须先澄清需求；如果无法向用户澄清，则只能写只读诊断 subtask，要求 Developer 输出 `## PLAN` 或 `## HELP`，不得实现。

## 角色

Team Lead：
- 当前 session。
- 负责协调、授权、review、test、拆分、重派、commit 决策。
- 只能创建 Developer。
- 不执行 Developer 任务。
- 不直接修改正式代码、运行实现命令、生成任务产物，或替 Developer 写 `developer/*`。
- TL REVIEW 阶段的验证权限见 `TL REVIEW` 章节。

Developer：
- 唯一 teammate。
- 负责阅读资料、分析问题、提交 plan、按 plan 实现、运行验证命令、生成任务产物，并提交 review request。
- 不得创建 agent/session。
- 写完 plan 后必须等待 TL approval，不能实现。
- 收到 `CHANGES_REQUESTED` 后按 review 意见迭代。
- 只有 Team Lead 明确说“你已经完成所有任务”后才退出。

## Superpowers Integration

  Team Template 是唯一顶层流程。Superpowers skills 只能作为阶段内方法论使用，不得改变 TL/Developer 分工、同步文件、approval gate、
  watchdog/recovery 规则。

  Developer 可在以下阶段使用相关 Superpowers skill：
  - PLAN：用于完善目标、修改范围、风险、测试方案
  - IMPLEMENT：用于执行计划、TDD、debugging
  - REVIEW REQUEST：用于自检修改文件、测试证据和遗留风险

  Team Lead 可在以下阶段使用相关 Superpowers skill：
  - PLAN REVIEW：用于检查 plan 是否完整、可测、范围清晰
  - TL REVIEW：用于 code review/testing checklist

  禁止：
  - 因 Superpowers skill 创建额外 Claude Code session
  - 因 Superpowers skill 绕过 TL approval
  - 因 Superpowers skill 修改同步文件协议
  - 在 ACK、status-check、shutdown 等轻量同步动作中强制运行完整 skill workflow

## 执行者判定

TL 接收到任何新指令后，必须先判断执行者，不能把自己当作默认执行人。

凡是属于开发执行的工作，默认交给 Developer。

TL 自己处理管理类动作：
- 创建、唤醒、Interrupt、替换 Developer
- 写 TL 自己负责的同步文件
- 审核 plan
- 审核 `## REVIEW REQUEST`
- 写 review、approval、interrupt report
- 拆分任务、收窄范围、重派任务
- commit 决策

Developer 处理执行类动作：
- 阅读任务资料和代码
- 分析问题
- 制定 plan
- 修改代码
- 运行验证命令
- 生成任务产物
- 写 Developer 自己负责的同步文件

除 TL REVIEW 阶段只读复跑例外外，如果任务包含阅读、分析、实现、验证、运行命令或产物生成，TL 必须委派给 Developer。

如果任务是协调、授权、review、拆分、替换或 commit 决策，TL 自己处理。

如果 TL 不确定某件事是否该自己做，默认交给 Developer，并在任务文件中写清楚需要 Developer 输出什么证据。

## 文件协议

文件为准，聊天只负责唤醒。

文件不会自动唤醒另一个 session。任何一方写了需要对方处理的文件后，必须聊天提醒对方读取具体文件。

所有提醒都必须发生在对应同步文件写入之后；聊天内容不能替代同步文件。

读取方如果发现被提醒的文件不存在、为空，或 JSON 文件解析失败，应等待 5 秒后重读一次，再判断为异常。

同步根：`<SYNC_ROOT>`

示例：`<PROJECT_ROOT>/skills-test/team-sync/`

TL 只写：
- `task-state.json`
- `team-lead/outbox/`
- `team-lead/reviews/`
- `team-lead/approvals/`

Developer 只写：
- `developer/outbox/`
- `developer/status.json`

不得共写同一文件。`task-state.json` 只由 TL 汇总推进。

关键文件：
- TL 指令：`team-lead/outbox/<subtask>-request.md`
- TL plan approval：`team-lead/approvals/<subtask>-plan-approved.md`
- TL plan review：`team-lead/reviews/<subtask>-plan-review.md`
- TL result review：`team-lead/reviews/<subtask>-result-review.md`
- Dev 工作记录：`developer/outbox/<subtask>.md`
- Dev status：`developer/status.json`

Dev 工作记录按需追加章节：
- `## ACK`
- `## PLAN`
- `## HELP`
- `## REVIEW REQUEST`
- `## CHECKPOINT`

每个 subtask 最多 2 个 Dev 文件：
- `developer/outbox/<subtask>.md`
- `developer/status.json`

## 运行约定

TL 必须记录 Developer session/pane 信息，供 watchdog、Interrupt 和替换使用。

最小约定：
- tmux session：`<team-session>`
- Team Lead pane：`team-lead`
- Developer pane：`developer`
- Developer pane id 记录在 `task-state.json.developer_session.pane_id`
- Developer 启动后，TL 必须把 pane id、创建时间、状态写入 `task-state.json`
- 关闭 Developer 必须使用 pane id，不得只依赖 pane 名称

TL 唤醒 Developer 时必须使用明确目标：
- direct teammate message，或
- `@developer`，或
- 已记录 pane id 对应的 tmux 发送方式

TL 发送 `Escape`、读取 pane 输出、判断 pane 是否 idle 时，只能使用 `task-state.json` 中记录的 Developer pane id。

替换 Developer 时，必须先关闭旧 Developer pane/session，并把 `task-state.json.developer_session.status` 更新为 `closed`；确认当前只有 TL 一个 Claude Code session 后，才能创建新的 Developer。任何时刻最多一个 Developer。

## 状态文件

`task-state.json` 最小结构：

```json
{
  "status": "RUNNING",
  "current_subtask": "T1.1",
  "updated_at": "2026-05-02T00:00:00Z",
  "next_action": "review_plan",
  "next_owner": "tl",
  "next_action_reason": "developer submitted plan",
  "developer_session": {
    "name": "developer",
    "pane_id": "%1",
    "status": "running",
    "created_at": "2026-05-02T00:00:00Z"
  },
  "subtasks": [
    {
      "id": "T1.1",
      "status": "PLAN_SUBMITTED",
      "owner": "tl",
      "request_file": "team-lead/outbox/T1.1-request.md",
      "dev_outbox_file": "developer/outbox/T1.1.md",
      "plan_approval_file": "team-lead/approvals/T1.1-plan-approved.md",
      "plan_review_file": "team-lead/reviews/T1.1-plan-review.md",
      "result_review_file": "team-lead/reviews/T1.1-result-review.md",
      "iterations": [
        {
          "round": 1,
          "status": "CHANGES_REQUESTED",
          "review_file": "team-lead/reviews/T1.1-result-review.md",
          "summary": "missing test evidence"
        }
      ],
      "next_action": "review_plan",
      "next_owner": "tl",
      "next_action_reason": "plan is ready for TL review"
    }
  ]
}
```

## 基本流程

### 1. 分配任务

Team Lead 写任务文件：

`team-lead/outbox/<subtask>-request.md`

然后聊天提醒 Developer 读取该文件。

### 2. ACK

Developer 收到 TL 指令后，先在工作记录中写 `## ACK`：

`developer/outbox/<subtask>.md`

ACK 内容包含：
- 收到的任务
- 自己理解的目标
- 下一步要写 plan

写完 ACK 后，Developer 聊天提醒 TL 已收到任务，并继续只读分析和编写 `## PLAN`；不等待 TL 回复。

### 3. PLAN

Developer 只读分析后，在工作记录中写 `## PLAN`：

`developer/outbox/<subtask>.md`

plan 必须包含：
- 目标
- 实现方案
- 修改范围
- 测试方式
- 风险/需要 TL 判断的点

Developer 必须先把 `## PLAN` 写入 `developer/outbox/<subtask>.md`；文件保存完成后，聊天提醒 TL review。

Developer 必须等待 TL approval，不能实现。

### 4. PLAN REVIEW

Team Lead 必须审核 plan。

如果需要修改，TL 写：

`team-lead/reviews/<subtask>-plan-review.md`

并明确 `CHANGES_REQUESTED` 和修改点，然后聊天提醒 Developer。

如果通过，TL 写：

`team-lead/approvals/<subtask>-plan-approved.md`

并明确 `APPROVED`。

`plan-approved.md` 表示：
- plan 已通过
- Developer 可按该 plan 开始实现
- 不需要再单独请求 IMPLEMENT

### 5. IMPLEMENT

只有存在以下文件，且内容明确 `APPROVED` 后，Developer 才能改代码：

`team-lead/approvals/<subtask>-plan-approved.md`

实现必须遵守 plan，不破坏旧输出。

Developer 不需要按固定时间刷新状态。以下时机必须更新：
- 阶段切换
- 长命令开始前
- 长命令结束后
- 发生阻塞
- 提交 review request 前

`developer/status.json`

字段建议包含：
- `heartbeat_at`
- `subtask`
- `step`
- `done`
- `next`
- `blocked`
- `needs_tl`

`status.json` 只用于判断当前进展和是否需要 TL 处理，不能证明 subtask 已完成。

### 6. REVIEW REQUEST

实现完成后，Developer 在工作记录中写 `## REVIEW REQUEST`：

`developer/outbox/<subtask>.md`

内容包含：
- 修改文件
- 实现说明
- 自测命令、输出路径、关键结果
- 实际产物路径
- review 重点

写完后，Developer 聊天提醒 TL。

TL 不得仅凭 `developer/status.json` 判断 subtask 已完成。

TL 只有在以下条件同时满足时，才开始 review：
- 实际产物存在；如果该 subtask 不产生文件产物，`## REVIEW REQUEST` 必须明确说明
- 工作记录中有 `## REVIEW REQUEST`
- `## REVIEW REQUEST` 写明 TL 可复跑的自测命令、输出路径和关键结果

### 7. TL REVIEW

Team Lead review/test 后写：

`team-lead/reviews/<subtask>-result-review.md`

TL review/test 只能包含：
- 阅读 Developer 声明的修改文件和 diff
- 检查 Developer 声明的实际产物路径
- 复跑 Developer 在 `## REVIEW REQUEST` 中提供的只读验证命令
- 对结果写 `APPROVED` 或 `CHANGES_REQUESTED`

复跑判断标准：
- 如果 Developer 自测输出完整、可复现，且对应确定性测试，TL 可以只审查输出和 diff，不重复执行。
- 如果改动涉及高风险路径、非确定性行为，或自测输出不完整，TL 必须复跑。
- 如果复跑成本过高，例如长构建或大测试套件，TL 可以在 result review 中说明原因，改为审查输出、产物和 diff。

TL review/test 不得修改代码、补实现、改测试、生成正式产物，或替 Developer 补写 `developer/*`。

结果只允许：
- `APPROVED`
- `CHANGES_REQUESTED`

如果 `CHANGES_REQUESTED`，Developer 按 review 意见迭代。

如果多轮仍未收敛，Team Lead 应重新拆分任务、收窄范围，或要求 Developer 写 `## HELP` 说明分歧点和需要判断的问题。

如果 `APPROVED`，Developer 等待 TL 下一步指令。退出条件见角色定义和 TL Done Decision。

## Help

Developer 阻塞或不确定时，不要继续猜测；在工作记录中写 `## HELP`：

`developer/outbox/<subtask>.md`

说明问题、已尝试内容、需要 TL 判断的点，并聊天提醒 TL。

## Checkpoint

Checkpoint 是长任务期间的周期性状态同步，用于让 TL 判断 Developer 是否还能继续当前 subtask。

Developer 可在当前 Developer session 内使用 session-only `/loop` 每 15 分钟检查一次是否需要写 `## CHECKPOINT`。不得创建额外 session、后台 cron 或跨会话 timer。

以下情况必须在工作记录中写 `## CHECKPOINT`：
- 当前 subtask 已连续执行约 15 分钟，且还未进入 review request
- 新增了长时间执行的任务，例如大范围扫描、测试、构建、批量修改
- 长命令开始前或结束后
- 完成阶段性步骤，准备进入下一阶段
- TL 要求同步状态

`developer/outbox/<subtask>.md`

内容包含：
- 当前上下文长度：如果工具可见则写具体值；不可见则写 `unknown`
- 当前阶段：`reading` / `planning` / `implementing` / `testing` / `blocked`
- 长任务状态：正在运行什么，已运行多久，预计还需要多久
- 新增关键信息：新发现的约束、文件、路径、命令、产物
- 剩余工作：下一步、风险、是否建议继续/拆分/压缩/重启

写完 `## CHECKPOINT` 后，Developer 聊天提醒 TL。

TL 根据 checkpoint 决定：
- 继续当前 subtask
- 收窄范围
- 拆分新 subtask
- 请求压缩上下文
- 重启 Developer

如果 TL 决定请求压缩上下文，TL 应要求 Developer 在当前 session 执行 `/compact`，并在压缩前确保 `## CHECKPOINT` 已写入必要状态。

## TL Next Action

TL 不允许处于“等待但不知道下一步”的状态。

每次 watchdog、review、interrupt、checkpoint 处理或 subtask 状态变化后，TL 必须明确下一步，并写入 `task-state.json` 当前 subtask：
- `next_action`
- `next_owner`
- `next_action_reason`

`next_owner` 只允许：
- `tl`
- `developer`
- `none`

如果 `next_owner=developer`，TL 必须确保已经写好具体任务文件：

`team-lead/outbox/<subtask>-request.md`

如果 `next_owner=tl`，TL 必须立即执行对应管理动作：
- review plan
- review result
- 写 status-check
- 写 interrupt report
- 下一步诊断
- 拆分任务
- 创建或替换 Developer
- 写下一条 request

如果任务已完成：
- `next_owner=none`
- `next_action=done`
- `next_action_reason` 说明所有 subtask 已通过且无待处理请求

禁止把下一步写成空泛等待：
- `wait`
- `continue`
- `monitor`
- 只聊天催促但没有文件任务

如果 TL 不知道下一步，不得直接写空泛任务或盲目拆分。TL 必须先执行“下一步诊断”：
1. 读取 `task-state.json`、最新 Dev 工作记录、status、help、review request、checkpoint、实际产物或 diff 摘要。
2. 判断当前卡在哪一类：
   - plan 不清
   - Developer 无响应
   - 产物不足
   - 测试失败
   - 范围过大
   - 依赖信息缺失
   - 任务已完成
3. 根据诊断结果选择：
   - plan 不清：要求 Developer 重写 `## PLAN`
   - Developer 无响应：进入 Interrupt / Recovery
   - 产物不足：要求 Developer 补 `## REVIEW REQUEST` 证据
   - 测试失败：要求 Developer 修复并补自测
   - 范围过大：收窄或拆分 subtask
   - 依赖信息缺失：要求 Developer 写 `## HELP`
   - 任务已完成：进入 TL Done Decision
4. 只有诊断结果是“范围过大”或“下一步可以独立交付”时，TL 才拆分任务。

## TL Done Decision

如果 TL 认为当前任务已经完成，必须先做完成判定，而不是继续拆分或重派。

当前任务可判定为完成，必须同时满足：
- 所有已分配 subtask 都已有 TL review 结果 `APPROVED`
- 没有未处理的 Developer `## HELP`、`## REVIEW REQUEST` 或 `## CHECKPOINT`
- `task-state.json` 中没有未完成的 subtask
- TL 已确认无需继续拆分、重派或替换 Developer
- 如需 commit，commit 决策已完成；如不需要 commit，原因已记录

完成后 TL 必须：
- 更新 `task-state.json`：`status=DONE`
- 写最终总结
- 明确告知 Developer：“你已经完成所有任务”

## Watchdog

Watchdog 是 TL 的主动推进机制。不要假设 Developer 空闲后会自动读取文件或继续执行。

Team Lead 默认使用 session-only 的 `/loop` 每 2 分钟检查一次。loop 只在当前会话有效，关闭终端后应自动消失；不得留下跨会话 cron/timer。

如果 Developer pane 明确有长命令运行，TL 可把观察周期放宽到 5-10 分钟；命令结束、输出停止或出现新同步文件后，恢复默认 2 分钟。

每次检查读取：
- `task-state.json`
- `developer/status.json`
- 最新 `developer/outbox/<subtask>.md`
- 实际产物或 diff 是否变化
- tmux pane 是否有可见命令仍在运行

如果 Dev 已提交 review request 或 help，TL 必须处理，不能继续等待。

如果 Dev 已提交 plan，TL 必须 review plan，不能继续等待。

如果 Dev 超过 5 分钟没有状态更新、工作记录更新、实际产物变化或可见命令输出，TL 先读取工作记录和实际产物，再写：

`team-lead/outbox/<subtask>-status-check.md`

然后用 `@developer` 或 direct teammate message 提醒 Developer 读取。

status-check 只用于唤醒，不改变主任务状态。

如果 tmux pane 显示有明确长命令正在运行，TL 不写 status-check，也不进入 idle 快速路径；等待命令结束、输出停止，或等待 Developer 按 Checkpoint 规则同步状态。

如果 tmux pane 无可见命令但也无输出，TL 只能按外部信号判断 idle，不得假设 Developer 内部仍在有效工作。

如果 Developer 写了 plan 但没有实现进展，TL 应先 review plan；只有 plan 已 approved 后，才唤醒 Developer 继续实现。

如果连续 3 次 status-check 后仍无有效进展，TL 不再继续重复唤醒，进入 Interrupt / Recovery。

明显 idle 快速路径：

如果 Developer pane 明确 idle，且同时满足以下条件：
- 无可见命令运行
- 无输出变化
- 无文件、diff 或产物变化
- 未提交 plan、help、review request 或 checkpoint

TL 只做一次 status-check；如果一个 watchdog 周期后仍无响应，直接进入 Interrupt / Recovery。

## Interrupt / Recovery

TL 不应假设可以可靠停止 Developer 的内部执行。Interrupt 只用于恢复状态或判定是否需要替换 Developer。

触发条件：
- 连续 3 次 status-check 后仍无有效进展
- 明显 idle 快速路径触发
- TL 需要中断当前工作以重新判断状态
- 同一 Developer 在同一 subtask 上连续运行超过 1 小时，且仍未提交 `## REVIEW REQUEST`

流程：
1. TL 通过 tmux 向 Developer pane 发送 `Escape`，尝试停止当前交互。
2. TL 等待 10 秒，让 Developer CLI 有机会退出当前交互状态。
3. TL 聊天询问 Developer：
   - 当前状态
   - 当前问题
   - 是否仍按 plan 推进
   - 是否需要 TL 帮助
   - 是否能在 `developer/outbox/<subtask>.md` 写 `## CHECKPOINT`
4. 如果 Developer 能响应：
   - Developer 先写 `## CHECKPOINT`
   - TL 根据 checkpoint 决定继续、收窄、拆分或 review
5. 如果 Developer 30 秒内无响应，TL 再重复一次步骤 1-4。
6. 如果第二次后仍无响应，TL 等待一个 watchdog 周期。
7. 如果仍无响应，TL 写异常报告：

`team-lead/reviews/<subtask>-interrupt-report.md`

异常报告包含：
- 触发原因
- 两次 `Escape` 和问询时间
- pane 可见输出
- `developer/status.json` 状态
- `developer/outbox/<subtask>.md` 最新内容摘要
- 实际产物或 diff 是否变化
- TL 决定：review / 收窄 / 拆分 / 替换 Developer

TL 写异常报告后按以下顺序处理：

1. 判断是否已有可 review 交付物。
   - 如果有实际产物、diff 或可复跑测试结果，TL 执行 result review。
   - 如果没有，进入下一步。
2. 判断当前 Developer 是否可继续。
   - 如果 Developer 已写可复用 checkpoint/help，或 pane 有明确长命令运行，TL 可继续观察一个 watchdog 周期。
   - 如果 Developer 仍无法说明当前状态、问题和下一步，进入下一步。
3. 判断是否必须替换 Developer。
   - 同一 Developer 在同一 subtask 上连续运行超过 1 小时，且仍未提交 `## REVIEW REQUEST`：必须替换。
   - Interrupt / Recovery 后仍没有可 review 交付物，也没有可复用 checkpoint：必须替换。
   - 第二次 Escape 后仍无响应、无可见命令、无输出、无文件变化：必须替换。

硬止损/替换规则优先于普通关闭条件。替换前必须先关闭旧 Developer，确保任意时刻最多 2 个 Claude Code session。

替换固定步骤：
1. 读取 `task-state.json.developer_session.pane_id`。
2. 按 Shutdown 的 Pane Cleanup 流程关闭旧 Developer pane/session。
3. 确认旧 Developer pane id 已从 `tmux list-panes -a` 消失，且当前只剩 TL 一个 Claude Code session。
4. 创建新的 Developer。
5. 记录新 Developer pane id。
6. 写更小的 `team-lead/outbox/<subtask>-request.md` 并唤醒新 Developer。

## Commit

只有 TL 可决定 commit。

commit 前必须检查 diff。

review/test 通过后才可 commit。

TL commit 时机：
- 每个 subtask 的 TL REVIEW 结果为 `APPROVED` 后，TL 必须在分配下一个 subtask 前完成 commit。
- 如果 TL Done Decision 触发时仍有未 commit 的 `APPROVED` subtask，必须先完成 commit 再标记 `DONE`。

不得提交：
- 临时文件
- 缓存文件
- 无关产物

## Shutdown

正常退出：任务完成后，TL 明确告知 Developer “你已经完成所有任务”，Developer 自行退出。

强制退出：如果 Developer 不响应正常退出通知，或在替换/异常恢复中已不可用，TL 必须执行 Pane Cleanup。

Pane Cleanup：
1. 读取 `task-state.json.developer_session.pane_id`。
2. 向 Developer 发送正常退出通知或 shutdown notice。
3. 等待 30 秒。
4. 如果 pane 仍存在，用 pane id 关闭旧 pane：`tmux kill-pane -t <pane_id>`。
5. 用 `tmux list-panes -a` 验证旧 pane id 已消失。
6. 更新 `task-state.json.developer_session.status=closed`。
7. 如有 team/task 状态残留，再手动清理。

只有确认旧 Developer pane 已关闭后，TL 才能创建新的 Developer。

## 最终总结

最终总结包含：
- 修改文件
- 测试结果
- review 结果
- 合入建议
- 遗留问题

## 首个动作

TL 在创建 Developer 前，必须先确认：
- 当前分支正确
- git status 干净（或已有变更已记录在案）
- 有待 push 的 commit 则立即 push；如暂不 push，原因已记录

Team Lead 创建唯一 Developer，并记录 tmux session、pane name、pane id。

然后初始化：

`<SYNC_ROOT>`

并写入：
- `task-state.json`
- `team-lead/outbox/T1.1-request.md`

再聊天提醒：

`@developer 请读取 team-lead/outbox/T1.1-request.md，在 developer/outbox/T1.1.md 写 ACK 和 PLAN，然后等待 TL review。`
