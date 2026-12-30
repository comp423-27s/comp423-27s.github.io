{% set thread_name = "SDE" %}
{% include "_includes/thread_intro.html" %}

## Topics

* [Acceptance Testing](testing/index.md)
* [Architecture Decision Records](adr/index.md)
* [Code Review](code-review/index.md)

{% set css_class = get_thread_css_class(thread_name) %}
{% include "_includes/thread_table.html" %}
