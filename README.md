# task-cli

一个零依赖的命令行待办清单，用来练习 Git / GitHub 的完整开发流程。

## 用法

```bash
python task-cli.py add "学会 git 提交"
```

数据保存在同目录的 `tasks.json` 里（已在 `.gitignore` 中忽略，不会提交）。

## 计划中的命令

- [x] `add "任务内容"` 添加任务
- [ ] `list` 列出全部任务
- [ ] `done <id>` 标记完成
- [ ] `delete <id>` 删除任务
- [ ] `update <id> "新内容"` 修改任务内容
