# 首期导入及恢复

恢复时先检查 main 上的最新课程和索引。已存在的期号不要重复导入。

## 操作
1. 在 GitHub App 安装设置中检查 ChatGPT 对 `yuyuerer/AI-Spell-Lab` 的实际 Contents: read/write 权限（不要共享 token）。如果权限界面不允许修改，联系账户管理员或通过 GitHub 网页以授权账号导入。
2. 本包解压后，从已授权的 Git 客户端 clone 仓库；确认远端 main 当前文件。如果不是仅原 README，先对比和合并，避免覆盖历史课程。将包内 AI-Spell-Lab 目录下文件复制到 clone 内，保留 .git。只涉及本项目内容。
3. `git status` 检查；`git diff` 检查现有文件；运行内部链接和 PNG 检查，`git add README.md AGENTS.md CHANGELOG.md curriculum lessons glossary templates automation`；`git commit -m "Initialize AI Spell Lab and Vol.001"`；`git push origin main`（不要 force）。若无直接推送权限则使用 PR。
4. 回读 main 上的文件及提交 hash（核对真实 PNG），核对 CHANGELOG，再开始自动化测试。保留原任务，修复旧提示词需用户同意。
