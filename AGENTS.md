\# AGENTS.md



\## 项目目标

开发网页信息提取工具：输入 URL，输出网页标题、去重后的 HTTP/HTTPS 绝对链接及其数量。



\## 开发工具

Python、uv、requests、beautifulsoup4。



\## 代码组织与规范

\- 业务代码放在 `src/web\_info\_extractor/`。

\- HTML 解析与 HTTP 请求分离；使用类型注解；核心代码不超过 150 行。



\## Agent 行为要求

\- 修改前先阅读相关代码，只做任务要求的改动。

\- HTTP 请求必须设置超时并处理异常。

\- 不提交密钥；不使用覆盖率排除手段；如实报告命令结果。

