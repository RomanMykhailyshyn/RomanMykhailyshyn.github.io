# Maintenance of the papers and tutorials, and the site checks

This folder is not part of the published website. Every fact about a paper is written once, in the file of the paper.
The pages, the lists, the topics, the BibTeX and JSON files, the sitemaps and the data for search engines are made from it.

## Add one new paper

**1. Create the file.** Journal article, review, book chapter or preprint: `_publications/2027-ShortName.md`.
Conference or workshop paper: `_talks/2027-ShortName.md`. Copy this text and change it:

```yaml
---
title: "Title of the Paper as Published"
collection: publications
permalink: /publication/2027-ShortName
date: 2027-03-01
venue: 'Name of the Journal'
paperurl: 'https://doi.org/10.1234/abc.2027.001'
citation: 'Roman Mykhailyshyn, Second Author, and Third Author, (2027). &quot;Title of the Paper as Published.&quot; <i>Name of the Journal</i>. 12(3), 45-67. https://doi.org/10.1234/abc.2027.001.'
cite_key: mykhailyshyn2027title
kind: journal article
topics: [pneumatic]
takeaway: "One sentence for a reader who does not know the topic, up to 160 characters."
question: "Which question does the paper answer?"
answer: "The answer in two or three plain sentences, with the main result and its conditions."
tested: "What was tested, and how."
limits: "What the paper does not show."
basis: full text
related_works:
  - key: mykhailyshyn2023optimization
    why: "what this other paper adds"
---
[Project page](https://romanmykhailyshyn.github.io/portfolio/portfolio-6/)
[Download paper here](https://doi.org/10.1234/abc.2027.001)

The abstract of the paper.
```

| Field | Rule |
| --- | --- |
| `permalink` | The address of the page. Never change it later. |
| `date` | Date of the journal issue; its year must be the year in `citation`. If the online version is older, add `online: 2026-12-15`. |
| `citation` | Keep this form: authors in the published order, year, title, journal in `<i>`, volume(issue), pages or article number, DOI. Without a DOI, leave the DOI out and put the address of the paper in `paperurl`. |
| `authors` | Only needed if `citation` has initials: `authors: ["Roman Mykhailyshyn", "Second Author"]`. Use full names only if the paper prints them. |
| `cite_key` | Surname of the first author, year and first word of the title. It must be unique and must not change later. |
| `kind` | `journal article`, `review article`, `book chapter` (add `book: "Title of the book"`), `conference paper`, `workshop paper` or `preprint` |
| `topics` | One or two ids from `_data/topics.yml`. The project page of the topic then shows the paper by itself. |
| `question`, `answer`, `tested`, `limits` | The box "In brief". Leave out what the paper does not say. Numbers must come from the paper. |
| `basis` | What the summary was written from: for example `full text`, `abstract` or `preprint` |
| `preprint` | Address of the preprint, only if it is the same work: `preprint: "https://arxiv.org/abs/2501.05198"` |
| `pdf`, `license` | `pdf: /publication/mykhailyshyn2027title.pdf` and `license: CC BY 4.0`. Only for open access papers, see below. |
| `related_works` | Up to three papers of this site, by `cite_key`. May be left out. |

**Conference paper:** use `collection: talks`, `permalink: /talks/2027-ShortName`, the name of the event in `venue`,
and add `type: "Session Talk"` and `location: "City, Country"`. In `citation`, the name of the proceedings stands in `<i>`.
A lecture without a paper has no `citation`, `cite_key` and `kind`; it then does not appear among the papers.

**Preprint:** use `kind: preprint`, `venue: 'arXiv preprint'`, `preprint: "https://arxiv.org/abs/..."` and
`status: "Under review for ICRA 2027"`. In `citation`, write `<i>arXiv preprint</i>. https://doi.org/10.48550/arXiv.2610.00899.`
When the paper is published, keep the file, its `permalink` and `cite_key`, remove `status`, and change `kind`, `date`, `venue`,
`paperurl` and `citation`. The paper then stays in the list of publications, even if it appears at a conference.

**Open access paper** (the paper or the publisher names an open license such as CC BY): put the PDF of the publisher into the folder `publication` (conference papers: `talks`), named like the
`cite_key`. This is the folder of the page; Google Scholar needs both in the same one. The page then shows the button "PDF".

**Paper that is not open access, or without a named license** (most IEEE papers): no PDF, only the description below.

**Description with figures:** each paper can have a file `_data/papers/<cite_key>.yml`. It tells in simple words what the problem is,
how the solution works, what was found and where it helps. Papers with you as the first author get more text and figures than the others.
The pictures belong into `images/papers`:

```yaml
- heading: "Why fabric is hard to grip"
  text:
    - "A paragraph."
    - "Another paragraph."
  points:
    - "One sentence with one result."
  figures:
    - src: /images/papers/mykhailyshyn2027title-1.webp
      alt: "What the picture shows, for people who cannot see it"
      caption: "What it means."
      source: "Fig. 3 of the paper, © 2027 IEEE"
      size: 1000x750
      wide: true
  videos:
    - youtube: "EPyknf2_78Q"
      caption: "What the video shows."
- heading: "The next section"
  text:
    - "A paragraph."
```

