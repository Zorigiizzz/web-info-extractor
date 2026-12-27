\# AGENTS.md



\## 项目目标

开发网页信息提取工具：输入 URL，输出网页标题、去重后的 HTTP/HTTPS 绝对链接及其数量。



\## 开发工具

Python、uv、requests、beautifulsoup4、pytest、pytest-cov、Ruff、pre-commit。



\## 项目结构

\- `src/web\_info\_extractor/parser.py`：HTML 解析。

\- `src/web\_info\_extractor/extractor.py`：网页请求与信息提取。

\- `src/web\_info\_extractor/\_\_init\_\_.py`：命令行入口。

\- `tests/`：pytest 测试。



\## 代码组织与规范

\- HTML 解析与 HTTP 请求分离；使用类型注解；核心代码不超过 150 行。



\## 常用命令

\- 运行：`uv run web-info-extractor https://www.python.org/`

\- 测试：`uv run pytest --cov=web\_info\_extractor --cov-branch --cov-report=term-missing`

\- 检查：`uv run ruff check .`、`uv run ruff format --check .`

\- 提交前：`uv run pre-commit run --all-files`



\## 质量要求

\- 语句覆盖率 100%，分支覆盖率至少 50%；Ruff 与 pre-commit 必须通过。

\- 测试禁止访问真实网站。



\## Agent 行为要求

\- 修改前先阅读相关代码，只做任务要求的改动。

\- HTTP 请求必须设置超时并处理异常。

\- 不提交密钥和生成文件（如 `.coverage`）；不使用覆盖率排除手段；如实报告命令结果。

