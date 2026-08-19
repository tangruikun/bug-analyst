# 🔍 Bug 侦探 · bug-analyst — 公开展示站

[Bug 侦探](https://tangruikun.github.io/bug-analyst/) 是一个 Bug 自动归因分析 Agent：当飞书项目出现指派给前端/后端/算法成员的新增 Bug 时，自动读取详情、定位代码并深挖归因，输出「原因 + 解决方案 + 代码片段」到评论并 @ 经办人，每天 18:00 给 PM 汇总日报。

本仓库是它的**纯静态公开展示页**——在线演示、工作流、风险分级、能力边界与完整规范文档，全部在一个页面里。

> 🔒 本站零后端、零 API 调用、零数据收集。演示剧本均为预编排的虚构示例，在访客浏览器本地播放，不连接任何真实系统。

## 在线访问

**🔗 在线访问：<https://tangruikun.github.io/bug-analyst/>**

## 目录结构

```
├── 01-岗位卡.md          # 规范源文档（展示内容的唯一事实来源）
├── 02-工作流卡片.md
├── 03-流程图.md
├── 04-Profile.md
└── docs/
    ├── index.template.html  # 页面模板（含注入占位符）
    ├── build.py             # 把上面 4 份 MD 注入模板
    └── index.html           # 构建产物，GitHub Pages 实际发布的文件（勿手改）
```

## 如何更新内容

1. 修改根目录对应的 `01~04` Markdown 文档（页面模板/剧本的改动则编辑 `docs/index.template.html`）
2. 重新构建：`python3 docs/build.py`
3. 提交推送，Pages 自动更新

## 本地预览

```bash
python3 -m http.server 8000
# 打开 http://localhost:8000/docs/
```
