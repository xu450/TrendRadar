from datetime import datetime
from pathlib import Path
import re
import shutil
from zoneinfo import ZoneInfo

source = Path("runtime-data/html/latest/daily.html")
if not source.is_file():
    raise SystemExit("TrendRadar did not generate a daily report")

archive = Path("reports")
archive.mkdir(exist_ok=True)
date = datetime.now(ZoneInfo("Asia/Shanghai")).date().isoformat()
report = source.read_text(encoding="utf-8")
nav = '<nav style="padding:1rem;text-align:center"><a href="./{0}">历史报告</a> · <a href="https://github.com/xu450/TrendRadar">源码与许可证</a></nav>'
if "</body>" not in report:
    raise SystemExit("Incomplete TrendRadar report")
(archive / f"{date}.html").write_text(report.replace("</body>", nav.format("") + "</body>"), encoding="utf-8")

dest = Path("pages-dist")
shutil.copytree(archive, dest / "reports", dirs_exist_ok=True)
(dest / "index.html").write_text(report.replace("</body>", nav.format("reports/") + "</body>"), encoding="utf-8")
links = []
for report_path in sorted(archive.glob("*.html"), reverse=True):
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.html", report_path.name):
        links.append(f'<li><a href="./{report_path.name}">{report_path.stem}</a></li>')
(dest / "reports/index.html").write_text(
    '<!doctype html><html lang="zh-CN"><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>TrendRadar 历史报告</title><main><h1>TrendRadar 历史报告</h1>'
    '<p><a href="../">最新报告</a></p><ul>' + "".join(links) + "</ul></main></html>",
    encoding="utf-8",
)
