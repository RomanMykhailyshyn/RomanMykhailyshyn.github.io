---
layout: archive
title: "Sitemap"
permalink: /sitemap/
description: "All pages of the website of Roman Mykhailyshyn: news, publications, talks, courses, projects and tutorials."
author_profile: true
---

All pages of this site. For search engines there is an [XML version](/sitemap.xml) as well.

<div class="sitemap">
<h2>Main pages</h2>
<ul>
  <li><a href="/">Home</a></li>
  {% for link in site.data.navigation.main %}<li><a href="{{ link.url }}">{{ link.title }}</a></li>
  {% endfor %}
</ul>

<h2>News</h2>
<ul>
  {% for post in site.posts %}<li><a href="{{ post.url }}">{{ post.title | strip }}</a>, {{ post.date | date: "%Y" }}</li>
  {% endfor %}
</ul>

<h2>Publications</h2>
<ul>
  {% for post in site.publications reversed %}<li><a href="{{ post.url }}">{{ post.title | strip }}</a>, {{ post.date | date: "%Y" }}</li>
  {% endfor %}
</ul>

<h2>Talks and Conference Papers</h2>
<ul>
  {% for post in site.talks reversed %}<li><a href="{{ post.url }}">{{ post.title | strip }}</a>, {{ post.date | date: "%Y" }}</li>
  {% endfor %}
</ul>

<h2>Teaching</h2>
<ul>
  {% for post in site.teaching reversed %}<li><a href="{{ post.url }}">{{ post.title | strip }}</a>, {{ post.date | date: "%Y" }}</li>
  {% endfor %}
</ul>

<h2>Projects</h2>
<ul>
  {% for post in site.portfolio %}<li><a href="{{ post.url }}">{{ post.title }}</a></li>
  {% endfor %}
  <li><a href="https://romanmykhailyshyn.github.io/artis/">ARTiS</a></li>
  <li><a href="https://romanmykhailyshyn.github.io/stiff/">STIFF</a></li>
</ul>

<h2>Tutorials</h2>
<ul>
  {% assign tutorials = site.portfolio | concat: site.pages | where: "tutorial", true | sort: "order", "last" %}
  {% for tutorial in tutorials %}<li><a href="{{ tutorial.url }}">{{ tutorial.title }}</a></li>
  {% endfor %}
</ul>
</div>
