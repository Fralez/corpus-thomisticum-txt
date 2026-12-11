#!/usr/bin/env python3
"""Corpus Thomisticum -> NotebookLM-ready TXT service.

Fetches St. Thomas Aquinas's Latin works from https://www.corpusthomisticum.org/
(index: iopera.html), converts them to clean UTF-8 text, and serves them over a
small HTTP API or writes them to disk. Standard library only.

    python3 thomas.py serve                 # HTTP API on http://127.0.0.1:8000
    python3 thomas.py list                  # catalog of works
    python3 thomas.py export summa-theologiae
    python3 thomas.py export all            # whole opera omnia
See README.md.
"""
import argparse, html, io, json, os, re, ssl, sys, threading, time, unicodedata, zipfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

BASE = "https://www.corpusthomisticum.org/"
INDEX_PAGE = "iopera.html"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.environ.get("THOMAS_CACHE", os.path.join(HERE, "cache"))
USER_AGENT = "corpus-thomisticum-txt/1.0 (personal study tool; polite crawler)"
# NotebookLM / Gemini Notebook hard limit is 500,000 words per source; keep a margin.
DEFAULT_MAX_WORDS = 400_000
FETCH_WORKERS = 4
SSL_CTX = ssl.create_default_context()
if not SSL_CTX.cert_store_stats()["x509_ca"] and os.path.exists("/etc/ssl/cert.pem"):
    SSL_CTX.load_verify_locations("/etc/ssl/cert.pem")  # python.org macOS builds ship without CA certs
LINK_RE = re.compile(r"^https://www\.corpusthomisticum\.org/[a-z0-9]+\.html$")

SECTIONS = {  # anchor code on iopera.html -> authenticity label
    "OM": "authentic", "QD": "authentic", "OL": "authentic", "CP": "authentic",
    "CB": "authentic", "CL": "authentic", "DO": "documents",
    "OP": "probably authentic", "OD": "doubtful authenticity",
    "OF": "falsely attributed to Thomas (spurious)",
}
# Index groups whose sub-headings are books/parts of ONE work, not separate works.
SINGLE_WORK_GROUPS = {
    "Scriptum super Sententiis", "Summa contra Gentiles", "Summa Theologiae",
    "Quaestiones de quolibet", "Lectura Romana in primum Sententiarum Petri Lombardi",
}


# --------------------------------------------------------------------------- fetch

_fetch_lock = threading.Lock()
_last_fetch = [0.0]


