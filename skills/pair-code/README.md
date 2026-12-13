# pair-code · 双 Agent 编程与独立验收

一个常见的等待发生在第一项改完之后。审查者在跑测试，执行者却等到验收结束才接第二项。pair-code 让执行者一次拿到完整任务列表，每次送审只发一条消息，继续处理下一项独立工作。

[查看完整规则](SKILL.md) · [检查安装脚本](update-pair-code.sh) · [个人主页](https://ben3892.github.io/#pair-code)

## 安装到 Antigravity CLI

在 macOS 或 Linux 上，先下载并查看脚本。只想手动安装时，可将 [SKILL.md](SKILL.md) 保存到项目的 `.agents/skills/pair-code/SKILL.md`，跳过脚本。

```sh
curl -fsSL https://raw.githubusercontent.com/Ben3892/Ben3892/main/skills/pair-code/update-pair-code.sh -o update-pair-code.sh
less update-pair-code.sh
```

在目标项目根目录运行下面的命令，仅为该项目安装。

```sh
sh update-pair-code.sh --project
```

若希望所有项目都能使用，改用 `sh update-pair-code.sh --global`，目标目录为 `~/.gemini/config/skills/pair-code/`。脚本会备份并更新未修改的初版，遇到自定义内容会停止。重复运行同一版会保留现有文件。

在 agy 交互窗口中先输入 `/skills reload`，再单独发送一条任务。

```text
/pair-code 修复三个函数。unique 要保留首次出现的顺序，count_words 要正确处理连续空白，median 要支持偶数长度并在空输入时抛出 ValueError。补充测试，不提交。
```

## 怎样确认两边在并行工作

在 agy 输入 `/agents` 查看两个角色。比较下一项实际开始的时间与上一项审查结束的时间。仅看到两个会话同时打开，无法证明工作有重叠。

一次独立双 Agent 试跑中，三个 Python 函数分属不同文件。下表以首次送审为第 0 秒，记录角色回报的时间。

| 审查者正在验证 | 审查区间 | 同期执行者的实际操作 |
| --- | --- | --- |
| A · 保序去重 | 第 6–16 秒 | 第 7 秒复现 B 的空白分词错误 |
| B · 空白分词 | 第 24–31 秒 | 第 25 秒复现 C 的偶数中位数错误 |

三项修复完成后，审查者对照最终文件重新运行了 44,600 组输入，并做了三个函数的串联检查。这个例子展示了工作如何重叠，未测量相对串行执行的加速比。试跑环境没有安装 agy，Antigravity 原生调度仍待验证。

## 返工和验收

- **执行者**负责项目写入和自测。审查 A 时，B 即使使用 A 已经稳定的输出，也可以在风险可控时继续实现，并在最后联测。
- **审查者**只读核查，独立选择反例。若相关文件在审查期间变化，旧结果不能用于新版本，需要复验受影响的部分。
- **协调者**转交缺陷，只暂停受阻的依赖项。全部实现结束后再核对最新版本、回归结果和未验证项。

实际并发取决于宿主的子 Agent 和消息能力。若无法中途发消息，执行者先完成可做的任务，审查者并行准备检查，最后批量验收。若只有一个会话，结果应标记为“未独立验收”。
