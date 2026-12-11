# Implementation report: Corpus Thomisticum → TXT service

Date: 2026-12-10. Status: **working and tested**.

## 1. What you have

| Path | What it is |
|---|---|
| `thomas.py` | The service: catalog, downloader + cache, HTML→text converter, NotebookLM packing, HTTP API, CLI (~650 lines, Python standard library only) |
| `README.md` | How to install and run it, API reference, examples, upload instructions |
| `WORKS.md` | All 201 works: id, title, English name for the known ones, size, files needed |
| `test_thomas.py` | Self-checks (`python3 test_thomas.py`) |
| `make_works_md.py` | Rebuilds `WORKS.md` from the catalog, with word and file counts (`python3 make_works_md.py`) |
| `cache/html/` | Created on first use: the pages downloaded from the site (all 656 + index: ~95 MB). Not in the repository |
| `output/` | Created by `thomas.py export`. The whole corpus is `00_index.txt` + 37 text files, 11.2 M words, 71 MB. Not in the repository |

Quick start: `python3 thomas.py serve`, then open `http://127.0.0.1:8000/`. Step-by-step
instructions for macOS, Windows and Linux are in README.md.

## 2. Decisions I made (change any of them on request)

### Stack
- **Python 3, standard library only** (`http.server`, `urllib`, `html.parser`, `zipfile`).
  Nothing to install, one file to read. The API is a plain threaded HTTP server bound to
  `127.0.0.1` (local use; pass `--host 0.0.0.0` to expose it on your network).

### API shape
REST-style GETs, so a browser, `curl` or a script can use it:
`/works` (catalog, filterable), `/works/{id}` (metadata), `/works/{id}.txt` (whole work or
`?part=N`), `/works/{id}.zip` (NotebookLM-ready parts), `/opera-omnia.zip` (everything, or a
selection via `?sections=` / `?works=`), `/sections`. Options: `extras=1` and `max_words=N`.
Errors are JSON with 400/404/502. Full reference in README.md.

A CLI mirrors it (`list`, `export`, `fetch`, `serve`), because for the whole corpus writing
files to disk is the most practical route.

### What counts as a "work"
The site's index (`iopera.html`) is a two-column table whose styling classes encode the
hierarchy. I parse it into 201 works with these rules:
- A heading for a single work (e.g. *De veritate*, *Sententia libri Ethicorum*) groups its
  page links into one work.
- A link directly under a group heading is a work by itself (e.g. *De ente et essentia*,
  each sermon, each Pauline epistle from Galatians on).
- Five groups are single works split into books or parts on the index: *Scriptum super
  Sententiis*, *Summa contra Gentiles*, *Summa Theologiae*, *Quaestiones de quolibet*,
  *Lectura Romana*. Their sub-headings become sections inside the work.
- In the spurious section, the author headings (e.g. *Thomas de Sutton*) become each work's author.
- Ids are slugs of the Latin title (`summa-theologiae`, `de-ente-et-essentia`). When a
  title repeats, the later ones get a suffix (`super-matthaeum--petrus-de-scala`).
- The *Quaestiones de quolibet* are listed in two interleaved columns on the site. I put
  them back in order I–XII.

### Output format (for Gemini Notebook / NotebookLM)
- UTF-8 `.txt`. Headings in Markdown (`#`), one paragraph per block, a blank line between blocks.
- Each paragraph starts with its **canonical reference**, e.g. `[Iª q. 2 a. 3 co.]`. The
  site's internal paragraph numbers are dropped. NotebookLM's citations then point to
  standard references.
