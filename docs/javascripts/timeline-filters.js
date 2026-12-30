(function () {
  "use strict";

  function initTimelineFilters() {
    const table = document.querySelector('table[data-timeline="course"]');
    if (!table || table.dataset.timelineInitialized) return;
    table.dataset.timelineInitialized = 'true';

    const body = table.tBodies[0];
    const rows = Array.from(body.querySelectorAll('.timeline-item-row'));
    if (!rows.length) return;

    // ISO calendar dates compare lexically. Use local dates even across DST changes.
    const now = new Date();
    function day(offset) {
      const date = new Date(now.getFullYear(), now.getMonth(), now.getDate() + offset);
      return [date.getFullYear(), String(date.getMonth()+1).padStart(2, '0'),
        String(date.getDate()).padStart(2, '0')].join('-');
    }
    const today = day(0);
    const monday = day(-((now.getDay() + 6) % 7));
    const nextWeek = day(7);
    const labels = new Map([[day(-1), 'Yesterday'], [today, 'Today'], [day(1), 'Tomorrow']]);
    const headers = new Map();
    for (const row of rows) {
      const {date, due} = row.dataset;
      const header = row.previousElementSibling;
      if (header?.classList.contains('timeline-date-row')) {
        headers.set(date, header);
        if (labels.has(date)) header.cells[0].prepend(labels.get(date) + ', ');
      }
      if (labels.has(due)) row.cells[1].textContent = labels.get(due);
    }

    const tabs = document.createElement('div');
    tabs.className = 'timeline-tabs';
    tabs.setAttribute('role', 'group');
    tabs.setAttribute('aria-label', 'Agenda view');
    const views = {
      upcoming: ['Upcoming', row => row.dataset.date >= monday],
      soon: ['Due within 7 days', row => row.dataset.due >= today && row.dataset.due < nextWeek],
      deadlines: ['All deadlines', row => !!row.dataset.due],
      all: ['Full term', () => true],
      past: ['Past weeks', row => row.dataset.date < monday]
    };
    const hasPast = rows.some(views.past[1]);
    if (!hasPast) {
      delete views.past;
      delete views.upcoming;
    }
    if (views.upcoming && !rows.some(views.upcoming[1])) delete views.upcoming;
    const toolbar = document.getElementById('agenda-views');
    toolbar.append(tabs);
    const status = document.createElement('span');
    status.className = 'agenda-status';
    status.setAttribute('role', 'status');
    toolbar.append(status);

    // Treat ISO dates as UTC calendar days so DST cannot shift week boundaries.
    const dayMs = 86400000;
    function weekStart(iso) {
      const date = new Date(iso);
      return date.getTime() - ((date.getUTCDay() + 6) % 7) * dayMs;
    }
    const firstWeek = weekStart(rows[0].dataset.date);
    // Use the full agenda for stable numbering even when a filter hides the break.
    const springBreak = rows.find(row => row.querySelector('strong').textContent === 'CAL'
      && row.cells[0].textContent.includes('Spring Break'));
    const breakWeek = springBreak ? weekStart(springBreak.dataset.date) : Infinity;
    const weekFormat = new Intl.DateTimeFormat('en-US', {
      month: 'short', day: 'numeric', timeZone: 'UTC'
    });

    function appendWeek(start) {
      const number = 1 + (start - firstWeek) / (7 * dayMs) - (start > breakWeek ? 1 : 0);
      const heading = start === breakWeek ? 'Spring Break' : 'Week ' + number;
      const row = body.insertRow();
      row.className = 'timeline-week-row';
      const cell = document.createElement('th');
      cell.colSpan = 3;
      const range = document.createElement('span');
      range.textContent = weekFormat.formatRange(start, start + 6 * dayMs);
      cell.append(heading + ' ', range);
      row.append(cell);
    }

    function render(view) {
      for (const button of tabs.children) {
        const active = button.dataset.view === view;
        button.classList.toggle('active', active);
        button.setAttribute('aria-pressed', String(active));
      }
      const byDue = view === 'soon' || view === 'deadlines';
      const visible = rows.filter(views[view][1]);
      const field = byDue ? 'due' : 'date';
      const sessionOrder = { quiz: -1, simulator: 1 };
      visible.sort((a, b) => {
        const compare = a.dataset[field].localeCompare(b.dataset[field]);
        return (view === 'past' ? -compare : compare) ||
          (sessionOrder[a.dataset.session] || 0) - (sessionOrder[b.dataset.session] || 0) ||
          a.querySelector('strong').textContent.localeCompare(b.querySelector('strong').textContent);
      });
      body.replaceChildren();
      let previous, previousWeek;
      for (const row of visible) {
        const date = row.dataset[field];
        const week = weekStart(date);
        if (week !== previousWeek) appendWeek(week);
        previousWeek = week;
        if (!byDue && date !== previous) body.append(headers.get(date));
        body.append(row);
        previous = date;
      }
      status.textContent = visible.length ? views[view][0] + ', ' + visible.length + ' items' : 'No deadlines in this period.';
      if (!visible.length) {
        const cell = body.insertRow().insertCell();
        cell.colSpan = 3;
        cell.textContent = 'Nothing due in the next seven days. Choose All deadlines to plan ahead.';
      }
    }

    for (const [key, [name]] of Object.entries(views)) {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'timeline-tab';
      button.textContent = name;
      button.dataset.view = key;
      button.addEventListener('click', () => render(key));
      tabs.append(button);
    }
    render(views.upcoming ? 'upcoming' : 'all');
  }

  function initPage() {
    // Material treats our top-level thread links as external to its nav tree.
    for (const link of document.querySelectorAll('.md-tabs__link, .md-nav__link')) {
      const path = new URL(link.href, document.baseURI).pathname;
      if (!/^\/threads\/[^/]+\/$/.test(path) || link.hash) continue;
      const active = location.pathname.startsWith(path);
      link.closest('.md-tabs__item')?.classList.toggle('md-tabs__item--active', active);
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
    initTimelineFilters();
  }

  document$.subscribe(initPage);
})();
