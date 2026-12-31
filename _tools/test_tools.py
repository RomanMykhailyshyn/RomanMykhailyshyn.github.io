"""Tests of the two tools: python _tools/test_tools.py [folder with a finished build]

IndexNow is tested with a small site and a receiver on this computer; nothing leaves the computer.
With a finished build, the tests also put faults into a copy of it and expect that check_site.py finds each one.
"""
import http.server, json, os, pathlib, shutil, subprocess, sys, tempfile, threading, unittest

TOOLS = pathlib.Path(__file__).resolve().parent
KEY = "test-key-0123456789"
BUILD = pathlib.Path(sys.argv.pop(1)).resolve() if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else None


class Site(http.server.BaseHTTPRequestHandler):
    pages, received, answer = {}, [], 200

    def do_GET(self):
        kind, text = self.pages.get(self.path, (404, ""))
        self.send_response(kind)
        if kind == 301:
            self.send_header("Location", text)
        self.end_headers()
        self.wfile.write(text.encode() if kind == 200 else b"")

    def do_POST(self):
        self.received.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        self.send_response(self.answer)
        self.end_headers()

    def log_message(self, *_):
        pass


class IndexNow(unittest.TestCase):
    def setUp(self):
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Site)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.site = f"http://127.0.0.1:{self.server.server_port}"
        self.folder = tempfile.TemporaryDirectory()
        self.state = pathlib.Path(self.folder.name) / "state.json"
        Site.received, Site.answer = [], 200
        self.publish(a="one", b="two", c="three")

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.folder.cleanup()

    def publish(self, extra="", **pages):
        """The test site; every address is listed twice, to test that it is sent once"""
        Site.pages = {f"/{name}": (200, f'<title>{name}</title><div id="main">{text}</div></body><link href="x.css?v=1">') for name, text in pages.items()}
        Site.pages["/sitemap.txt"] = (200, "".join(f"{self.site}/{name}\n" * 2 for name in pages) + extra)
        Site.pages[f"/{KEY}.txt"] = (200, KEY)

    def run_tool(self, *arguments, key=KEY):
        environment = {**os.environ, "INDEXNOW_KEY": key, "PYTHONIOENCODING": "utf-8"}
        r = subprocess.run([sys.executable, str(TOOLS / "indexnow.py"), "--site", self.site, "--endpoint", self.site + "/indexnow", "--state", str(self.state), *arguments],
                           capture_output=True, text=True, encoding="utf-8", env=environment, timeout=60)
        self.assertNotIn("Traceback", r.stderr)
        return r.returncode, r.stdout + r.stderr

    def change(self):
        self.run_tool("--remember")
        self.publish(a="one", b="new text", d="four")

    def test_dry_run_is_the_default(self):
        code, text = self.run_tool()
        self.assertIn("3 addresses would be sent. Nothing was sent.", text)
        self.assertEqual((code, Site.received, self.state.exists()), (0, [], False))

    def test_only_new_changed_and_removed_pages_are_sent_once(self):
        self.change()
        code, text = self.run_tool("--send")
        self.assertEqual(code, 0, text)
        self.assertEqual([sorted(m["urlList"]) for m in Site.received], [[f"{self.site}/{p}" for p in "bcd"]])
        self.assertEqual((Site.received[0]["host"], Site.received[0]["keyLocation"]), (self.site[7:], f"{self.site}/{KEY}.txt"))
        self.assertIn("No changes", self.run_tool("--send")[1])
        self.publish(a="other text", b="new text", d="four")
        self.assertIn("less than ten minutes ago", self.run_tool("--send")[1])
        self.assertEqual(len(Site.received), 1)

    def test_unsuitable_addresses_are_not_used(self):
        self.publish(extra=f"https://example.com/x\n{self.site}/artis/\n{self.site}/old\n{self.site}/hidden\n{self.site}/missing\n", a="one")
        Site.pages["/old"] = (301, "/a")
        Site.pages["/hidden"] = (200, '<meta name="robots" content="noindex">')
        self.assertRegex(self.run_tool()[1], r"New: 1\n(.|\n)*Not used: 5\n(.|\n)*another host(.|\n)*noindex")

    def test_nothing_is_sent_without_a_valid_key(self):
        self.change()
        for key in ("", "short", "another-key-0123456789"):
            code, text = self.run_tool("--send", key=key)
            self.assertNotEqual(code, 0, text)
        self.assertEqual(Site.received, [])

    def test_nothing_is_sent_before_the_pages_are_remembered(self):
        self.assertIn("--remember first", self.run_tool("--send")[1])
        self.assertEqual(Site.received, [])

    def test_refused_pages_stay_on_the_list(self):
        self.change()
        Site.answer = 429
        code, text = self.run_tool("--send")
        self.assertNotEqual(code, 0)
        self.assertIn("too many requests", text)
        self.assertIn("3 addresses would be sent", self.run_tool()[1])


