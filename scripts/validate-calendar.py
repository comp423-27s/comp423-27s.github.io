"""Validate the rendered Spring 2027 agenda and local targets."""
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
import re
from urllib.parse import unquote, urlparse
import yaml

START = date(2027, 1, 6)
END = date(2027, 4, 26)
CLOSED = {date(2027, 1, 18), date(2027, 2, 8), date(2027, 3, 25), date(2027, 3, 26)}
CLOSED.update(date(2027, 3, day) for day in range(6, 15))
expected_meetings = {
    START + timedelta(days=i)
    for i in range((END - START).days + 1)
    if (START + timedelta(days=i)).weekday() in (0, 2, 4)
    and START + timedelta(days=i) not in CLOSED
}
expected_rows = Counter()
actual_meetings = set()
for page in Path("docs").rglob("*.md"):
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", page.read_text(), re.S)
    if not match:
        continue
    meta = yaml.safe_load(match[1]) or {}
    if not isinstance(meta, dict) or not meta.get("date"):
        continue
    day = date.fromisoformat(str(meta["date"]))
    expected_rows[str(day)] += 1
    if str(meta.get("code", "")).startswith(("LS", "LAB", "QZ")):
        assert day in expected_meetings, (page, day)
        actual_meetings.add(day)
    if meta.get("due"):
        due = date.fromisoformat(str(meta["due"]))
        assert day <= due and due not in CLOSED, (page, day, due)
assert actual_meetings == expected_meetings, (expected_meetings - actual_meetings, actual_meetings - expected_meetings)
site = Path("site")
html = (site / "index.html").read_text()
rows = re.findall(r'<tr class="timeline-item-row"[^>]*>.*?</tr>', html, re.S)
rendered = Counter(re.findall(r'class="timeline-item-row" data-date="([^"]+)"', html))
assert rendered == expected_rows, (expected_rows - rendered, rendered - expected_rows)
assert "1209203" not in html, "Prior-term Gradescope link"
count = 0
for row in rows:
    for href in re.findall(r'href="([^"]+)"', row):
        parsed = urlparse(href)
        if parsed.scheme or parsed.netloc:
            continue
        path = site / unquote(parsed.path).lstrip("/")
        if path.is_dir():
            path = path / "index.html"
        assert path.is_file(), f"Broken agenda target: {href}"
        count += 1
print(f"{len(actual_meetings)} instructional dates; {len(rows)} agenda items; all {count} local agenda targets resolve")
