---
title: Foundations of Software Engineering
hide:
  - navigation
  - toc
---

# Agenda {: #agenda-title}

[Syllabus](resources/syllabus.md) · [Explore the six course threads](threads/course/index.md) · [Study guides](threads/course/index.md#study-guides) · [CSXL project schedule](sprints/sp00-cfp.md#six-weeks-in-csxl)

??? note "Provisional dates and 2026 reference materials"
    Provisional Spring 2027 plan (MWF, Jan 6–Apr 26). Topics and deadlines may change. 2026 slides/recordings are reference material; current submission links and final presentations/exam timing are TBD during Apr 28–May 6. [UNC academic calendar](https://catalog.unc.edu/academic-calendar/).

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
  {% endfor %}
  </tbody>
</table>