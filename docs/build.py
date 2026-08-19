#!/usr/bin/env python3
"""把根目录 4 份 Markdown 规范注入 docs/index.template.html，生成 docs/index.html。

用法：修改根目录的 01~04 Markdown 后，运行 `python3 docs/build.py` 再提交即可。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

SOURCES = {
    "JOB": "01-岗位卡.md",
    "FLOW": "02-工作流卡片.md",
    "DIAGRAM": "03-流程图.md",
    "PROFILE": "04-Profile.md",
}


def safe_for_script(md: str) -> str:
    # 防止 Markdown 内容意外闭合 <script> 标签
    return md.replace("</script", "<\\/script")


def main() -> None:
    tpl = (DOCS / "index.template.html").read_text(encoding="utf-8")
    for key, fname in SOURCES.items():
        md = (ROOT / fname).read_text(encoding="utf-8")
        tpl = tpl.replace(f"<!--INJECT:{key}-->", safe_for_script(md))

    diagram = (ROOT / SOURCES["DIAGRAM"]).read_text(encoding="utf-8")
    m = re.search(r"```mermaid\n(.*?)\n```", diagram, re.S)
    mermaid_src = m.group(1) if m else "flowchart TD\n  A[流程图源文件缺失] --> B[请检查 03-流程图.md]"
    tpl = tpl.replace("<!--INJECT:MERMAID-->", safe_for_script(mermaid_src))

    out = DOCS / "index.html"
    out.write_text(tpl, encoding="utf-8")
    print(f"built {out} ({len(tpl)} bytes)")


if __name__ == "__main__":
    main()
