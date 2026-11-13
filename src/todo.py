#!/usr/bin/env python3
"""todo_72: 一个简单的命令行待办事项工具。"""

import argparse
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "..", "data", "tasks.json")


def _load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_tasks(tasks):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(content, priority="中", due=""):
    tasks = _load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1
    tasks.append({
        "id": task_id,
        "content": content,
        "done": False,
        "priority": priority,
        "due": due,
    })
    _save_tasks(tasks)
    print(f"已添加任务 #{task_id}: {content}（优先级：{priority}，截止日期：{due or '未设置'}）")


def list_tasks():
    tasks = _load_tasks()
    if not tasks:
        print("暂无待办任务。")
        return
    for t in tasks:
        mark = "[x]" if t["done"] else "[ ]"
        due = t.get("due") or "未设置"
        print(f"{mark} #{t['id']} [{t['priority']}] (截止: {due}) {t['content']}")


def done_task(task_id):
    tasks = _load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            _save_tasks(tasks)
            print(f"任务 #{task_id} 已完成。")
            return
    print(f"未找到任务 #{task_id}。")


def delete_task(task_id):
    tasks = _load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"未找到任务 #{task_id}。")
        return
    _save_tasks(new_tasks)
    print(f"任务 #{task_id} 已删除。")


def main():
    parser = argparse.ArgumentParser(description="todo_72 命令行待办事项工具")
    sub = parser.add_subparsers(dest="command")

    p_add = sub.add_parser("add", help="添加任务")
    p_add.add_argument("content", help="任务内容")
    p_add.add_argument("--priority", default="中", choices=["高", "中", "低"], help="任务优先级")
    p_add.add_argument("--due", default="", help="任务截止日期，如 2026-11-20")

    sub.add_parser("list", help="查看任务列表")

    p_done = sub.add_parser("done", help="标记任务完成")
    p_done.add_argument("id", type=int, help="任务编号")

    p_del = sub.add_parser("delete", help="删除任务")
    p_del.add_argument("id", type=int, help="任务编号")

    args = parser.parse_args()
    if args.command == "add":
        add_task(args.content, args.priority, args.due)
    elif args.command == "list":
        list_tasks()
    elif args.command == "done":
        done_task(args.id)
    elif args.command == "delete":
        delete_task(args.id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
