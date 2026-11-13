# 贡献指南

感谢你关注 `todo_72` 项目！欢迎通过 Issue、Pull Request 等方式参与本项目的讨论与改进。

## 反馈与讨论

- 遇到 Bug 或有功能建议，请在仓库 Issues 页面提交 Issue，并尽量清晰地描述复现步骤、预期结果与实际结果。
- 提问前请先查看已有 Issues，避免重复讨论。

## 提交代码流程

1. Fork 本仓库到自己的账号下。
2. 克隆 Fork 后的仓库到本地：

   ```bash
   git clone <你的 Fork 地址>
   ```

3. 从主分支切出功能分支：

   ```bash
   git checkout -b feature/你的功能名
   ```

4. 完成修改并提交，提交信息应清晰描述本次改动：

   ```bash
   git add .
   git commit -m "描述本次改动"
   ```

5. 推送分支并在原仓库发起 Pull Request。

## 代码约定

- 代码风格保持与现有代码一致，命名见名知意。
- 新增功能请补充相应的单元测试。
- 提交前请确保本地测试全部通过：

  ```bash
  python -m unittest discover -s tests -v
  ```

## 许可证

提交的代码即表示你同意将贡献内容以本项目的 MIT 许可证发布。