Put every text in double quotes. `points`, `figures` and `videos` may be left out. `size` is the width and height of the file.
`wide: true` shows the picture over the full width; leave it out for two pictures beside each other. A single picture or video is always wide.
`youtube` is the last part of the address of the video.
Use only figures that the authors made themselves, and name the source: `CC BY 4.0`, or the copyright line of the publisher.
Numbers and results must come from the paper.

**Photo or video of a talk:** in the file of the talk it comes first, then the abstract after the word `Abstract: `. The page gives both a heading.

**2. Check the file:**

```
python _tools/check_site.py
```

**3. Commit and push** with GitHub Desktop. GitHub builds the site in one or two minutes.

**4. Check the live site:**

```
python _tools/check_site.py --live
```

The result must end with `OK: 0 errors`. "no DOI" is only a warning.

Nothing else needs to be edited: the list of papers, the topics, the CV, the project page, `/publications.bib`,
`/publications.json`, `/llms.txt` and both sitemaps update themselves. The hand-written list under "Publications" on a
project page is optional.

If the text of an old page changes a lot, add `last_modified_at: 2027-03-15` to its file. The sitemap shows this date.
Do not add it for small corrections.

## Add one new tutorial

A tutorial answers one practical question for engineers, for example `/bernoulli-gripper/`. Write one only if several of your own papers
answer the question. It is a page of its own and does not replace the page of a project, which keeps its funding, collaboration, results
and publications. Create the file `_pages/tutorial-shortname.md`:

```yaml
---
title: "How Something Works and When to Use It"
permalink: /something/
description: "What the reader learns, up to 160 characters."
share_image: share/something.jpg
share_alt: "What this picture shows."
tutorial: true
order: 5
project: /portfolio/portfolio-4/
research:
  - key: mykhailyshyn2027title
    why: "What the tutorial takes from this paper."
sources:
  - text: "A. Author, B. Author"
    title: "Title of a paper by others"
    venue: "Name of the Journal"
    year: 2025
    doi: 10.1234/abc.2025.001
    why: "What the tutorial takes from it."
last_modified_at: 2027-03-01
---
The text.

{% include tutorial-research.html tutorial=page %}
```

| Field | Rule |
| --- | --- |
| `permalink` | Short, with the word that people search for. Never change it later. |
| `share_image`, `share_alt` | The picture for the Tutorials page and for shared links, 1200 x 630 pixels, in the folder `images/share`; and what it shows, for people who cannot see it |
| `order` | The place on the Tutorials page |
| `project` | The project page that the tutorial belongs to |
| `research` | The papers of this site that the tutorial uses, by `cite_key` |
| `sources` | Papers by others. May be left out. |
| `last_modified_at` | The date of the last real change of the text |

Start with the short answer. Each number in the text needs a link to its paper, and the conditions of the test. Say what was calculated
and what was measured, and what is not known. The other tutorials show the styles for drawings, tables, charts and steps.

These places update themselves: the Tutorials page, the line "Tutorial" on the project page and on the page of each paper, the
sitemap page, `/llms.txt`, both sitemaps for search engines and the data for them.

## Add an editorial appointment or a news post

**Appointment** (editor, panel, committee, society): add it to `_data/service.yml`. The CV page, `/llms.txt` and the data for search
engines are made from this file. Never write anything about single manuscripts, authors, reviews or decisions.

**News post:** create the file `_posts/2027-03-15-ShortName.md`:

```yaml
---
title: 'What happened'
date: 2027-03-15
permalink: /posts/2027/3/ShortName/
description: 'One sentence with your full name, up to 160 characters.'
tags:
  - editorial service
---
The text. The first paragraph is shown on the News page.
```

`date` is the day of the event. If only its year is known, write the first day of the year and add `posted: 2027-04-01`, the day when
you wrote the post: the pages then show only the year, and search engines get the real date of the post.

## Check a build on this computer

With Ruby and the gems of the `Gemfile`:

```
JEKYLL_ENV=production bundle exec jekyll build
python _tools/check_site.py _site --old https://romanmykhailyshyn.github.io/sitemap.txt
python _tools/test_tools.py _site
```

`check_site.py` compares every paper in all places (page, tags for Google Scholar, structured data, JSON, BibTeX), and checks
the tutorials, links, canonical addresses, sitemaps, `robots.txt` and that no private file is published. `--old` finds lost addresses.
`test_tools.py` puts faults into a copy of the build and checks that each one is found.

## IndexNow (switched off)

IndexNow tells Bing and some other search engines about changed pages. Google does not use it. It does not promise that a page
is indexed. The tool sends nothing without `--send`:

```
python _tools/indexnow.py              shows what would be sent
python _tools/indexnow.py --remember   remembers the pages as they are now
```

To switch it on:

1. Make a key: 8 to 128 letters, digits or dashes. Put a file `KEY.txt` that contains only the key into the main folder of this
   repository and push it. The file must open at `https://romanmykhailyshyn.github.io/KEY.txt`. This key is public by design: it
   only shows that you own the site.
2. Run `--remember` once.
3. After a later push is live, set the environment variable `INDEXNOW_KEY` to the key and run `python _tools/indexnow.py --send`.

The tool reads the live sitemap, and takes only pages of this site that answer and may be indexed. It sends each new, changed or
removed page once, waits at least ten minutes between two messages, and stops if IndexNow answers with an error (429 means too
many requests; 422 means that an address and the key do not belong together). The ARTiS and STIFF pages have their own
repositories and are left out. To switch it off again, delete the key file.
