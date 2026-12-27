# 改造燕还巢

## 文件和一轮流程

.claude-plugin/ 放插件和本地市场清单。hooks/hooks.json 把事件名交给 scripts/yanhuanchao.py。skills/ 负责传入会话 ID 和交代后台运行方式。prompts/ 分开写等待、阅读、撰写、交回格式和一次重改。templates/ 放两张模板。tests/ 有离线单测、假命令和真机验收单。

start 在分身前取完整行边界，成功后保存主会话 ID 和偏移。换下的分身 ID 留在历史里。handoff 固定下一处边界，把材料写进 material/，通过标准输入续接分身（find_claude 和 run_claude 也管 npm 在 Windows 上装的 claude.cmd），检查五个交回文件。没过可改一次。通过后在同一把锁内提交交接、历史、信和截止点。这是操作系统加在 lock 文件上的锁，文件会一直留着，新旧不说明什么，别写清理它的代码。若中断，下次持锁时按 commit.json 中的完整文件内容重新替换。这样能恢复一致状态，外部直接读文件时仍可能看到替换中的中间状态。

钩子用 CLAUDE_PROJECT_DIR 认项目，因为它们收到的 cwd 会跟着 cd 走。技能用 --project 传同一个文件夹。

SessionEnd 记录清空。SessionStart 在十秒窗口内找唯一匹配。暂时没有就等下一次 UserPromptSubmit 再认。匹配到其他会话时只消耗记录。待递状态保留到输出刷新成功。刷新后立刻崩溃可能重复递信。PostToolUse 先查下一封到期时间，也观察交接 Read。定时任务、子代理和别的会话消息也可能触发 UserPromptSubmit，因此空档计到第一次提交事件，可能早于用户亲自说话。

**清空顺序实测情况**　在 Windows 的 Claude Code 2.1.355 上真清空过几次，都是 SessionEnd 先于 SessionStart。次数很少，也没有哪里保证这个顺序，所以离线测试两种先后都覆盖。请按 tests/MANUAL.md 记下你那边的实际顺序。两条记录都可见时判为不确定，无法预知尚未发生的第二次清空。SessionEnd 的 1.5 秒由全部钩子共用，本插件目标一秒内完成。慢磁盘可能耗尽钩子时限。

## 最常改的五处

1. 改项目自己的 mirror.md。随包模板用来识别「还没写」。正文尽量不超过 4000 字。
2. 标题可以翻译。增减节时同步改 templates/handoff.md、MARKERS、check_page、prompts/write.md 和测试。隐藏标记放在标题下方。
3. 给分身的话按任务改 prompts/ 里的单个文件。五个交回文件名要与 validate 和假命令一致。
4. 改作废条件时一起改 prepare、Project.letters 和 expired。测试坏输入和写信后发生的变化。读不到文件时不能算文件消失。
5. 在数据根目录 config.json 设置 model。ask 在分身和续接时都传入。保留工具白名单、严格 MCP 设置、真实路径检查和 onFailure 拒绝。写入守卫用 --settings 只交给分身，跑的是和脚本同一份 Python。别把它搬进 hooks/hooks.json，否则找不到那份解释器的机器上，所有会话的写文件都会被拒。Windows 规则如 Write(//f/work/out/**)。

## 要保留的原则

- 递信时判作废。等待期间条件可能改变。条件查不了或来不及查就照递，并写明没查成。一封信不能卡住后面的。
- 普通钩子记错并正常退出，避免打断会话。分身写入守卫出错必须拒绝。
- 注入封顶，镜子和交接位置放前面。超过一万字时 Claude 可能只展示两千字预览。
- 旧信只是资料，不能授权行动。
- 材料不截、不挑，决定下一步的细节可能恰好被删掉。
- 所有递送都走 deliver。分成两套，可能双方都以为对方会送。
- 标出的会话解析段要用真实私有记录测。自造样本发现不了新字段和新事件。已知的记账行列在 METADATA 里，index.md 会报各有几行，其余进 unknown.jsonl。确认某种行里没有对话内容，才能加进 METADATA。分享样例前先检查未知行和隐私。
