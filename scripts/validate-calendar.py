"""Validate the rendered Spring 2027 agenda and local targets."""
from collections import Counter, defaultdict
from html import unescape
from datetime import date, timedelta
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlparse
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
lesson_minutes = Counter()
practice_codes = set()
for page in Path("docs").rglob("*.md"):
    match = re.match(r"\A---\n(.*?)\n---(?:\n|$)", page.read_text(), re.S)
    if not match:
        continue
    meta = yaml.safe_load(match[1]) or {}
    if not isinstance(meta, dict) or not meta.get("date"):
        continue
    day = date.fromisoformat(str(meta["date"]))
    expected_rows[str(day)] += 1
    if meta.get("type") == "practice":
        assert not meta.get("due"), f"Practice should have no submission deadline: {page}"
        practice_codes.add(meta["code"])
    if meta.get("type") == "lesson" and day not in CLOSED:
        lesson_minutes[str(day)] += sum(map(int, re.findall(r"^- (\d+) min\b", page.read_text(), re.M)))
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
# These in-class blocks share existing lessons and have no separate submissions.
for kind, first, count_weeks in (("quiz", 13, 8), ("simulator", 15, 8)):
    dates = [date(2027, 1, first) + timedelta(weeks=i) for i in range(count_weeks)]
    if kind == "quiz":
        dates.remove(date(2027, 2, 17))  # full API design lab
        dates.append(date(2027, 3, 24))  # TK07, followed by design critique
    scheduled = re.findall(r'data-date="([^"]+)" data-session="' + kind + '"', html)
    assert scheduled == list(map(str, dates)), (kind, scheduled)
    assert set(dates) <= actual_meetings
    expected_rows.update(scheduled)
    for day in scheduled:
        lesson_minutes[day] += 20 if kind == "quiz" else 25
for day in expected_meetings:
    assert lesson_minutes[str(day)] == 50, (day, lesson_minutes[str(day)])
assert rendered == expected_rows, (expected_rows - rendered, rendered - expected_rows)
assert "1209203" not in html, "Prior-term Gradescope link"
# Follow both links from each quiz row and check the materials students see.
available = {}
for row in rows:
    if not re.search(r"<strong>(TK|RD|LS|LAB)", row):
        continue
    link = re.search(r'href="([^"]+)"', row)[1]
    field = "due" if re.search(r"<strong>(TK|RD)", row) and "data-due=" in row else "date"
    available[link] = re.search(fr'data-{field}="([^"]+)"', row)[1]

for row in rows:
    if 'data-session="quiz"' not in row:
        continue
    quiz, task = re.findall(r'href="([^"]+)"', row.split("</td>")[0])
    day = re.search(r'data-date="([^"]+)"', row)[1]
    code = re.search(r"<strong>(QZ[0-9]+)</strong>", row)[1]
    page = (site / quiz / "index.html").read_text()
    assert f'>{code} ·' in page and date.fromisoformat(day).strftime("%B %-d") in page, quiz
    materials = set()
    for section in ("tasks", "readings", "lessons-and-labs"):
        block = page.split(f'<h2 id="{section}">')[1].split("</ul>")[0]
        links = re.findall(r'<li><a href="([^"]+)"', block)
        assert links, (quiz, section)
        for href in links:
            target = urljoin("/" + quiz, href).lstrip("/")
            assert (site / target / "index.html").is_file(), (quiz, href)
            # TK01–02 has a separate implementation page under the same deadline.
            if target == "tasks/tk02_dev_tools/":
                target = "tasks/tk01_write_adr/"
            assert available[target] < day, (quiz, target)
            materials.add(target)
    assert task in materials, (quiz, task)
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
        if parsed.fragment and 'data-session=' in row:
            assert f'id="{parsed.fragment}"' in path.read_text(), href
        count += 1
print(f"{len(actual_meetings)} instructional dates; {len(rows)} agenda items; all {count} local agenda targets resolve")

# A working agenda link alone doesn't guarantee the item is on the destination
# page. Check labels, categories and membership in both topic and parent lists.
threads = yaml.safe_load(Path("competencies.yml").read_text())
labels = {}
for key, thread in threads.items():
    base = f"/threads/{key.lower()}/"
    labels[base] = thread["name"]
    parent = (site / base.strip("/") / "index.html").read_text()
    for topic, label in thread["topics"].items():
        slug = topic.lower().replace(" ", "-")
        assert f'href="{slug}/">{label}</a>' in parent, (base, label)
        labels[base + slug + "/"] = label

assert len(set(labels.values())) == len(labels), "Ambiguous topic label"
for link in re.findall(r'<a href="([^"]+)" class="md-tabs__link"', html):
    assert (site / link.strip("/") / "index.html").is_file(), link


def entry(row):
    code = re.search(r"<strong>([^<]+)</strong>", row)[1]
    title = unescape(row.split("</strong>", 1)[1].split("</td>", 1)[0])
    title = title.split("<small")[0].split("<span")[0]
    return code, " ".join(re.sub("<[^>]*>", "", title).split())

expected = defaultdict(Counter)
categories = {"RD": "readings", "TK": "tasks", "SP": "project-sprints",
              "LS": "lessons", "LAB": "lessons"}
for row in rows:
    code, title = entry(row)
    targets = set()
    for route, label in re.findall(r'<a href="([^"]+)" class="thread-pill [^>]+>([^<]+)</a>', row):
        if route == "/threads/course/":
            continue
        assert labels[route] == unescape(label), (route, label)
        parent = "/".join(route.split("/")[:3]) + "/"
        targets.update((route, parent))
    if code.startswith(("TK", "SP", "RD")) and code != "RD00":
        assert targets, f"{code} {title} has no teaching thread"
    for target in targets:
        category = "quiz-practice" if code in practice_codes else categories[re.match("[A-Z]+", code)[0]]
        expected[target][category, code, title] += 1

for route, label in labels.items():
    page = (site / route.strip("/") / "index.html").read_text()
    assert f'>{label}</h1>' in page, route
    actual = Counter()
    for section in page.split('<h2 id="')[1:]:
        category = section.split('"', 1)[0]
        for row in re.findall(r'<tr class="timeline-item-row".*?</tr>', section, re.S):
            actual[category, *entry(row)] += 1
    assert expected[route] and actual == expected[route], (
        route, "missing", expected[route] - actual, "extra", actual - expected[route])
print(f"{len(threads)} threads and {len(labels)-len(threads)} topics match the agenda")