- Each file and each work starts with a header: title, author, section, authenticity,
  edition statement from the site, and source URL. Each page starts with its position in the
  work and its source URL. 11 works mix editions across their pages (e.g. the *Summa*'s nine
  Leonine volumes, *De veritate*'s Leonine and Turin pages): their header lists every edition
  and each page names its own.
- **Size limit:** Google's limit is 500,000 words per source. Files default to **400,000**
  (`max_words` to change), leaving a margin because NotebookLM may count words differently.
  A work that fits in one file is never split. Larger works (*Scriptum*, *Summa
  Theologiae*: 5 files each) are split between paragraphs, and each continuation file
  repeats the header and the current section heading with "(continued)".
- **Opera omnia bundling:** works are packed in index order into as few files as possible,
  **never mixing sections**. The result is 37 files, under the 50-source limit of a free
  notebook. Since sections never share a file, files 01–29 are exactly the authentic works
  (checked: byte-identical to an authentic-only export apart from the "File i of N" line).

### What is included by default
- The plain `/opera-omnia.zip` includes all ten sections, like the site's own *Opera
  omnia* page, spurious works included. Every work is labelled (`[authentic]`,
  `[probably authentic]`, `[doubtful authenticity]`, `[falsely attributed ...]`) and the
  spurious ones name their real author.
- **Excluded unless `extras=1`:** editor's notes (*Nota editoris*), continuations and
  insertions by other authors (e.g. Peter of Auvergne's completion of the *Politics*
  commentary, Ptolemy of Lucca's of *De regno*), and the editor's text-critical notes
  (shown on mouse-over on the site; output as `⟨nota: ...⟩`). With extras the export is
  39 files, 11.6 M words, and every non-Thomas page is labelled
  `[NOT BY THOMAS / EDITORIAL ...]`.
- In the autograph fragments, words Thomas deleted are kept but marked `⟨deleted: ...⟩`,
  so they don't read as final text.
- In a bundle, a page that belongs to two works (a few appear twice on the index) is
  written once. The second occurrence points to the first.

### Fetching
- Each page is downloaded once and cached forever in `cache/html/`. To refresh, delete the
  folder (or one file). The full download took 275 s.
- Politeness: at most ~4 requests/second overall, 4 parallel workers, retries with backoff,
  and a descriptive User-Agent. The site has no robots.txt.
- Pages are decoded as cp1252 (a superset of the declared ISO-8859-1). Stray NUL bytes
  found in 95 pages (mostly the spurious section) are removed.
- The python.org build of Python for macOS ships without CA certificates (HTTPS fails).
  The code falls back to macOS's `/etc/ssl/cert.pem`, so TLS is still verified.
  Running `Install Certificates.command` from the Python folder would also fix it.

## 3. How I verified it

- `python3 test_thomas.py`: converter (references, headings, verse line breaks, deleted
  words, editor notes, edition line), packing (splits, continuation headers, sections never
  mixed), catalog invariants (unique ids, Quodlibet order, extras flagged). All pass.
- **No referenced paragraph lost:** for all 656 pages I compared the references in the
  HTML with those in the output. All 93,045 are present. (This check found one real bug, a
  reference before a centered poem being dropped, which is fixed.)
- **No text lost:** per-page word counts, HTML against output. The only differences are
  punctuation spacing from removed italics tags.
- Manual reading of samples from every section: *Summa*, *Scriptum*, quodlibets, Catena,
  Tabula Ethicorum, sermons, hymns, editor's notes, autograph fragments, spurious works.
- **HTTP API end to end** with `curl`: every endpoint, `HEAD`, filters, `part`, `max_words`,
  `extras`, all error codes, unknown paths (no path traversal: ids are looked up in the
  catalog, never used as file paths). The cold-cache path was checked too: a deleted cached
  page was re-downloaded byte-identical and served.
- Timing from cache: whole-corpus export to disk 6 s; `/opera-omnia.zip` 7.5 s (22 MB).
  A single work is instant.

## 4. Known limitations

- **Copyright / terms.** The texts are medieval, but the site states for its digital edition
  "© Fundación Tomás de Aquino ... Iura omnia asservantur" (all rights reserved). Downloading
  for your own study notebook is the normal use. **Don't republish the generated files.** Some
  texts carry third-party edition notices (e.g. *Lectura Romana* © PIMS Toronto 2006), kept in
  the text.
- **Not included, because the site has no text for them:** index entries without a link
  (a few sermons, *Rigans montes* "reportatio altera", Albert's lectures on Dionysius except
  two fragments) and items that link only to archive.org scans. Among those: the
  **Supplementum of the *Summa Theologiae*** (completed after Thomas's death; the site credits Fr. Rainaldus Romanus) and the first
  drafts of the *Summa contra Gentiles*.
- **Site changes.** The catalog is parsed from the site's index layout. If the site
  restructures its index, the parser needs adjusting. Because pages are cached, a site
  change only affects re-downloads.
- **Cache never expires.** The Corpus Thomisticum changes rarely, but corrections there
  won't appear here until you delete `cache/`.
- **Heading levels** follow the site's styling classes (book, chapter, question, article),
  so their depth is not perfectly uniform across works. Some pages also repeat their
  subtitle just before an equivalent heading. This is cosmetic.
- **Latin only.** The site has no translations. The English names in WORKS.md are
  documentation, not searchable in the API (`?q=` matches Latin ids and group names).
- **Platforms.** Tested on macOS with Python 3.9 to 3.13, and on Linux in the Codespaces
  image (Debian 13, Python 3.15), with identical output. Windows is not tested, but the code
  uses only portable standard-library calls and writes all text as UTF-8.
- `/opera-omnia.zip` builds the zip in memory on each request (~22 MB, ~7 s). That is fine
  for personal use. Use the CLI for repeated exports.

## 5. Possible next steps (not done)

- English-name search in `/works?q=`.
- Finer splitting (e.g. one file per question of the *Summa*) for notebooks that prefer
  many small sources (paid plans allow more sources).
- A `Dockerfile` or a launchd job if you want the service always running.
