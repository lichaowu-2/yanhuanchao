# 燕还巢 yanhuanchao 1.5.1

**清空 Claude Code 会话后，新会话忘了你的做事方式，也不知道事情做到哪了。燕还巢把你写的做事方式、从记录里写好的交接、到点该提醒的事，一起递给新会话。**

需要 Claude Code 2.1.295 或以上和 Python 3.9 或以上（只用标准库，不用装包）· [English](README.md)

清空 Claude Code 会话后，镜子把你写的做事方式原样递回来，分身从记录里写交接，钩子把交接位置和到期的未来信递给新会话。**信不会叫醒会话。** 闲着时就等到下次提交消息或工具执行结束。什么时候清空由你决定。

这是我们工作室自己在用的做法，放在这里，有需要的可以看看。平时不常维护，不接改动提交。

## 完整走一轮

1. 在项目根目录跑 `/yanhuanchao:start`，到打印的位置把镜子模板换成自己的话，每次跑都会打印这个位置。分身等待期间没有常驻进程。
2. 照常做事。试着写一封 `/yanhuanchao:letter --due +2h --text "检查导出结果。" --void after=+4h`。
3. 跑 `/yanhuanchao:handoff`，等后台完成通知。让主会话检查可能遗漏的事，补上写交接期间发生的事。自己再看一眼。
4. 你决定清空时自己按 `/clear`。怕没看到最后一条消息就清掉了（自己做了自动清空的尤其会），可以先用 [review-desk 的「最后的话」](https://github.com/lichaowu-2/review-desk/blob/main/README.zh-CN.md#最后的话)存下来。说一句话，查看空档时间和补递内容，让会话用 Read 通读交接。新一段再跑一次 `/yanhuanchao:start` 才有分身。

## 本地安装

需要 Claude Code **2.1.295 或以上**，分身写入检查出错时才能默认拒绝。以 2.1.355 为目标。还需要已登录、可直接运行的 `claude` 命令和 Python 3.9 以上，仅用标准库。在 Windows 11、Claude Code 2.1.355 上用脚本开真会话走过完整几轮，不是在终端里手打的。macOS、Linux **没试过**。Windows 上用 npm 装的 Claude Code，命令是 claude.cmd，这条路只用假的 claude.cmd 试过，没拿真的 npm 版试过。它不支持含 `& | < > ^ % !` 的项目或数据路径。

在 Claude Code 中输入以下命令，把路径换成仓库的绝对路径。

```text
/plugin marketplace add /absolute/path/to/yanhuanchao
/plugin install yanhuanchao@yanhuanchao
```

重启 Claude Code，检查插件和钩子是否加载。钩子通过参数数组直接运行 python3。只有 python3 的系统无需改动。只有 python 的系统，请在安装前把 hooks/hooks.json 和四份技能里的 python3 换成 python。Windows 请确保 PATH 指到真正的解释器，避免微软商店的占位 python3（跑 `python3 --version` 出不来版本号的就是），路径用正斜杠。钩子不经 shell，脚本启动分身时使用无控制台窗口选项。

## 用法

各会话都在同一个项目根目录打开，之后 cd 进子文件夹不影响。技能前缀是 `/yanhuanchao:`。

| 技能 | 用途 |
| --- | --- |
| start | 开工前分身。再跑一次会换下旧分身。 |
| start --take-over | 先分身接手，再打印醒来内容和到期的信。分身失败时主会话不变，信也还留着。先核对原主会话。 |
| handoff | 续接分身。完成前别改 handoff.md。同一段再跑从上次成功的截止点接着写。中途被强行结束的，再跑时会告诉你几点以后能重来（handoff_timeout 加两分钟）。 |
| handoff --session 旧会话ID | 忘写就清空时，用已认领清空的旧分身和记录补写。醒来时只会提示还有分身的那一段。 |
| letter --list 或 letter --cancel ID | 查看待递信全文或取消一封。 |
| status 或 status --dry-run | 逐项检查或只预览清空效果。观察到 Read 不代表真正读懂。 |

定时任务或普通终端可以在插件目录里这样寄信，不需要会话 ID。

```sh
python3 -B scripts/yanhuanchao.py letter --project "/path/to/project" --due "tomorrow 09:00" --file note.txt --void "file-changed=plan.md" --void after=+3d
```

正文用 --text 或 --file，最多 2000 字。时间接受带日期和钟点的 ISO 格式，可带偏移，也接受 +35m、+2h、+3d、tomorrow HH:MM。分和小时按真实时长，天按本地钟点。重复钟点请明确写出偏移。任一作废条件满足就作废。条件查不了，或者文件太久读不完，信照递，并注明没查成。相对路径都从项目目录算，--file 也是。超过 50 MiB 的文件比较大小和修改时间，其余比较 SHA-256。不写条件就等到递出或取消。信已打印、还没记下已递的那一瞬钩子被强行结束，这封信会再递一次。未跑 start 也能先存信。

## 花费、做不到的事和限制

**用 Claude Opus 5.6 的，清空线可以比 5.5 定高一点。** 我们换 5.6 以后，平均每条回复更长，上下文涨得更快，清空后醒来要读回的量也翻了一倍；照我们自己的记录推算，最省的清空点比用 5.5 时往后挪了一些。这只是一个工作室的记录、按 API 价模拟的，你的活不一样，自己看着定。

分身是另一个 Claude 会话，用你的额度。只量过两次，都是只有几句话的小会话（第一次上下文约 2.4 万 token；Claude Sonnet 5.6，Windows，2026-12-25）：开分身 0.10 和 0.03 美元，写交接 0.08 和 0.09 美元，没有重改。这是 `claude -p` 报的数，按 API 价算，不含主会话自己的用量。会话越长越贵，长的没量过。本地记账不联网，调用 Claude 仍需正常的模型服务。

- 不自动清空，不自动叫醒，没有常驻程序。信不叫人。同一目录只认一个主会话。认不准清空来源时保留原主会话，必要时用 start --take-over 接手。
- 检查只看形式。read.json 是分身自报的名单，不能证明真读了。交接写得对不对、去向和遗漏，还得人看一眼。失败时主会话可照 templates/handoff.md 手写，手写不推进自动截止点。
- 依赖会话记录的内部格式。请检查 unknown.jsonl。材料太多可能超出上下文或超时。钩子漏跑、记录不可用或同时清空时，可能需要手动接手。
- 这一版按内部做法重新写过，和内部程序是两份代码，也没有像内部那样长期用过。

## 数据和配置

默认放在 `~/.yanhuanchao`，可以用 `YANHUANCHAO_HOME` 指向仓库外的绝对路径。**明文，含用户原话、工具参数和结果。** 请像保护会话记录那样保护它。项目真实路径算出的哈希决定子目录，status 可查看。里面有 mirror.md、handoff.md、handoff_history/、letters.jsonl、letters_log.jsonl、letters_bad.jsonl 和 letters_log_bad.jsonl（读不了的行）、state.json、material/ 和 log.txt。交接历史和失败的交回都保留。清理旧分身时，对照 state.json 的 history，确认不用补写后再用 Claude 的会话管理删除相应记录。查找记录时支持 CLAUDE_CONFIG_DIR。

数据根目录可放 config.json。超时按秒，长度按字符。

```json
{"model":null,"start_timeout":180,"handoff_timeout":1200,"injection_limit":9000,"part_size":60000}
```

mirror.md 请存成 UTF-8。model 为 null 时优先使用记下的主会话模型，缺少信息时沿用 Claude 续接默认值。要保证具体型号请显式配置。注入预算支持 7000 至 9000 字，为普通递信留出三封全文的位置。

[改造说明](docs/ADAPTING.zh.md) · [设计](docs/DESIGN.zh.md) · [真机验收单](tests/MANUAL.md) · [English](README.md)

仓库根目录运行离线测试 `python3 -B -m unittest discover -s tests -v`。

## 改动

**1.5.1**

- cd 进子文件夹以后，钩子和技能仍然认原来的项目。
- npm 在 Windows 上装的 claude.cmd 也能跑 start 和 handoff（只用假的试过）。项目文件夹里的 claude 不会被执行。
- letter --file 从项目目录找文件。
- 作废条件查不了或来不及查的信照递并注明，一般不再卡住后面的信；一封信带很多慢条件时，后面的信可能留到下次才递。
- 镜子不是 UTF-8 时会说明，其余内容照递。
- letters.jsonl 里读不了的行另存到 letters_bad.jsonl。
- 提交到一半断了、之后手写的交接，补完提交前先存进 handoff_history/。
- 工具结果里的文字不能再在材料里冒充用户说的话。
- 忙的时候两次打同样的话，两次都保留。例外是记录里既没有时间也没有 UUID，这时只留一条。
- 项目锁改由操作系统管，进程没了锁就没了。停住很久的进程仍然占着锁，别的命令会报项目正忙，不会再丢信。
- letters_log.jsonl 坏了，同一封信不再反复递。读不了的行另存到 letters_log_bad.jsonl。
- 手改后 ID 重复的信，会各自分到不同的 ID，不会占用文件里别的信已有的 ID。升级前列出的 ID 可能已经变了，升级后先重新列一次，再取消。
- start --take-over 等分身成功后才递信。
- 连着清空两次后，醒来时不再提示补写不了的那一段，会改提示前面还能补写的一段，那次清空发生在升级前也行。

LICHAOWU · [PolyForm Shield 1.0.0](LICENSE)