def fetch(name):
    """Raw HTML of a site page (e.g. 'sth1001.html'), cached forever on disk."""
    path = os.path.join(CACHE_DIR, "html", name)
    if os.path.exists(path):
        with open(path, "rb") as f:
            return decode(f.read())
    data = None
    for attempt in range(4):
        with _fetch_lock:  # politeness: at most ~4 requests/second overall
            wait = _last_fetch[0] + 0.25 - time.time()
            if wait > 0:
                time.sleep(wait)
            _last_fetch[0] = time.time()
        try:
            with urlopen(Request(BASE + name, headers={"User-Agent": USER_AGENT}), timeout=60, context=SSL_CTX) as r:
                data = r.read()
            break
        except HTTPError as e:
            if e.code == 404:
                raise FileNotFoundError(BASE + name) from e
            err = e
        except (URLError, TimeoutError, ConnectionError) as e:
            err = e
        time.sleep(2 ** attempt)
    if data is None:
        raise IOError(f"could not fetch {BASE + name}: {err}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.{threading.get_ident()}.tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    try:
        os.replace(tmp, path)
    except OSError:  # Windows: another thread holds the copy it just saved open
        os.remove(tmp)
    return decode(data)


def decode(data):
    data = re.sub(rb"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", b"", data)  # stray NULs in some pages
    head = data[:2000].decode("ascii", "replace").lower()
    if "charset=utf-8" in head:
        return data.decode("utf-8", "replace")
    try:  # pages declare ISO-8859-1 but cp1252 is a superset of what they really use
        return data.decode("cp1252")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def prefetch(pages, log=None):
    """Download (into the cache) all pages not cached yet, a few at a time."""
    todo = [p for p in dict.fromkeys(pages) if not os.path.exists(os.path.join(CACHE_DIR, "html", p))]
    if not todo:
        return
    done = [0]

    def one(p):
        try:
            fetch(p)
        except Exception as e:  # missing pages are reported in the text itself
            print(f"  ! {p}: {e}", file=sys.stderr)
        done[0] += 1
        if log and (done[0] % 25 == 0 or done[0] == len(todo)):
            log(f"  fetched {done[0]}/{len(todo)} pages")

    with ThreadPoolExecutor(FETCH_WORKERS) as ex:
        list(ex.map(one, todo))


# --------------------------------------------------------------------------- catalog

def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", s)).split())


@lru_cache(maxsize=1)
def catalog():
    """Parse iopera.html into an ordered list of works.

    The index is a 2-column table: SPAN classes mark the hierarchy
    (uno = section/group, cuatro = work or book, cinco = sub-part, seisn = label
    or, in the spurious section, the real author), negra = Thomas's text,
    falsa = editor's note or text by someone else. Two blank rows end a block.
    """
    src = fetch(INDEX_PAGE).replace("\r", "")
    body = src[src.index('<A NAME="OM">') - 40:]
    works, by_key = [], {}
    sec = sec_title = group = author = cuatro = cinco = label = None
    blanks, pending_notes = 0, []

    def work_for(key, title):
        if key not in by_key:
            w = {"title": title, "section_code": sec, "section": sec_title.capitalize().replace("thomae", "Thomae"),
                 "group": group, "author": author or "Thomas de Aquino",
                 "authenticity": SECTIONS[sec], "parts": []}
            by_key[key] = w
            works.append(w)
        return by_key[key]

    for row in re.findall(r"<TR>(.*?)</TR>", body, re.S):
        if re.fullmatch(r'\s*<TH COLSPAN="2">&nbsp;</TH>\s*', row):
            blanks += 1
            continue
        if blanks >= 2:
            cuatro = cinco = label = None
        blanks = 0
        for anchor, cls, href, text in re.findall(
                r'(?:<A NAME="(\w+)">)?<SPAN CLASS="(\w+)">(?:<A HREF="([^"]*)"[^>]*>)?(.*?)</SPAN>', row, re.S):
            text = clean(text)
            if anchor:
                sec, sec_title = anchor, None
            if cls == "uno":
                if sec_title is None:
                    sec_title, group = text, None
                else:
                    group = text
                author = cuatro = cinco = label = None
            elif cls == "cuatro":
                cuatro, cinco, label = text, None, None
            elif cls == "cinco":
                cinco, label = text, None
            elif cls == "seisn":
                if sec == "OF":
                    author = "Unknown author" if text == "Ignoti Auctoris" else text
                    cuatro = cinco = label = None
                else:
                    label = text
            elif cls in ("negra", "falsa") and href and LINK_RE.match(href):
                part = {"page": href[len(BASE):], "label": text, "extra": cls == "falsa"}
                if group in SINGLE_WORK_GROUPS:
                    if group == "Quaestiones de quolibet":
                        part["path"] = [text]
                    else:
                        part["path"] = [x for x in (cuatro, cinco, label, text) if x]
                    w = work_for((sec, group), group)
                elif cuatro or cinco:
                    part["path"] = [x for x in (cinco if cuatro else None, label, text) if x]
                    w = work_for((sec, group, author, cuatro or cinco), cuatro or cinco)
                elif cls == "falsa" and text.startswith("Nota editoris"):
                    pending_notes.append(dict(part, path=[text]))
                    continue
                elif cls == "falsa" and works and works[-1]["group"] == group and works[-1]["section_code"] == sec:
                    part["path"] = [x for x in (label, text) if x]
                    w = works[-1]
                else:
                    part["path"] = [text]
                    w = work_for((sec, group, author, href), text)
                w["parts"].extend(pending_notes)
                pending_notes = []
                w["parts"].append(part)

    for w in works:
        if w["group"] == "Quaestiones de quolibet":  # index lists them in two interleaved columns
            w["parts"].sort(key=lambda p: p["page"])
    # stable, human-readable ids; a repeated title gets its group/author appended
    ids = set()
    for w in works:
        wid = slugify(w["title"])
        if wid in ids:
            wid += "--" + slugify(w["author"] if w["section_code"] == "OF" else w["group"] or w["section"])
        while wid in ids:
            wid += "-2"
        ids.add(wid)
        w["id"] = wid
    return works


def get_work(wid):
    return next((w for w in catalog() if w["id"] == wid), None)


def work_summary(w):
    return {k: w[k] for k in ("id", "title", "section_code", "section", "group", "author", "authenticity")} | {
        "pages": sum(not p["extra"] for p in w["parts"]),
        "extra_pages": sum(p["extra"] for p in w["parts"]),
        "source_url": BASE + main_page(w)}


def main_page(w):
    return next((p["page"] for p in w["parts"] if not p["extra"]), w["parts"][0]["page"])


def sections():
    out = {}
    for w in catalog():
        s = out.setdefault(w["section_code"], {"code": w["section_code"], "title": w["section"],
                                               "authenticity": w["authenticity"], "works": 0})
        s["works"] += 1
    return list(out.values())




def select_works(ids=None, section_codes=None):
    """Works by id list and/or section codes (catalog order). Raises KeyError on unknown ids/codes."""
    works = catalog()
    if section_codes:
        bad = set(section_codes) - set(SECTIONS)
        if bad:
            raise KeyError(f"unknown section(s): {', '.join(sorted(bad))}")
        works = [w for w in works if w["section_code"] in section_codes]
    if ids:
        bad = [i for i in ids if not get_work(i)]
        if bad:
            raise KeyError(f"unknown work id(s): {', '.join(bad)}")
        works = [w for w in works if w["id"] in ids]
    return works


# --------------------------------------------------------------------------- HTML -> text

HEADING_LEVEL = {"A": 3, "B": 3, "C": 4, "D": 5}  # other single-letter classes (E, F, G...) -> 6


class PageText(HTMLParser):
    """Turns one corpusthomisticum.org text page into plain-text blocks.

    Keeps headings (as Markdown '#'), paragraphs, and each paragraph's canonical
    reference, e.g. '[I q. 1 a. 1 co.] Respondeo dicendum...'. Drops navigation,
    scripts, images, the site's internal paragraph numbers and the copyright footer.
    """
    SKIP = {"script", "style", "head", "title", "address", "select", "form", "noscript"}
    BLOCK = {"p", "div", "li", "ul", "ol", "tr", "table", "blockquote", "dd", "dt",
             "h1", "h2", "h3", "h4", "h5", "h6", "hr"}
    HIDDEN_DIVS = {"uno", "tres"}  # site title, work title, authenticity tag (we print our own)
    DELETED = {"t", "f", "g", "n", "x"}  # autograph markup: words Thomas deleted (legend on spdn.html)

    def __init__(self, notes=False):
        super().__init__(convert_charrefs=True)
        self.blocks, self.buf, self.divs, self.spans = [], [], [], []
        self.skip, self.edition, self.notes, self.carry = 0, "", notes, ""

    def hidden(self):
        return self.skip or any(c in self.HIDDEN_DIVS for c in self.divs)

    def flush(self, prefix=""):
        lines = (" ".join(l.split()) for l in "".join(self.buf).split("\n"))
        text = "\n".join(l for l in lines if l)
        self.buf = []
        if re.fullmatch(r"\[.*\]", text):  # reference whose text sits in the next block (e.g. a centered poem)
            self.carry = text + " "
        elif text and prefix:
            self.blocks.append(prefix + text)
        elif text:
            self.blocks.append(self.carry + text)
            self.carry = ""

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag == "br":
            if self.spans and self.spans[-1][0] == "tres":
                self.edition += " "
            self.buf.append("\n")
        elif tag == "span":
            a = dict(attrs)
            self.spans.append(((a.get("class") or "").lower(), len(self.buf), a.get("title")))
        elif tag in self.BLOCK:
            self.flush()
            if tag == "div":
                self.divs.append(dict(attrs).get("class") or "")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag == "span" and self.spans:
            cls, pos, title = self.spans.pop()
            text = " ".join("".join(self.buf[pos:]).split())
            if cls == "nota" and title and self.notes:  # editor's apparatus, shown on mouse-over on the site
                self.buf.append(f" \u27e8nota: {' '.join(title.split())}\u27e9")
            if re.match(r"\[\d+\]", text):  # paragraph reference: drop the site's internal number
                ref = re.sub(r"^\[\d+\]\s*", "", text)
                self.buf[pos:] = [f"[{ref}] " if ref else ""]
            elif cls in self.DELETED and text:
                self.buf[pos:] = [f" \u27e8deleted: {text}\u27e9 "]
        elif tag in self.BLOCK:
            if tag == "div" and self.divs:
                cls = self.divs.pop()
                if self.hidden() or cls in self.HIDDEN_DIVS:
                    self.buf = []
                    return
                if re.fullmatch(r"[A-Z]", cls):
                    return self.flush("#" * HEADING_LEVEL.get(cls, 6) + " ")
            if not self.hidden():
                self.flush()

    def handle_data(self, data):
        if self.spans and self.spans[-1][0] == "tres":
            self.edition += data  # edition statement in the page header
        elif not self.hidden():
            self.buf.append(re.sub(r"\s", " ", data))  # only <BR> makes a line break

    def close(self):
        super().close()
        if not self.hidden():
            self.flush()


@lru_cache(maxsize=None)
def page_blocks(page, notes=False):
    p = PageText(notes)
    p.feed(fetch(page))
    p.close()
    return tuple(p.blocks), " ".join(p.edition.split())


# --------------------------------------------------------------------------- rendering

EXTRA_MARK = "[NOT BY THOMAS / EDITORIAL: editor's note, continuation or insertion by another author]"


def work_chunks(w, extras=False, seen=None):
    """Text chunks (page headers + paragraphs) of a work, and its editions: the distinct
    edition statements of its own pages, in order. When the pages come from different
    editions (e.g. the Summa's Leonine volumes), each page header names its own.

    `seen` (page -> work title) skips pages already emitted by another work in a bundle."""
    parts = [p for p in w["parts"] if extras or not p["extra"]]
    prefetch([p["page"] for p in parts])
    loaded = {}
    for p in parts:
        try:
            loaded[p["page"]] = page_blocks(p["page"], extras)
        except FileNotFoundError:
            pass
    editions = list(dict.fromkeys(loaded[p["page"]][1] for p in parts
                                  if not p["extra"] and p["page"] in loaded and loaded[p["page"]][1]))
    per_page = len({ed for _, ed in loaded.values()}) > 1
    chunks = []
    for p in parts:
        head = "## " + (EXTRA_MARK + " " if p["extra"] else "") + " > ".join(p["path"])
        head += f"\n(Source: {BASE}{p['page']})"
        if p["page"] not in loaded:
            chunks.append(head + "\n\n(This page could not be retrieved from corpusthomisticum.org.)")
            continue
        blocks, ed = loaded[p["page"]]
        if per_page and ed:
            head += f"\n(Edition: {ed})"
        if seen is not None and p["page"] in seen:
            chunks.append(head + f"\n\n(Same text as given under «{seen[p['page']]}» elsewhere in this export; see 00_index.txt.)")
            continue
        if seen is not None:
            seen[p["page"]] = w["title"]
        chunks.append(head)
        chunks.extend(blocks)
    return chunks, editions


def work_header(w, editions, continued=False):
    author = ("Thomas Aquinas (S. Thomas de Aquino)" if w["section_code"] != "OF"
              else f"{w['author']} (falsely attributed to Thomas Aquinas)")
    lines = ["=" * 72, f"# {w['title']}" + (" (continued)" if continued else ""),
             f"Author: {author}",
             f"Section: {w['section']}" + (f" > {w['group']}" if w["group"] else "") + f" [{w['authenticity']}]",
             "Language: Latin"]
    if len(editions) == 1:
        lines.append(f"Edition: {editions[0]}")
    elif editions:
        lines.append("Editions (the pages of this work come from several; each page below names its own):")
        lines += [f"- {e}" for e in editions]
    lines += [f"Source: Corpus Thomisticum, ed. Enrique Alarcón, {BASE}{main_page(w)}",
              "Reference format: [canonical reference] text, e.g. [I q. 1 a. 1 co.]", "=" * 72]
    return "\n".join(lines)


def pack(groups, max_words):
    """Split works into files of at most ~max_words words (NotebookLM's per-source limit).

    groups: list of lists of (work, chunks, editions); groups are never mixed in a file.
    A work that fits in one file is never split; bigger works are split between paragraphs.
    Returns files as lists of segments {work, editions, chunks, cont}."""
    files = []
    for group in groups:
        cur, n = [], 0
        for w, chunks, eds in group:
            counts = [len(c.split()) for c in chunks]
            if cur and n + sum(counts) > max_words and sum(counts) <= max_words:
                files.append(cur)
                cur, n = [], 0
            seg, cont, head = None, False, None
            for c, k in zip(chunks, counts):
                if cur and n + k > max_words:
                    files.append(cur)
                    cur, n, seg, cont = [], 0, None, True
                if seg is None:
                    seg = {"work": w, "editions": eds, "chunks": [], "cont": cont}
                    cur.append(seg)
                    if cont and head and not c.startswith("## "):  # say where we are in the work
                        first, _, rest = head.partition("\n")
                        seg["chunks"].append(f"{first} (continued)\n{rest}")
                if c.startswith("## "):
                    head = c
                seg["chunks"].append(c)
                n += k
        if cur:
            files.append(cur)
    return files


def render_file(segs, title, idx, total):
    contents = "; ".join(s["work"]["title"] + (" (continued)" if s["cont"] else "") for s in segs)
    out = [f"{title}\nFile {idx} of {total}. Contents: {contents}"]
    for s in segs:
        out.append(work_header(s["work"], s["editions"], s["cont"]))
        out.extend(s["chunks"])
    return "\n\n".join(out) + "\n"


def export_work(w, extras=False, max_words=DEFAULT_MAX_WORDS):
    """NotebookLM-ready files for one work: [(filename, text)]."""
    chunks, eds = work_chunks(w, extras)
    files = pack([[(w, chunks, eds)]], max_words)
    title = f"Corpus Thomisticum: {w['title']} (Thomas Aquinas, Latin text)"
    names = [f"{w['id']}.txt"] if len(files) == 1 else [f"{w['id']}_part{i:02d}.txt" for i in range(1, len(files) + 1)]
    return [(n, render_file(f, title, i, len(files))) for i, (n, f) in enumerate(zip(names, files), 1)]


def export_bundle(works, extras=False, max_words=DEFAULT_MAX_WORDS, log=None):
    """Several works (default: the opera omnia) packed into as few NotebookLM-ready files as
    possible, one section per file, plus 00_index.txt. Returns [(filename, text)]."""
    prefetch([p["page"] for w in works for p in w["parts"] if extras or not p["extra"]], log=log)
    seen, groups = {}, {}
    for w in works:
        chunks, eds = work_chunks(w, extras, seen)
        groups.setdefault(w["section_code"], []).append((w, chunks, eds))
    files = pack(list(groups.values()), max_words)
    out, index, counter = [], [], {}
    title = "Corpus Thomisticum: S. Thomae de Aquino Opera omnia (Latin text)"
    for i, segs in enumerate(files, 1):
        w0 = segs[0]["work"]
        k = counter[w0["section_code"]] = counter.get(w0["section_code"], 0) + 1
        name = f"{i:02d}_{w0['section_code']}_{slugify(w0['section'])}_{k}.txt"
        text = render_file(segs, title, i, len(files))
        out.append((name, text))
        index.append(f"{name}  ({len(text.split()):,} words)\n" + "\n".join(
            f"    - {s['work']['title']}" + (" (continued)" if s["cont"] else "") +
            f"  [id: {s['work']['id']}; {s['work']['authenticity']}]" for s in segs))
    head = (f"{title}\nIndex of the files in this export ({len(out)} text files). "
            f"Source: Corpus Thomisticum, ed. Enrique Alarcón, {BASE}{INDEX_PAGE}\n"
            + ("Includes editor's notes and texts by other authors, marked " + EXTRA_MARK
               if extras else "Only texts by (or attributed to) Thomas; editor's notes and continuations by other authors are omitted.") + "\n")
    return [("00_index.txt", head + "\n" + "\n\n".join(index) + "\n")] + out


def zip_bytes(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files:
            z.writestr(name, text.encode("utf-8"))
    return buf.getvalue()


# --------------------------------------------------------------------------- HTTP API

HELP = """Corpus Thomisticum TXT service - Latin works of St. Thomas Aquinas as NotebookLM-ready text.

GET /sections                       sections of the opera omnia (JSON)
GET /works[?q=...&section=OM]       catalog of works (JSON)
GET /works/{id}                     one work: metadata, parts, word count (JSON)
GET /works/{id}.txt                 the whole work as one UTF-8 text file
GET /works/{id}.txt?part=N          part N of the work, sized for NotebookLM
GET /works/{id}.zip                 the work as NotebookLM-ready text files (zip)
GET /opera-omnia.zip                the whole corpus as NotebookLM-ready text files (zip)
        ?sections=OM,QD   ?works=id1,id2   (restrict the bundle)
Common options: extras=1 (include editor's notes and continuations by other authors),
                max_words=N (file size limit, default 400000; NotebookLM's limit is 500000)
See README.md for details.
"""


class Handler(BaseHTTPRequestHandler):
    server_version = "CorpusThomisticumTXT/1.0"

    def send(self, code, body, ctype="application/json; charset=utf-8", filename=None, attach=False):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False, indent=2)
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        if filename:
            self.send_header("Content-Disposition",
                             f"{'attachment' if attach else 'inline'}; filename=\"{filename}\"")  # ids are ASCII slugs
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        url = urlsplit(self.path)
        q = {k: v[-1] for k, v in parse_qs(url.query).items()}
        path = url.path.rstrip("/") or "/"
        try:
            extras = q.get("extras", "0").lower() in ("1", "true", "yes")
            max_words = int(q.get("max_words", DEFAULT_MAX_WORDS))
            if not 1000 <= max_words <= 500_000:
                raise ValueError("max_words must be between 1000 and 500000")
            self.route(path, q, extras, max_words)
        except ValueError as e:
            self.send(400, {"error": str(e)})
        except KeyError as e:
            self.send(404, {"error": e.args[0], "hint": "GET /works lists valid ids, GET /sections valid codes"})
        except (IOError, OSError) as e:
            self.send(502, {"error": f"upstream site error: {e}"})

    def route(self, path, q, extras, max_words):
        if path == "/":
            return self.send(200, HELP, "text/plain; charset=utf-8")
        if path == "/sections":
            return self.send(200, sections())
        if path == "/works":
            ws = catalog()
            if q.get("section"):
                ws = select_works(section_codes={q["section"].upper()})
            if q.get("q"):
                needle = slugify(q["q"])
                ws = [w for w in ws if needle in w["id"] or needle in slugify(w["group"] or "")]
            return self.send(200, [work_summary(w) for w in ws])
        if path == "/opera-omnia.zip":
            ids = [i for i in q.get("works", "").split(",") if i]
            codes = {c.upper() for c in q.get("sections", "").split(",") if c}
            files = export_bundle(select_works(ids, codes), extras, max_words, log=self.log_message)
            return self.send(200, zip_bytes(files), "application/zip", "opera-omnia.zip", attach=True)
        m = re.fullmatch(r"/works/([a-z0-9-]+?)(\.txt|\.zip)?", path)
        if not m:
            raise KeyError(f"no such endpoint: {path}")
        w = get_work(m[1])
        if not w:
            raise KeyError(f"unknown work id: {m[1]}")
        if m[2] == ".zip":
            return self.send(200, zip_bytes(export_work(w, extras, max_words)), "application/zip",
                             f"{w['id']}.zip", attach=True)
        if m[2] == ".txt":
            files = export_work(w, extras, max_words if "part" in q else 10 ** 12)
            if "part" in q:
                n = int(q["part"])
                if not 1 <= n <= len(files):
                    raise ValueError(f"part must be between 1 and {len(files)}")
                return self.send(200, files[n - 1][1], "text/plain; charset=utf-8", files[n - 1][0])
            return self.send(200, files[0][1], "text/plain; charset=utf-8", f"{w['id']}.txt")
        files = export_work(w, extras, max_words)
        return self.send(200, work_summary(w) | {
            "words": sum(len(t.split()) for _, t in files),
            "editions": work_chunks(w)[1],
            "notebooklm_files": [n for n, _ in files],
            "parts": [{"label": " > ".join(p["path"]), "url": BASE + p["page"], "extra": p["extra"]}
                      for p in w["parts"]]})


def serve(host, port):
    catalog()  # fail fast if the index cannot be read
    httpd = ThreadingHTTPServer((host, port), Handler)
    print(f"Corpus Thomisticum TXT service on http://{host}:{port}/  ({len(catalog())} works)", flush=True)
    httpd.serve_forever()


# --------------------------------------------------------------------------- CLI

def write_files(files, out):
    os.makedirs(out, exist_ok=True)
    for name, text in files:
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(text)
        print(f"  {os.path.join(out, name)}  ({len(text.split()):,} words)")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Corpus Thomisticum -> NotebookLM-ready TXT")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve", help="run the HTTP API")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8000)
    s = sub.add_parser("list", help="list works")
    s.add_argument("--section")
    s = sub.add_parser("export", help="write TXT files to disk")
    s.add_argument("works", nargs="*", help="work ids, or 'all' for the opera omnia")
    s.add_argument("--sections", default="", help="comma-separated section codes, e.g. OM,QD")
    s.add_argument("--bundle", action="store_true", help="pack the selected works together (implied by 'all'/--sections)")
    s.add_argument("--extras", action="store_true", help="include editor's notes and texts by other authors")
    s.add_argument("--max-words", type=int, default=DEFAULT_MAX_WORDS)
    s.add_argument("--out", default="output")
    s = sub.add_parser("fetch", help="download pages into the cache (all works if none given)")
    s.add_argument("works", nargs="*")
    a = ap.parse_args(argv)

    if a.cmd == "serve":
        return serve(a.host, a.port)
    if a.cmd == "list":
        for w in select_works(section_codes={a.section.upper()} if a.section else None):
            print(f"{w['id']:58} {w['section_code']}  {w['title']}")
        return
    if a.cmd == "fetch":
        ws = select_works(a.works)
        return prefetch([p["page"] for w in ws for p in w["parts"]], log=print)
    # export
    codes = {c.upper() for c in a.sections.split(",") if c}
    ids = [i for i in a.works if i != "all"]
    if not (ids or codes or "all" in a.works):
        ap.error("export: give work ids, 'all', or --sections")
    works = select_works(ids, codes)
    if "all" in a.works or codes or a.bundle:
        write_files(export_bundle(works, a.extras, a.max_words, log=print), os.path.join(a.out, "opera-omnia" if not ids else "bundle"))
    else:
        for w in works:
            write_files(export_work(w, a.extras, a.max_words), a.out)


if __name__ == "__main__":
    try:
        main()
    except KeyError as e:
        sys.exit(f"error: {e.args[0]}")
    except KeyboardInterrupt:  # Ctrl+C stops the server without a traceback
        sys.exit(0)
