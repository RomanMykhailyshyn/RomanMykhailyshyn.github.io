"""Checks the papers of the site and a built copy of the site. Needs only Python 3.8 or newer.

  python _tools/check_site.py                      the files in _publications and _talks only
  python _tools/check_site.py _site                the files and a finished build in the folder _site
  python _tools/check_site.py --live               the files and the live site (after a deployment)
  ... --old https://romanmykhailyshyn.github.io/sitemap.txt
                                                   also: no address of this older sitemap.txt may be missing

Ends with code 1 if there is an error. Warnings do not stop anything.
"""
import argparse, collections, concurrent.futures, json, pathlib, re, sys, tempfile, urllib.error, urllib.parse, urllib.request, urllib.robotparser
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
KINDS = {"journal article": "article", "review article": "article", "book chapter": "incollection",
         "conference paper": "inproceedings", "workshop paper": "inproceedings", "preprint": "misc"}
OTHER_REPOSITORIES = ("/artis/", "/stiff/")   # parts of the host that are deployed from their own repositories
SEARCH_BOTS = ("Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot")
PRIVATE = re.compile(r"(^|/)(_[^/]*|\.[^/]*|AGENTS\.md|CLAUDE[^/]*\.md|node_modules)(/|$)|\.(py|ipynb|md|csv|log|yml|lock)$", re.I)
errors, warnings = [], []


def error(where, text):
    errors.append(f"{where}: {text}")


def warn(where, text):
    warnings.append(f"{where}: {text}")


# ---------------------------------------------------------------- the files

def value(text):
    text = text.strip()
    if text[:1] == "[":
        return [a or b or c for a, b, c in re.findall(r'"((?:[^"\\]|\\.)*)"|\'([^\']*)\'|([^\s,\[\]"\']+)', text)]
    if len(text) > 1 and text[0] in "\"'" and text[-1] == text[0]:
        return text[1:-1].replace("''", "'") if text[0] == "'" else text[1:-1].replace('\\"', '"')
    return text


