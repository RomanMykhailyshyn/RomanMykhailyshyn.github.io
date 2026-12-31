---
layout: archive
title: "Publications"
permalink: /publications/
description: "Journal articles and preprints by Roman Mykhailyshyn on robotic grasping, pneumatic and Bernoulli grippers, deformable materials and robot learning."
author_profile: true
---

{% if author.googlescholar %}
  You can also find my articles on <u><a href="{{author.googlescholar}}">my Google Scholar profile</a>.</u>
{% endif %}

{% include base_path %}

{% include topic-index.html %}

{% assign shown_year = "" %}
{% for post in site.publications reversed %}
{% assign year = post.date | date: "%Y" %}
{% if year != shown_year %}
<h2 id="{{ year }}" class="archive__subtitle">{{ year }}</h2>
{% assign shown_year = year %}
{% endif %}
{% include archive-single-publication.html %}
{% endfor %}