@unittest.skipUnless(BUILD, "needs a finished build: python _tools/test_tools.py _site")
class Faults(unittest.TestCase):
    """Each fault is put into a copy of the build; check_site.py must report it"""
    PAGE = "publication/2027-Dex.html"
    FAULTS = [
        ("publications.json", '"doi": "10.1016/', '"doi": "10.1017/', "different DOI"),
        ("publications.json", '"Jonathan Lee","Mykhailo Mykhailyshyn"', '"Mykhailo Mykhailyshyn","Jonathan Lee"', "different authors"),
        ("publications.bib", "year      = {2027}", "year      = {2026}", "different year"),
        ("publications.bib", "volume    = {104},", "volume    = {104,", "broken line"),
        ("publications.bib", "Dexterous Lifting of", "Dexterous & Lifting of", "without a backslash"),
        (PAGE, 'name="citation_volume" content="104"', 'name="citation_volume" content="14"', "different volume"),
        (PAGE, "/publication/mykhailyshyn2027dexterous.pdf", "/files/mykhailyshyn2027dexterous.pdf", "different PDF"),
        ("publication/2026-TOAST.html", 'name="citation_arxiv_id" content="2610.', 'name="citation_arxiv_id" content="2611.', "not marked in the same way"),
        ("publications.bib", "howpublished = {arXiv preprint}", "howpublished = {arXiv}", "different journal"),
        ("publication/mykhailyshyn2023finite.pdf", None, None, "the PDF is not in the same folder"),
        (PAGE, '"@type": "ScholarlyArticle",', '"@type": "ScholarlyArticle"', "structured data cannot be read"),
        (PAGE, '<link rel="canonical" href="', '<link rel="canonical" href="https://romanmykhailyshyn.github.io/cv/"><link rel="canonical" href="', "2 canonical addresses"),
        (PAGE, "/images/papers/mykhailyshyn2027dexterous-2.webp\" alt", "/images/papers/mykhailyshyn2027dexterous-1.webp\" alt", "picture is not on the page"),
        (PAGE, "/embed/EPyknf2_78Q", "/embed/EPyknf2_78q", "video is not on the page"),
        (PAGE, "/images/papers/mykhailyshyn2027dexterous-1.webp\",", "/images/papers/mykhailyshyn2027dexterous-9.webp\",", "different pictures"),
        (PAGE, "Why lifting straight up fails</h2>", "Another heading</h2>", "section is not on the page"),
        (PAGE, '<meta name="description"', '<meta name="robots" content="noindex"><meta name="description"', "redirect or noindex page"),
        (PAGE, "/publications/#topic-deformable", "/publications/#topic-other", "no such place on the page"),
        (PAGE, '/grasping-textiles/">', '/cv/">', "no link to the tutorial on the page"),
        ("llms.txt", "/vortex-gripper/)", "/cv/)", "is not on the Tutorials page or not in llms.txt"),
        ("grasping-textiles/index.html", '"@type": "TechArticle"', '"@type": "WebPage"', "does not name the tutorial"),
        ("cv/index.html", 'href="https://romanmykhailyshyn.github.io/talks/', 'href="https://romanmykhailyshyn.github.io/talk/', "broken link"),
        ("sitemap.txt", "publication/2027-Dex\n", "publication/2027-Dax\n", "page does not exist"),
        ("robots.txt", "Sitemap:", "User-agent: OAI-SearchBot\nDisallow: /publication/\n\nSitemap:", "OAI-SearchBot may not read"),
        ("llms.txt", "/publications.bib)", "/publications.bibtex)", "broken link"),
        ("NOTES.md", None, "draft", "must not be in the published site"),
        ("_drafts/notes.csv", None, "draft", "must not be in the published site"),
        (PAGE, None, None, "page does not exist"),
    ]

    def test_faults_are_found(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = pathlib.Path(folder) / "site"
            shutil.copytree(BUILD, copy)
            check = lambda: subprocess.run([sys.executable, str(TOOLS / "check_site.py"), str(copy)], capture_output=True, text=True, encoding="utf-8", timeout=60)
            r = check()
            self.assertEqual(r.returncode, 0, "the build itself has errors:\n" + r.stdout + r.stderr)
            for name, old, new, message in self.FAULTS:
                with self.subTest(file=name, fault=message):
                    path = copy / name
                    before = path.read_bytes() if path.exists() else None
                    if new is None:
                        path.unlink()
                    elif old is None:
                        path.parent.mkdir(exist_ok=True)
                        path.write_text(new, encoding="utf-8")
                    else:
                        text = before.decode("utf-8")
                        self.assertIn(old, text)
                        path.write_bytes(text.replace(old, new, 1).encode("utf-8"))
                    r = check()
                    path.unlink(missing_ok=True) if before is None else path.write_bytes(before)
                    self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                    self.assertIn(message, r.stdout)


if __name__ == "__main__":
    unittest.main()