def read_records():
    """The papers and talks, as in the part between the --- lines of their files"""
    records = []
    for folder in ("_publications", "_talks"):
        for path in sorted((ROOT / folder).glob("*.md")):
            text = path.read_text(encoding="utf-8")
            head = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
            name = f"{folder}/{path.name}"
            if not head:
                error(name, "the part between the --- lines is missing")
                continue
            fields = {k: value(v) for k, v in re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*\r?$", head[1], re.M)}
            fields["related_works"] = re.findall(r"^\s+- key:\s*(\S+)", head[1], re.M)
            if "key_points" in fields or "figures" in fields:
                error(name, "key_points and figures belong into _data/papers/<cite_key>.yml")
            story = ROOT / f"_data/papers/{fields.get('cite_key')}.yml"
            fields["story"] = story.read_text(encoding="utf-8").replace("\r\n", "\n") if story.is_file() else ""
            fields["figures"] = [{k: value(v) for k, v in re.findall(r"^[ -]+(\w+):[ \t]*(.*?)[ \t]*$", part, re.M)} for part in re.findall(r"^    - src:.*(?:\n      .*)*", fields["story"], re.M)]
            fields["videos"] = re.findall(r"^    - youtube: \"([\w-]+)\"\n      caption: \".+\"$", fields["story"], re.M)
            if len(fields["videos"]) != fields["story"].count("youtube:"):
                error(name, "a video needs youtube and caption, both in double quotes")
            records.append((name, folder, fields))
    return records


def check_records(records):
    topics = re.findall(r"^- id:\s*(\S+)", (ROOT / "_data/topics.yml").read_text(encoding="utf-8"), re.M)
    keys, links, dois = {}, {}, {}
    for name, folder, f in records:
        for field in ("title", "permalink", "date", "venue"):
            if not f.get(field):
                error(name, f"{field} is missing")
        if links.setdefault(f.get("permalink"), name) != name:
            error(name, f"same permalink as {links[f['permalink']]}")
        for topic in f.get("topics") or []:
            if topic not in topics:
                error(name, f"topic {topic} is not in _data/topics.yml")
        key = f.get("cite_key")
        if not key:
            if folder == "_publications" or f.get("citation"):
                error(name, "cite_key is missing")
            continue
        if not re.fullmatch(r"[a-z]+\d{4}[a-z0-9]+", key):
            error(name, f"cite_key {key} must look like mykhailyshyn2027dexterous")
        if keys.setdefault(key, name) != name:
            error(name, f"same cite_key as {keys[key]}")
        if f.get("kind") not in KINDS:
            error(name, "kind must be one of: " + ", ".join(KINDS))
        if f.get("kind") == "book chapter" and not f.get("book"):
            error(name, "a book chapter needs the field book")
        if (f.get("kind") == "preprint") != bool(f.get("status")) or f.get("kind") == "preprint" and "arxiv.org/abs/" not in f.get("preprint", ""):
            error(name, "a preprint needs the fields status and preprint (its arXiv address), and only a preprint has a status")
        check_files(name, f)
        citation = f.get("citation") or ""
        parts = re.match(r"(.+?),? \((\d{4})\)\. ?&quot;(.+?)[.?!]?&quot;,? ?<i>(.+?)</i>", citation)
        if not parts:
            error(name, 'citation must look like: A. Author, B. Author, (2027). &quot;Title.&quot; <i>Journal</i>. 1(2), 3-4. https://doi.org/...')
        else:
            if parts[2] != f.get("date", "")[:4]:
                error(name, f"year {parts[2]} in citation, {f.get('date')} in date")
            plain = lambda t: re.sub(r"\W+", " ", t.replace("&amp;", "&")).strip().lower()
            if plain(parts[3]) != plain(f.get("title", "")):
                error(name, "different titles in title and citation")
            place = 0
            for author in f.get("authors") or []:
                place = parts[1].find(author.split()[-1], place) + 1
                if not place:
                    error(name, f"{author} of authors is not in citation, or the order is different")
                    break
        doi = re.search(r"10\.\d{4,9}/[^\s'<]*", citation)
        if "doi.org" in citation and (not doi or len(doi[0].split("/", 1)[1]) < 3):
            error(name, "incomplete DOI in citation")
        elif doi:
            number = doi[0].rstrip(".").lower()
            if dois.setdefault(number, name) != name:
                error(name, f"same DOI as {dois[number]}")
        else:
            warn(name, "no DOI")
        if not f.get("topics"):
            error(name, "topics is missing")
        if not f.get("takeaway"):
            warn(name, "takeaway is missing: no description for search engines and no sentence on the project page")
        elif len(f["takeaway"]) > 160:
            warn(name, f"takeaway has {len(f['takeaway'])} characters, search engines show up to 160")
        if bool(f.get("question")) != bool(f.get("answer")):
            error(name, "question and answer are only shown together")
    for path in (ROOT / "_data/papers").glob("*"):
        if path.suffix != ".yml" or path.stem not in keys:
            error(f"_data/papers/{path.name}", "the name must be the cite_key of a paper, with .yml")
    for name, folder, f in records:
        if len(f["related_works"]) > 3:
            error(name, "more than three related_works")
        for key in f["related_works"]:
            if key not in keys or key == f.get("cite_key"):
                error(name, f"related work {key} does not exist")
    return keys


def read_tutorials(keys):
    """The tutorials: pages and projects with the line tutorial: true"""
    tutorials = []
    for path in sorted([*(ROOT / "_pages").glob("*.md"), *(ROOT / "_portfolio").glob("*.md")]):
        head = re.match(r"---\r?\n(.*?)\r?\n---", path.read_text(encoding="utf-8"), re.S)
        if not head or not re.search(r"^tutorial:\s*true", head[1], re.M):
            continue
        name = f"{path.parent.name}/{path.name}"
        f = {k: value(v) for k, v in re.findall(r"^(\w+):[ \t]*(.*?)[ \t]*\r?$", head[1], re.M)}
        f["research"] = re.findall(r"^\s+- key:\s*(\S+)", head[1], re.M)
        for field in ("title", "permalink", "description", "share_image", "share_alt", "last_modified_at", "research"):
            if not f.get(field):
                error(name, f"{field} is missing")
        for key in f["research"]:
            if key not in keys:
                error(name, f"paper {key} does not exist")
        if len(f["research"]) != len(set(f["research"])):
            error(name, "the same paper twice in research")
        if len(f.get("description", "")) > 160:
            error(name, f"description has {len(f['description'])} characters, search engines show up to 160")
        if not (ROOT / "images" / f.get("share_image", "")).is_file():
            error(name, f"picture does not exist: images/{f.get('share_image')}")
        if path.parent.name == "_pages":
            if not f.get("project"):
                error(name, "project is missing")
            if len(re.findall(r"^\s+- key:.*\r?\n\s+why: \".+\"", head[1], re.M)) != len(f["research"]):
                error(name, "every paper in research needs the line why, in double quotes")
        tutorials.append((name, f))
    return tutorials


def check_files(name, f):
    """The PDF and the pictures that belong to a paper"""
    if f.get("pdf"):
        if not (ROOT / f["pdf"].lstrip("/")).is_file():
            error(name, f"pdf does not exist: {f['pdf']}")
        if f["pdf"].rsplit("/", 1)[0] != f.get("permalink", "").rsplit("/", 1)[0]:
            error(name, "pdf must be in the same folder as the page, otherwise Google Scholar does not use it")
    if f.get("license") and not re.fullmatch(r"CC BY(-NC)?(-ND|-SA)? \d\.\d", f["license"]):
        error(name, f"license must look like CC BY 4.0: {f['license']}")
    for line in f["story"].split("\n"):
        if line.strip() and not re.match(r"- heading: \".+\"$|  (text|points|figures|videos):$|    - (\".+\"|src: /images/papers/\S+|youtube: \"[\w-]{11}\")$|      (alt|caption|source|size|wide): \S.*$|#", line):
            error(f"_data/papers/{f['cite_key']}.yml", f"cannot read this line: {line[:80]}")
    for figure in f["figures"]:
        if not (ROOT / figure["src"].lstrip("/")).is_file():
            error(name, f"picture does not exist: {figure['src']}")
        for field in ("alt", "caption", "source", "size"):
            if not figure.get(field):
                error(name, f"{field} is missing for {figure['src']}")
        if not re.fullmatch(r"\d+x\d+", figure.get("size", "")):
            error(name, f"size of {figure['src']} must look like 1000x750")


# ---------------------------------------------------------------- the built site

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.meta, self.links, self.ids, self.canonical, self.data, self.images = collections.defaultdict(list), [], [], [], [], []
        self.title, self.h1, self.h2, self.inside, self.redirect = "", [], [], None, False
        self.feed(text)

    def handle_starttag(self, tag, attributes):
        a = dict(attributes)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "meta":
            self.meta[(a.get("name") or a.get("property") or a.get("http-equiv") or "").lower()].append(a.get("content") or "")
            self.redirect = self.redirect or (a.get("http-equiv") or "").lower() == "refresh"
        elif tag == "link":
            if a.get("rel") == "canonical":
                self.canonical.append(a.get("href") or "")
            elif a.get("href") and a.get("rel") not in ("dns-prefetch", "preconnect"):
                self.links.append(a["href"])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self.data.append("")
            self.inside = "data"
        elif tag == "title" and not self.title:
            self.inside = "title"
        elif tag in ("h1", "h2"):
            getattr(self, tag).append("")
            self.inside = tag
        for name in ("href", "src") if tag != "link" else ():
            if a.get(name):
                self.links.append(a[name])
        if tag == "img":
            self.images.append((a.get("src"), a.get("alt")))

    def handle_endtag(self, tag):
        if tag in ("title", "h1", "h2", "script"):
            self.inside = None

    def handle_data(self, text):
        if self.inside == "title":
            self.title += text
        elif self.inside in ("h1", "h2"):
            getattr(self, self.inside)[-1] += text
        elif self.inside == "data":
            self.data[-1] += text


squeeze = lambda t: re.sub(r"\s+", " ", t).strip()


def read_bibtex(text):
    entries = []
    for kind, key, body in re.findall(r"^@(\w+)\{([^,\s]+),\n(.*?)\n\}$", text, re.M | re.S):
        fields = {}
        for line in body.split("\n"):
            m = re.fullmatch(r"\s+(\w+)\s*= \{(.*)\},?", line)
            if not m or m[2].count("{") != m[2].count("}"):
                error("publications.bib", f"broken line in {key}: {line}")
            else:
                if m[1] not in ("url", "doi") and re.search(r"(?<!\\)[&%#_]", m[2]):
                    error("publications.bib", f"special character without a backslash in {key}: {line.strip()}")
                fields[m[1]] = re.sub(r"\\([&%#_])", r"\1", m[2]).strip("{}")
        entries.append((kind, key, fields))
    if len(entries) != len(re.findall(r"^@", text, re.M)):
        error("publications.bib", "an entry cannot be read")
    return entries


def locate(site, path):
    """The file that GitHub Pages serves for an address"""
    path = urllib.parse.unquote(path).lstrip("/")
    for name in (path + "index.html",) if path == "" or path.endswith("/") else (path, path + ".html", path + "/index.html"):
        if (site / name).is_file():
            return site / name


def check_site(site, base, records, tutorials, live=False, old=None):
    needed = ("sitemap.xml", "sitemap.txt", "robots.txt", "publications.json", "publications.bib", "llms.txt")
    missing = [name for name in needed if not (site / name).is_file()]
    for name in missing:
        error(name, "is missing, so the site was not checked further")
    if missing:
        return
    host = urllib.parse.urlsplit(base).netloc
    pages, addresses = {}, {}
    for path in sorted(site.rglob("*")):
        name = path.relative_to(site).as_posix()
        if path.is_file() and not live and PRIVATE.search(name):
            error(name, "must not be in the published site")
        if path.is_file() and path.suffix == ".html" and not name.startswith("google") and not any(("/" + name).startswith(o) for o in OTHER_REPOSITORIES):
            pages[path] = Page(path.read_text(encoding="utf-8"))
            address = "/" + (name[:-10] if name == "index.html" or name.endswith("/index.html") else name)
            addresses[path] = address
    # pages: address, title, description, headings, pictures, structured data
    titles, descriptions, indexable, identities = {}, {}, set(), collections.defaultdict(set)
    graphs = {}
    for path, page in pages.items():
        name = addresses[path]
        if page.redirect or name == "/404.html":
            continue
        hidden = any("noindex" in c for c in page.meta["robots"] + page.meta["googlebot"])
        if len(page.canonical) != 1:
            error(name, f"{len(page.canonical)} canonical addresses")
        else:
            own = urllib.parse.urlsplit(page.canonical[0])
            if own.scheme != "https" or own.netloc != host or locate(site, own.path) != path:
                error(name, f"canonical address leads to another page: {page.canonical[0]}")
        if not hidden:
            indexable.add(path)
            for kind, text, seen in (("title", squeeze(page.title), titles), ("description", squeeze("".join(page.meta["description"])), descriptions)):
                if not text:
                    error(name, f"no {kind}")
                elif seen.setdefault(text, name) != name:
                    error(name, f"same {kind} as {seen[text]}")
            if len(page.h1) != 1:
                warn(name, f"{len(page.h1)} main headings (h1)")
        for source, alt in page.images:
            if alt is None:
                warn(name, f"picture without alt text: {source}")
        twice = [i for i, n in collections.Counter(page.ids).items() if n > 1]
        if twice:
            warn(name, f"the same id more than once: {', '.join(twice)}")
        graph = []
        for text in page.data:
            try:
                data = json.loads(text)
                graph += data.get("@graph", [data])
            except ValueError as problem:
                error(name, f"structured data cannot be read: {problem}")
        graphs[path] = graph
        for node in graph:
            if node.get("@type") == "Person":
                identities[node.get("@id")].add(node.get("name"))
    if len(identities) != 1 or len(next(iter(identities.values()), ())) != 1:
        error("structured data", f"more than one identity of the person: {dict(identities)}")
    # links
    checked, outside = {}, set()
    linked_from = collections.defaultdict(set)
    for path, page in pages.items():
        here = base + urllib.parse.quote(addresses[path])
        for link in page.links:
            url = urllib.parse.urlsplit(urllib.parse.urljoin(here, link.strip()))
            if url.scheme not in ("http", "https") or url.netloc != host:
                continue
            if any(url.path.startswith(o) or url.path + "/" == o for o in OTHER_REPOSITORIES):
                outside.add(url.path)
                continue
            target = checked.setdefault(url.path, locate(site, url.path))
            if not target:
                error(addresses[path], f"broken link: {link}")
            else:
                linked_from[target].add(path)
                fragment = urllib.parse.unquote(url.fragment)
                if fragment and target in pages and fragment not in pages[target].ids and fragment != "top":
                    error(addresses[path], f"no such place on the page: {link}")
    # sitemaps
    tree = ET.fromstring((site / "sitemap.xml").read_bytes())
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    listed = [u.findtext(ns + "loc") for u in tree.iter(ns + "url")]
    plain = (site / "sitemap.txt").read_text(encoding="utf-8").split("\n")
    plain = [u for u in plain if u.strip()]
    clean = lambda u: urllib.parse.quote(urllib.parse.unquote(u), safe=":/")
    for source, urls in (("sitemap.xml", listed), ("sitemap.txt", plain)):
        for url, n in collections.Counter(map(clean, urls)).items():
            if n > 1:
                error(source, f"listed {n} times: {url}")
        seen = set()
        for url in urls:
            part = urllib.parse.urlsplit(url)
            if part.netloc != host:
                error(source, f"address on another host: {url}")
            if any(part.path.startswith(o) for o in OTHER_REPOSITORIES):
                continue
            target = locate(site, part.path)
            if not target:
                error(source, f"page does not exist: {url}")
            elif target in pages and target not in indexable:
                error(source, f"redirect or noindex page: {url}")
            elif target in pages and clean(pages[target].canonical[0]) != clean(url):
                error(source, f"not the canonical address: {url}")
            seen.add(target)
        for path in indexable - seen:
            error(source, f"page is missing: {addresses[path]}")
    # rules for robots
    rules = urllib.robotparser.RobotFileParser()
    rules.parse((site / "robots.txt").read_text(encoding="utf-8").splitlines())
    samples = ["/", "/publications/", "/assets/css/main.css", "/images/profile5.png", "/publications.json", "/publications.bib"]
    samples += ["/files/" + p.name for p in sorted((site / "files").glob("*.pdf"))[:1]] if (site / "files").is_dir() else []
    samples += [addresses[p] for p in sorted(indexable)]
    for bot in SEARCH_BOTS:
        blocked = [s for s in samples if not rules.can_fetch(bot, base + urllib.parse.quote(s))]
        if blocked:
            error("robots.txt", f"{bot} may not read {blocked[:3]}")
    for address in rules.site_maps() or []:
        path = urllib.parse.urlsplit(address).path
        if not any(path.startswith(o) for o in OTHER_REPOSITORIES) and not locate(site, path):
            error("robots.txt", f"sitemap does not exist: {address}")
    if not rules.site_maps():
        error("robots.txt", "no sitemap")
    # papers: page, tags, structured data, JSON and BibTeX must say the same
    papers = check_papers(site, base, records, pages, addresses, graphs, linked_from)
    check_tutorials(site, base, records, tutorials, pages, graphs, linked_from)
    for link in re.findall(r"\]\((\S+?)\)", (site / "llms.txt").read_text(encoding="utf-8")):
        url = urllib.parse.urlsplit(link)
        if url.netloc == host and not any(url.path.startswith(o) for o in OTHER_REPOSITORIES):
            target = locate(site, url.path)
            if not target or url.fragment and url.fragment not in pages[target].ids:
                error("llms.txt", f"broken link: {link}")
    if old:
        text = urllib.request.urlopen(old, timeout=30).read().decode() if old.startswith("http") else pathlib.Path(old).read_text(encoding="utf-8")
        for url in filter(str.strip, text.split("\n")):
            path = urllib.parse.urlsplit(url).path
            if not any(path.startswith(o) for o in OTHER_REPOSITORIES) and not locate(site, path):
                error("lost address", url)
    print(f"site: {len(pages)} pages ({len(indexable)} for search engines), {len(checked)} internal addresses, {len(listed)} in the sitemap, {papers} papers compared, {len(tutorials)} tutorials")
    if outside:
        print(f"      {len(outside)} linked addresses belong to other repositories" + ("" if live else ", not checked here"))


def check_papers(site, base, records, pages, addresses, graphs, linked_from):
    data = json.loads((site / "publications.json").read_text(encoding="utf-8"))
    bibtex = read_bibtex((site / "publications.bib").read_text(encoding="utf-8"))
    papers, entries = data["papers"], {key: (kind, fields) for kind, key, fields in bibtex}
    ids = [p["id"] for p in papers]
    expected = {f["cite_key"]: (name, folder, f) for name, folder, f in records if f.get("cite_key")}
    talks = [f for _, _, f in records if not f.get("cite_key")]
    if len(ids) != len(set(ids)) or len(bibtex) != len(entries):
        error("publications.json/.bib", "the same id twice")
    if set(ids) != set(expected) or [k for _, k, _ in bibtex] != ids:
        error("publications.json/.bib", f"not the same papers as in the files: {sorted(set(ids) ^ set(expected) ^ set(entries)) or 'order'}")
    if (data["paper_count"], data["talk_count"], len(data["talks"])) != (len(ids), len(talks), len(talks)):
        error("publications.json", "wrong counts")
    lists = {"_publications": locate(site, "/publications/"), "_talks": locate(site, "/talks/")}
    for paper in papers:
        if paper["id"] not in expected or paper["id"] not in entries:
            continue
        name, folder, f = expected[paper["id"]]
        kind, bib = entries[paper["id"]]
        path = locate(site, urllib.parse.urlsplit(paper["url"]).path)
        if path not in pages:
            error(name, f"no page at {paper['url']}")
            continue
        page = pages[path]
        article = [n for n in graphs[path] if n.get("@type") == "ScholarlyArticle"]
        person = next((n["name"] for n in graphs[path] if n.get("@type") == "Person"), None)
        if len(article) != 1:
            error(name, f"{len(article)} ScholarlyArticle entries")
            continue
        short = f"{person[0]}. {person.split()[-1]}"
        article, tag = article[0], lambda t: (page.meta["citation_" + t] or [None])[0]
        part, source = article.get("isPartOf", {}), {}
        while part:
            source[part["@type"]] = part
            part = part.get("isPartOf")
        first, last = (paper["pages"].split("-") + [None])[:2] if paper["pages"] else (paper["article_number"], None)
        pages_text = paper["pages"] or paper["article_number"]
        venue = (paper["book"] if paper["type"] == "book chapter" else None) or paper["venue"]
        compare = {
            "title": [squeeze(f["title"]).replace("&amp;", "&"), paper["title"], squeeze(page.h1[0]) if page.h1 else None, tag("title"), article["name"], bib.get("title")],
            "authors": [paper["authors"], page.meta["citation_author"], [a.get("name") or (short if short in paper["authors"] else person) for a in article["author"]], bib.get("author", "").split(" and ")] + ([f["authors"]] if f.get("authors") else []),
            "year": [f["date"][:4], str(paper["year"]), tag("publication_date"), article["datePublished"], bib.get("year")],
            "DOI": [paper["doi"], tag("doi"), article.get("identifier", {}).get("value"), bib.get("doi")],
            "volume": [paper["volume"], tag("volume"), bib.get("volume")] + ([source.get("PublicationVolume", {}).get("volumeNumber")] if "Periodical" in source else []),
            "issue": [paper["issue"], tag("issue"), bib.get("number")] + ([source.get("PublicationIssue", {}).get("issueNumber")] if "Periodical" in source else []),
            "pages": [pages_text, "-".join(filter(None, (tag("firstpage"), tag("lastpage")))) or None, article.get("pagination"), bib.get("pages", "").replace("--", "-") or None],
            "journal or conference": [venue, tag("conference_title") or tag("inbook_title") or tag("journal_title"), (source.get("Periodical") or source.get("Book") or {}).get("name"), bib.get("journal") or bib.get("booktitle")] if kind != "misc" else [f["venue"], venue, bib.get("howpublished")],
            "type": [KINDS.get(paper["type"]), kind],
            "summary": [f.get("takeaway") or None, paper["summary"], article.get("description")],
        }
        for what, values in compare.items():
            if any(v != values[0] for v in values):
                error(name, f"different {what}: {values}")
        if (first, last) != (tag("firstpage"), tag("lastpage")):
            error(name, "different first or last page")
        if paper["doi"] and "https://doi.org/" + paper["doi"] not in page.links:
            error(name, "no DOI link on the page")
        if kind == "misc" and not (tag("arxiv_id") and tag("arxiv_id") == bib.get("eprint") == f["preprint"].split("/abs/")[1] and article.get("creativeWorkStatus") == "Preprint" and paper["status"] == f["status"]):
            error(name, "the preprint is not marked in the same way everywhere")
        pdf = [base + f["pdf"] if f.get("pdf") else None, paper["pdf_url"], tag("pdf_url"), article.get("encoding", {}).get("contentUrl")]
        if len(set(pdf)) > 1:
            error(name, f"different PDF: {pdf}")
        elif pdf[0] and (locate(site, f["pdf"]) is None or locate(site, f["pdf"]).parent != path.parent):
            error(name, "the PDF is not in the same folder as the page")
        elif pdf[0] and not any(link.endswith(f["pdf"]) for link in page.links):
            error(name, "no link to the PDF on the page")
        for heading in re.findall(r'^- heading: "(.+)"$', f["story"], re.M):
            if heading.replace('\\"', '"') not in map(squeeze, page.h2):
                error(name, f"section is not on the page: {heading}")
        for figure in f["figures"]:
            if not any((source or "").endswith(figure["src"]) for source, _ in page.images):
                error(name, f"picture is not on the page: {figure['src']}")
        for video in f["videos"]:
            if not any(link.endswith("/embed/" + video) for link in page.links):
                error(name, f"video is not on the page: {video}")
        if article.get("image", []) != [base + figure["src"] for figure in f["figures"]]:
            error(name, "different pictures in the structured data")
        if lists[folder] not in linked_from[path] or lists["_publications"] not in linked_from[path]:
            error(name, "is not in the list of papers or not in the list of topics")
        if (page.meta["description"] or [""])[0] != (f.get("takeaway") or (page.meta["description"] or [""])[0]):
            error(name, "description is not the takeaway")
    for talk in data["talks"]:
        path = locate(site, urllib.parse.urlsplit(talk["url"]).path)
        if any(n.get("@type") == "ScholarlyArticle" for n in graphs.get(path, [])) or path in pages and pages[path].meta["citation_title"]:
            error(talk["title"], "a talk without a paper must not be marked as an article")
    return len(papers)


def check_tutorials(site, base, records, tutorials, pages, graphs, linked_from):
    """Each tutorial is marked as an article, and it and its papers link to each other"""
    papers = {f["cite_key"]: locate(site, f["permalink"]) for _, _, f in records if f.get("cite_key")}
    text = (site / "llms.txt").read_text(encoding="utf-8")
    for name, f in tutorials:
        path = locate(site, f["permalink"])
        if path not in pages:
            error(name, f"no page at {f['permalink']}")
            continue
        article = [n for n in graphs[path] if n.get("@type") == "TechArticle"]
        cited = [locate(site, urllib.parse.urlsplit(c["url"]).path) for c in article[0].get("citation", [])] if len(article) == 1 else None
        if cited != [papers.get(key) for key in f["research"]]:
            error(name, "the structured data does not name the tutorial and its papers")
        for key in f["research"]:
            if papers.get(key) and path not in linked_from[papers[key]]:
                error(name, f"no link to the paper {key}")
            if papers.get(key) and papers[key] not in linked_from[path]:
                error(name, f"no link to the tutorial on the page of {key}")
        project = locate(site, f["project"]) if f.get("project") else None
        if f.get("project") and (project not in pages or path not in linked_from[project] or project not in linked_from[path]):
            error(name, f"the tutorial and its project {f['project']} do not link to each other")
        if locate(site, "/tutorials/") not in linked_from[path] or base + f["permalink"] not in text:
            error(name, "is not on the Tutorials page or not in llms.txt")


# ---------------------------------------------------------------- the live site

def download(base, folder):
    """A copy of the live site for the same checks: the pages of the sitemap and everything that they link to"""
    host = urllib.parse.urlsplit(base).netloc
    done, wanted = set(), {"/", "/sitemap.xml", "/sitemap.txt", "/robots.txt", "/publications.json", "/publications.bib", "/llms.txt", "/publications/", "/talks/"}

    def get(path):
        request = urllib.request.Request(base + urllib.parse.quote(urllib.parse.unquote(path)), headers={"User-Agent": "Mozilla/5.0 (site check)"})
        try:
            with urllib.request.urlopen(request, timeout=40) as answer:
                return path, answer.headers.get_content_type(), answer.read(), answer.geturl()
        except urllib.error.HTTPError as problem:
            return path, None, problem.code, None
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for turn in range(4):
            todo, found = sorted(wanted - done), set()
            for path, kind, body, address in pool.map(get, todo):
                done.add(path)
                if kind is None:
                    if any(path.startswith(o) for o in OTHER_REPOSITORIES):
                        error("other repository", f"{path} answers {body}")
                    continue
                name = urllib.parse.unquote(path).lstrip("/")
                name = name + "index.html" if path.endswith("/") else name + ".html" if kind == "text/html" and not name.endswith(".html") else name
                if any(path.startswith(o) for o in OTHER_REPOSITORIES):
                    continue
                target = folder / re.sub(r'[<>:"|?*]', "_", name)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(body)
                text = body.decode("utf-8", "replace") if kind == "text/html" or name in ("sitemap.txt", "llms.txt") else ""
                links = Page(text).links if kind == "text/html" else re.findall(r"https?://[^\s)]+", text)
                for link in links:
                    url = urllib.parse.urlsplit(urllib.parse.urljoin(address, link.strip()))
                    if url.netloc == host:
                        found.add(urllib.parse.unquote(url.path) or "/")
            wanted |= found
            if not wanted - done:
                break
    for path in ("/AGENTS.md", "/README.md", "/_tools/check_site.py", "/_tools/README.md", "/_config.yml"):
        if get(path)[1] is not None:
            error(path, "must not be served")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("site", nargs="?", type=pathlib.Path, help="folder with a finished build")
    parser.add_argument("--live", action="store_true", help="check the live site")
    parser.add_argument("--old", help="sitemap.txt of the older site, a file or an address")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    base = re.search(r"^url\s*:\s*[\"']?(https?://[^\"'\s#]+)", (ROOT / "_config.yml").read_text(encoding="utf-8"), re.M)[1].rstrip("/")
    records = read_records()
    tutorials = read_tutorials(check_records(records))
    kinds = collections.Counter(f.get("kind") or "talk without a paper" for _, _, f in records)
    print(f"files: {len(records)} ({', '.join(f'{n} {k}' for k, n in kinds.most_common())})")
    if options.live:
        with tempfile.TemporaryDirectory() as folder:
            download(base, pathlib.Path(folder))
            check_site(pathlib.Path(folder), base, records, tutorials, live=True, old=options.old)
    elif options.site:
        if not (options.site / "index.html").is_file():
            sys.exit(f"no finished build in {options.site}")
        check_site(options.site.resolve(), base, records, tutorials, old=options.old)
    for title, lines in (("Warnings", warnings), ("Errors", errors)):
        if lines:
            print(f"\n{title} ({len(lines)}):")
            print("\n".join("  " + line for line in lines))
    print(f"\n{'FAILED' if errors else 'OK'}: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
