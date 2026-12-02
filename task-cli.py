#!/usr/bin/env python3
"""task-cli —— 一个零依赖的命令行待办清单。

数据存在同目录的 tasks.json 里。
"""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "tasks.json"


def load_tasks():
    """读出全部任务；文件不存在就当空列表。"""
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def save_tasks(tasks):
    """写回文件，ensure_ascii=False 让中文按原样存。"""
    DATA_FILE.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def cmd_add(args):
    """add "任务内容" —— 追加一条任务。"""
    if not args:
        print('用法: python task-cli.py add "任务内容"')
        return 1
    tasks = load_tasks()
    tasks.append({"id": len(tasks) + 1, "text": " ".join(args), "done": False})
    save_tasks(tasks)
    print(f"已添加 #{tasks[-1]['id']}: {tasks[-1]['text']}")
    return 0


def cmd_list(args):
    """list —— 列出全部任务。"""
    tasks = load_tasks()
    if not tasks:
        print("还没有任务，先 add 一条吧。")
        return 0
    for t in tasks:
        mark = "x" if t["done"] else " "
        print(f"[{mark}] #{t['id']} {t['text']}")
    return 0
USAGE = """task-cli —— 命令行待办清单

用法:
  python task-cli.py add "任务内容"     添加一条任务
  python task-cli.py list              列出全部任务
"""

def main():
    if len(sys.argv) < 2:
        print(USAGE)
        return 1

    command, args = sys.argv[1], sys.argv[2:]

    if command == "add":
        return cmd_add(args)
    if command == "list":
        return cmd_list(args)
    print(f"未知命令: {command}\n")
    print(USAGE)
    return 1


if __name__ == "__main__":
    sys.exit(main())
