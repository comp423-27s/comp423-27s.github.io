---
title: Foundations of Software Engineering
quizzes:
  "2027-01-13":
    focus: "TK00 · Reproducible environments"
    task: tasks/tk00_devenv/
  "2027-01-20":
    focus: "TK01–02 · Dependency decisions and Git"
    task: tasks/tk01_write_adr/
  "2027-01-27":
    focus: "TK01–02 revisited · Decomposition and acceptance tests"
    task: tasks/tk01_write_adr/
  "2027-02-03":
    focus: "TK04 · Linting, types and test coverage"
    task: tasks/tk04_more_dev_tools/
  "2027-02-10":
    focus: "TK05 · Debugging and verification"
    task: threads/sde/testing/tk_testing_storage_final/
  "2027-02-24":
    focus: "TK06 Part 1 · API design"
    task: tasks/tk06_api_design/
  "2027-03-03":
    focus: "TK06 Part 2 · Implementation and integration tests"
    task: tasks/tk06_api_implementation_p2/
  "2027-03-24":
    focus: "TK07 · ORM persistence, transactions and database tests"
    task: tasks/tk07_orm/
simulator_dates: ["2027-01-15", "2027-01-22", "2027-01-29", "2027-02-05", "2027-02-12", "2027-02-19", "2027-02-26", "2027-03-05"]
hide:
  - navigation
  - toc
---

# Agenda {: #agenda-title}

[Syllabus](resources/syllabus.md) · [Explore the six course threads](threads/course/index.md) · [Study guides](threads/course/index.md#study-guides) · [CSXL project schedule](sprints/sp00-cfp.md#six-weeks-in-csxl)

Select a quiz below for its tasks, readings and lessons.

**Weeks 2–9** · Wednesdays begin with a [20-minute quiz](resources/syllabus.md#preparation-practice-and-proficiency-ppp-40), except Feb 17 when the full period is for API design. Fridays end with 25 minutes for the [class simulator](resources/syllabus.md#class-project-simulator-10).

**March 24** · The final quiz covers TK07 ([quiz materials](quizzes/qz07.md)). The Sprint 0 design lab follows immediately afterward.

??? note "Provisional dates and course materials"
    Provisional Spring 2027 plan (MWF, Jan 6–Apr 26). Topics and deadlines may change. Spring 2027 slides are private during course planning. Links labeled 2026 or 2025 are for reference. Follow this year’s lesson pages for assignments and deadlines. Streams cover lecture and demo portions only. Current submission links and final presentations/exam timing are TBD during Apr 28–May 6. [UNC academic calendar](https://catalog.unc.edu/academic-calendar/).

<div id="agenda-views"></div>

<table data-timeline="course">
  <thead>
    <tr>
      <th scope="col">Topic</th>
      <th scope="col">Due</th>
      <th scope="col">Threads and topics</th>
    </tr>
  </thead>
  <tbody>
  {% set ns = namespace(prev_date=None) %}
  {% for item in get_recent_and_upcoming() %}
    {% if ns.prev_date != item.date %}
    <tr class="timeline-date-row">
      <td colspan="3" class="timeline-date-cell">{{ item.date | format_timeline_date }}</td>
    </tr>
    {% set day = item.date.isoformat() %}
    {% if day in page.meta.quizzes %}
    <tr class="timeline-item-row" data-date="{{ day }}" data-session="quiz">
      {% set number = "%02d" | format((page.meta.quizzes | list).index(day)) %}
      <td><strong>QZ{{ number }}</strong> <a href="quizzes/qz{{ number }}/">{{ page.meta.quizzes[day].focus }}</a> · First 20 min · <a href="{{ page.meta.quizzes[day].task }}">Task</a></td>
      <td></td>
      <td>{{ ["Course"] | format_threads }}</td>
    </tr>
    {% endif %}
    {% set ns.prev_date = item.date %}
    {% endif %}
    <tr class="timeline-item-row" data-date="{{ item.date }}"{% if item.due %} data-due="{{ item.due }}"{% endif %}>
      <td>
        <strong>{{ item.code }}</strong>
        {% if item.url == "tbd" %}
        {{ item.title }}{% if not item.links and item.code != "CAL" and "TBD" not in item.title %} <small>Materials pending</small>{% endif %}
        {% else %}
        <a href="{{ item.url | relative_url }}">{{ item.title }}</a>
        {% endif %}
        {% if item.links %}
        <span class="timeline-links-container">({% for link in item.links %}<a href="{{ link.url }}" target="_blank" title="{{ link.title }}" class="timeline-link">{{ link.title }}</a>{% if not loop.last %}, {% endif %}{% endfor %})</span>
        {% endif %}
      </td>
      <td class="timeline-due">{% if item.due %}{{ item.due | format_due_date }}{% endif %}</td>
      <td>{% if item.code != "CAL" %}{{ item.threads | format_threads }}{% endif %}</td>
    </tr>
    {% if item.date.isoformat() in page.meta.simulator_dates and (loop.last or loop.nextitem.date != item.date) %}
    <tr class="timeline-item-row" data-date="{{ item.date }}" data-session="simulator">
      <td><strong>SIM{{ "%02d" | format(page.meta.simulator_dates.index(item.date.isoformat()) + 1) }}</strong> <a href="resources/syllabus/#class-project-simulator-10">Class simulator</a> · Last 25 min</td>
      <td></td>
      <td>{{ ["Course"] | format_threads }}</td>
    </tr>
    {% endif %}
  {% endfor %}
  </tbody>
</table>