"""Tells IndexNow (Bing and others) which pages of the live site are new, changed or removed. Off by default.

  python _tools/indexnow.py              dry run: reads the live site and shows what would be sent, sends nothing
  python _tools/indexnow.py --remember   remembers the pages as they are now, sends nothing (do this first)
  python _tools/indexnow.py --send       sends the list; needs the key in the environment variable INDEXNOW_KEY

Run it only after a deployment is finished. Setup, limits and activation: _tools/README.md. Needs only Python 3.8 or newer.
"""
import argparse, concurrent.futures, hashlib, json, os, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENDPOINT = "https://api.indexnow.org/indexnow"
LIMIT = 10000            # addresses in one message, set by IndexNow
PAUSE = 600              # at least ten minutes between two messages
OTHER_REPOSITORIES = ("/artis/", "/stiff/")


def fetch(url):
    """Status, final address and text of a page"""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (site check)", "Cache-Control": "no-cache"})
    for turn in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                return answer.status, answer.geturl(), answer.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as problem:
            if problem.code < 500:
                return problem.code, url, ""
        except OSError:
            pass
        time.sleep(1 + turn)
    return None, url, ""


def fingerprint(html):
    """Changes only when the text, a picture or a description of the page changes, not with every build"""
    main = re.search(r'<div id="main".*?(?=<div class="page__footer">|</body>)', html, re.S)
    head = re.search(r"<title>.*?</title>", html, re.S), re.search(r'<meta name="description"[^>]*>', html)
    text = "".join(m[0] for m in head if m) + (main[0] if main else html)
    return hashlib.sha256(re.sub(r"\?v=\d+|\s+", " ", text).encode()).hexdigest()[:16]


def read_site(site):
    status, _, text = fetch(site + "/sitemap.txt")
    if status != 200:
        sys.exit(f"{site}/sitemap.txt answers {status}: nothing was checked")
    urls, pages, skipped = [], {}, []
    for url in dict.fromkeys(filter(None, map(str.strip, text.split("\n")))):      # every address once
        part = urllib.parse.urlsplit(url)
        if f"{part.scheme}://{part.netloc}" != site:
            skipped.append((url, "another host"))
        elif any(part.path.startswith(o) for o in OTHER_REPOSITORIES):
            skipped.append((url, "deployed from another repository"))
        else:
            urls.append(urllib.parse.quote(urllib.parse.unquote(url), safe=":/"))
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for url, (status, final, html) in zip(urls, pool.map(fetch, urls)):
            if status is None:
                sys.exit(f"{url} does not answer: nothing was sent, try again later")
            if status != 200 or urllib.parse.unquote(final) != urllib.parse.unquote(url):
                skipped.append((url, f"answers {status}, {final}"))
            elif re.search(r'<meta name="(?:robots|googlebot)"[^>]*noindex', html):
                skipped.append((url, "noindex"))
            else:
                pages[url] = fingerprint(html)
    return pages, skipped


def send(endpoint, site, key, urls):
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", key):
        sys.exit("INDEXNOW_KEY must have 8 to 128 letters, digits or dashes")
    status, _, text = fetch(f"{site}/{key}.txt")
    if status != 200 or text.strip() != key:
        sys.exit("The key file is not at the address of the site, see _tools/README.md. Nothing was sent.")
    body = {"host": urllib.parse.urlsplit(site).netloc, "key": key, "keyLocation": f"{site}/{key}.txt", "urlList": urls}
    request = urllib.request.Request(endpoint, json.dumps(body).encode(), {"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            return answer.status
    except urllib.error.HTTPError as problem:
        meaning = {400: "wrong format", 403: "the key is not valid", 422: "an address does not belong to the host or to the key",
                   429: f"too many requests, wait {problem.headers.get('Retry-After') or 'some hours'} before the next try"}
        sys.exit(f"IndexNow answers {problem.code}: {meaning.get(problem.code, problem.reason)}. The pages stay on the list.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--send", action="store_true", help="really send, needs INDEXNOW_KEY")
    parser.add_argument("--remember", action="store_true", help="remember the pages, send nothing")
    parser.add_argument("--state", type=pathlib.Path, default=ROOT / "_tools/.state/indexnow.json", help="what was sent before (ignored by git)")
    parser.add_argument("--site", help="only for tests: address of a test site")
    parser.add_argument("--endpoint", default=ENDPOINT, help="only for tests: address of a test receiver")
    options = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    config = (ROOT / "_config.yml").read_text(encoding="utf-8")
    site = (options.site or re.search(r"^url\s*:\s*[\"']?(https?://[^\"'\s#]+)", config, re.M)[1]).rstrip("/")
    if options.site and options.send and options.endpoint == ENDPOINT:
        sys.exit("--site is only for tests, together with --endpoint")
    state = json.loads(options.state.read_text(encoding="utf-8")) if options.state.exists() else {"pages": {}, "sent": 0}
    before, (now, skipped) = state["pages"], read_site(site)
    added = [u for u in now if u not in before]
    changed = [u for u in now if u in before and before[u] != now[u]]
    gone = [u for u in before if u not in now]
    removed = [u for u, answer in zip(gone, map(fetch, gone)) if answer[0] in (404, 410) or answer[0] == 200 and answer[1] != u]
    kept = {u: before[u] for u in gone if u not in removed}
    for title, urls in (("New", added), ("Changed", changed), ("Removed", removed)):
        print(f"{title}: {len(urls)}")
        for url in urls[:20]:
            print("  " + url)
        if len(urls) > 20:
            print(f"  and {len(urls) - 20} more")
    print(f"Not used: {len(skipped)}" + "".join(f"\n  {u} ({why})" for u, why in skipped))
    urls = added + changed + removed
    if len(urls) > LIMIT:
        sys.exit(f"{len(urls)} addresses, but IndexNow takes {LIMIT} in one message. Nothing was sent.")

    def save(sent):
        options.state.parent.mkdir(parents=True, exist_ok=True)
        options.state.write_text(json.dumps({"pages": {**kept, **now}, "sent": sent}, indent=1), encoding="utf-8")
    if options.remember:
        save(state["sent"])
        print(f"Remembered {len(now)} pages. Nothing was sent.")
    elif not options.send:
        print(f"Dry run: {len(urls)} addresses would be sent. Nothing was sent.")
    elif not before:
        sys.exit("Run it with --remember first, so that only new changes are sent. Nothing was sent.")
    elif not urls:
        print("No changes. Nothing was sent.")
    elif time.time() - state["sent"] < PAUSE:
        sys.exit("The last message was sent less than ten minutes ago. Nothing was sent.")
    else:
        status = send(options.endpoint, site, os.environ.get("INDEXNOW_KEY", ""), urls)
        save(time.time())
        print(f"Sent {len(urls)} addresses, answer {status}.")


if __name__ == "__main__":
    main()
