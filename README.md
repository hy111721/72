# todo_72

一个使用 Python 编写的轻量级命令行待办事项（Todo List）工具，作为《开源文化运动》课程的开源实践项目。

- 仓库地址：<https://github.com/hy111721/72>
- 作者：黄焱（区块链 252 班，学号 2025131072）
- 许可证：[MIT License](LICENSE)

## 项目简介

`todo_72` 用于在终端中快速记录、查看、完成和删除待办任务，任务数据以 JSON 文件本地持久化保存。项目结构简单、易于阅读和二次开发，适合作为学习 Git 分支管理、开源协作流程的示例工程。

## 功能特性

- 添加待办任务
- 为任务设置优先级（高 / 中 / 低）
- 为任务设置截止日期
- 查看全部任务列表
- 标记任务为已完成
- 删除指定任务
- 任务数据本地 JSON 持久化

## 环境要求

- Python 3.8 及以上版本
- 无第三方依赖，仅使用 Python 标准库

## 快速开始

克隆仓库后进入项目目录：

```bash
git clone https://github.com/hy111721/72.git
cd 72
```

查看帮助：

```bash
python src/todo.py -h
```

## 使用示例

添加一条任务：

```bash
python src/todo.py add "完成开源文化运动报告"
```

添加一条高优先级任务：

```bash
python src/todo.py add "准备课堂汇报" --priority 高
```

添加一条带截止日期的任务：

```bash
python src/todo.py add "提交期末项目" --due 2026-11-20
```

查看任务列表：

```bash
python src/todo.py list
```

标记任务 #1 为已完成：

```bash
python src/todo.py done 1
```

删除任务 #1：

```bash
python src/todo.py delete 1
```

## 目录结构

```
todo_72/
├── README.md          # 项目说明文档
├── LICENSE            # 开源许可证（MIT）
├── CONTRIBUTING.md    # 贡献指南
├── .gitignore         # Git 忽略规则
├── docs/
│   └── 使用说明.md     # 详细使用文档
├── src/
│   └── todo.py        # 主程序源码
└── tests/
    └── test_todo.py   # 单元测试
```

## 运行测试

```bash
python -m unittest discover -s tests -v
```

## 许可证

本项目采用 [MIT License](LICENSE) 开源许可，欢迎自由使用、修改与分发。

## 贡献

欢迎通过 Issue 提出建议或问题，或 Fork 本仓库后提交 Pull Request。协作流程详见 [CONTRIBUTING.md](CONTRIBUTING.md)。
