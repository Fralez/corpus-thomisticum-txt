<p align="center">
  <a href="https://www.corpusthomisticum.org/iopera.html"><img src="https://www.corpusthomisticum.org/icons/osma210.jpg" width="252" height="210" alt="Thomas Aquinas in an illuminated initial of a 1464 manuscript of the Summa Theologiae (Burgo de Osma, Biblioteca del Cabildo, cod. 3B)"></a><br>
  <sub><i>Thomas Aquinas in a manuscript of the</i> Summa Theologiae <i>copied in 1464, at the prologue of the Prima Secundae.<br>
  Burgo de Osma, Biblioteca del Cabildo, cod. 3B. Image from the <a href="https://www.corpusthomisticum.org/iopera.html">Corpus Thomisticum</a>.</i></sub>
</p>

# Corpus Thomisticum → TXT service

A small HTTP API (plus a command line) that downloads the Latin works of
St. Thomas Aquinas from the [Corpus Thomisticum](https://www.corpusthomisticum.org/iopera.html)
and turns them into clean UTF-8 `.txt` files ready to upload as sources to
**Gemini Notebook / NotebookLM**.

- One file `thomas.py`, Python 3.9+, **standard library only**: nothing to install besides Python.
- 201 works in the catalog (about 11.2 million words), from the *Summa Theologiae* down to single sermons and prayers.
- Each output file stays under NotebookLM's **500,000-words-per-source** limit (default cap 400,000).
- The complete *opera omnia* fits in **37 text files** (+1 index file), within the 50-source
  limit of a free notebook. Thomas's authentic works alone are files 01–29.

The full list of works and their ids is in **[WORKS.md](WORKS.md)**. How it works, and why,
is in [REPORT.md](REPORT.md).

> This repository contains only the code. The texts are downloaded from the Corpus Thomisticum
> when you ask for them: see [About the texts](#7-about-the-texts).

## Contents

1. [Install and run it on your computer](#1-install-and-run-it-on-your-computer)
   - [macOS](#macos) · [Windows 10 / 11](#windows-10--11) · [Linux](#linux)
   - [Good to know](#good-to-know)
   - [Or let GitHub do it (no Python needed)](#or-let-github-do-it-no-python-needed)
   - [Or run the API on GitHub Codespaces (free, in your browser)](#or-run-the-api-on-github-codespaces-free-in-your-browser)
2. [Endpoints](#2-endpoints)
   - [Section codes](#section-codes)
3. [Examples](#3-examples)
4. [Command line (no server needed)](#4-command-line-no-server-needed)
5. [What the text files look like](#5-what-the-text-files-look-like)
6. [Uploading to Gemini Notebook / NotebookLM](#6-uploading-to-gemini-notebook--notebooklm)
7. [About the texts](#7-about-the-texts)
8. [License](#8-license)

Also: [all works and their ids, by section](WORKS.md) · [implementation report](REPORT.md)

---

## 1. Install and run it on your computer

All you need is **Python 3.9 or newer**. There are no packages to install.

### macOS

1. Open **Terminal**: press ⌘ Space, type `Terminal`, press Return.
2. Check that Python is there:
   ```bash
   python3 --version
   ```
   If it prints `Python 3.9` or higher, go on. If macOS offers to install the
   "command line developer tools" instead, click **Install**: they include Python 3 and Git.
   You can also install the latest Python from [python.org/downloads](https://www.python.org/downloads/)
   or with Homebrew (`brew install python`).
3. Get the code:
   ```bash
   git clone https://github.com/Fralez/corpus-thomisticum-txt.git
   cd corpus-thomisticum-txt
   ```
   Without Git: on this GitHub page click **Code → Download ZIP**, open the zip in your
   Downloads folder if it was not unpacked already, then `cd ~/Downloads/corpus-thomisticum-txt-main`.
4. Start the service:
   ```bash
   python3 thomas.py serve
   ```
5. Open <http://127.0.0.1:8000/> in your browser. You should see a short help page.
6. To stop the service, go back to Terminal and press **Ctrl+C**.

### Windows 10 / 11

1. Install Python: download the **Python install manager** from
   [python.org/downloads](https://www.python.org/downloads/) and run it (the Microsoft Store
   has the same app, "Python Install Manager"). If it asks to add a folder to your PATH,
   answer yes. With the classic Python installer instead, tick **Add python.exe to PATH** on
   its first screen.
2. Get the code: on this GitHub page click **Code → Download ZIP**. In your Downloads folder,
   right-click the zip → **Extract All…** → **Extract**.
   (With Git: `git clone https://github.com/Fralez/corpus-thomisticum-txt.git`.)
3. In File Explorer, open the extracted folder until you see the file `thomas.py`. Click the
   address bar, type `powershell` and press Enter: a PowerShell window opens in that folder.
4. Check that Python is there:
   ```powershell
   py --version
   ```
   It should print `Python 3.9` or higher. If `py` is not found, use `python` instead of `py`
   in all the commands below.
5. Start the service:
   ```powershell
   py thomas.py serve
   ```
6. Open <http://127.0.0.1:8000/> in your browser. You should see a short help page.
7. To stop the service, go back to PowerShell and press **Ctrl+C**.

### Linux

1. Open a terminal.
2. Check that Python is there:
   ```bash
   python3 --version
   ```
   Most distributions include it. If not, install it: `sudo apt install python3`
   (Debian, Ubuntu, Mint), `sudo dnf install python3` (Fedora), `sudo pacman -S python` (Arch).
3. Get the code:
   ```bash
   git clone https://github.com/Fralez/corpus-thomisticum-txt.git
   cd corpus-thomisticum-txt
   ```
   Without Git: click **Code → Download ZIP** on this page, then
   `unzip corpus-thomisticum-txt-main.zip && cd corpus-thomisticum-txt-main`.
4. Start the service:
   ```bash
   python3 thomas.py serve
   ```
5. Open <http://127.0.0.1:8000/> in your browser. You should see a short help page.
6. To stop the service, go back to the terminal and press **Ctrl+C**.

### Good to know

- **On Windows, type `py` wherever this page says `python3`.**
- The service only accepts connections from your own computer. If port 8000 is taken, pick
  another one: `python3 thomas.py serve --port 8080`. To let other devices on your network use
  it, add `--host 0.0.0.0`.
- **The first time a text is asked for, it is downloaded from the Corpus Thomisticum**, then
  kept in the `cache/` folder next to `thomas.py`. A single work takes a few seconds. The whole
  corpus is 656 pages (about 95 MB) and takes about 5 minutes, so before asking for all of it,
  download it once with:
  ```bash
  python3 thomas.py fetch
  ```
  After that, every request is answered from disk in seconds. Delete `cache/` to download
  everything again (for example, to pick up corrections made on the site).
- **Shortest path to NotebookLM**, without the server:
  ```bash
  python3 thomas.py export all
  ```
  writes the whole corpus as upload-ready files to `output/opera-omnia/` (see [section 6](#6-uploading-to-gemini-notebook--notebooklm)).

### Or let GitHub do it (no Python needed)

The workflow [`.github/workflows/opera-omnia.yml`](.github/workflows/opera-omnia.yml) downloads
the latest version of every page from the site and builds the whole corpus on GitHub's servers.
You can run it in a repository you own: this one if it's yours, or your own fork (click **Fork**
at the top of this page, then enable workflows in the fork's **Actions** tab).

1. Open the **Actions** tab, pick **Download the opera omnia** on the left, click **Run workflow**.
2. Wait 5 to 10 minutes, then open the finished run.
3. Under **Artifacts**, download `opera-omnia-YYYY-MM-DD`: a zip with the 37 text files and
   `00_index.txt`. Unzip it and upload the files to your notebook.

The artifact is deleted after **1 day**. While it exists, anyone signed in to GitHub can download
it from a public repository, and the texts are copyrighted (see [section 7](#7-about-the-texts)).
That is why it is kept so briefly.

### Or run the API on GitHub Codespaces (free, in your browser)

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Fralez/corpus-thomisticum-txt)

GitHub can run the whole API for you in a *codespace*, a small Linux machine of your own that
you open in the browser. Nothing to install, and the free GitHub plan includes 120 core-hours a
month: 60 hours of the default 2-core machine, plus 15 GB of storage. Without a payment method
on your account, GitHub stops the codespace instead of charging you.

1. Click the **Open in GitHub Codespaces** button above (or **Code → Codespaces → Create
   codespace on main**), then **Create codespace**.
2. Wait 1–2 minutes. The service starts by itself and a browser tab opens on its help page.
   If no tab opens, go to the **Ports** tab at the bottom of the editor and click the globe
   icon next to port 8000.
3. Use the API at that address, which looks like `https://<name>-8000.app.github.dev/`: for
   example `.../works/de-ente-et-essentia.txt` or `.../opera-omnia.zip`. The same rules
   apply: the first time, each text is downloaded from the site, and the whole corpus takes
   about 5 minutes.
4. When you're done, close the tab. The codespace stops after 30 minutes of inactivity and
   keeps its downloaded pages. Next time, open it again from **Code → Codespaces**. Delete it
   when you no longer need it, to free the storage.

The address is private: only you can open it, signed in to GitHub. Leave the port private.
Making it public would publish the texts (see [section 7](#7-about-the-texts)).

## 2. Endpoints

| Method & path | Returns |
|---|---|
| `GET /` | Short plain-text help |
| `GET /sections` | The 10 sections of the opera omnia (JSON) |
| `GET /works` | Catalog of all works (JSON). Filters: `?section=CODE`, `?q=text` |
| `GET /works/{id}` | One work: metadata, editions, word count, its pages and source URLs (JSON) |
| `GET /works/{id}.txt` | The whole work as **one** text file |
| `GET /works/{id}.txt?part=N` | Part *N* of the work, sized for NotebookLM (`notebooklm_files` in `/works/{id}` tells how many parts there are) |
| `GET /works/{id}.zip` | The work as NotebookLM-ready text files (one file, or several parts for very long works) |
| `GET /opera-omnia.zip` | The **whole corpus** as NotebookLM-ready text files, plus `00_index.txt` |

`/opera-omnia.zip` can be narrowed down:

| Parameter | Example | Effect |
|---|---|---|
| `sections` | `?sections=OM,QD` | Only these sections (codes below) |
| `works` | `?works=de-ente-et-essentia,de-regno` | Only these works, packed together |

Options accepted by every text/zip endpoint:

| Parameter | Default | Effect |
|---|---|---|
| `extras` | `0` | `1` also includes editor's notes (*Nota editoris*) and the continuations or insertions written by other authors (e.g. Peter of Auvergne's completion of the *Politics* commentary). They are marked `[NOT BY THOMAS / EDITORIAL ...]` in the text. |
| `max_words` | `400000` | Maximum words per file (1,000 to 500,000). Lower it if you prefer smaller sources. |

Errors come back as JSON with an HTTP status: `404` for an unknown work id, section code or path,
`400` for a bad parameter, `502` if the Corpus Thomisticum site cannot be reached for a page that
is not cached yet.

### Section codes

| Code | Section | Authenticity |
|---|---|---|
| `OM` | Opera maiora (*Scriptum super Sententiis*, *Summa contra Gentiles*, *Summa Theologiae*) | authentic |
| `QD` | Quaestiones disputatae et de quolibet | authentic |
| `OL` | Opuscula | authentic |
| `CP` | Commentaria philosophica et theologica (Aristotle, Neoplatonists, Boethius) | authentic |
| `CB` | Commentaria biblica | authentic |
| `CL` | Collationes et sermones | authentic |
| `DO` | Documenta | documents |
| `OP` | Opera probabilia authenticitate | probably authentic |
| `OD` | Opera dubia authenticitate | doubtful authenticity |
| `OF` | Opera aliqua false adscripta Thomae | falsely attributed (spurious) |

The plain `/opera-omnia.zip` contains **all ten sections**, like the site's own *Opera omnia* page.
For Thomas's authentic works only, use `?sections=OM,QD,OL,CP,CB,CL`.

## 3. Examples

With the service running, in a second terminal window. In Windows PowerShell, type `curl.exe`
instead of `curl` (plain `curl` is a different command there), or simply open the URLs in
your browser.

```bash
# What is there?
curl http://127.0.0.1:8000/sections
curl "http://127.0.0.1:8000/works?section=OL"
curl "http://127.0.0.1:8000/works?q=summa"
curl http://127.0.0.1:8000/works/summa-theologiae

# One work
curl -OJ http://127.0.0.1:8000/works/de-ente-et-essentia.txt
curl -OJ http://127.0.0.1:8000/works/summa-theologiae.zip           # 5 parts of up to 400k words
curl -OJ "http://127.0.0.1:8000/works/summa-theologiae.txt?part=2"

# Several works in one bundle
curl -OJ "http://127.0.0.1:8000/opera-omnia.zip?works=de-ente-et-essentia,de-principiis-naturae,de-regno"

# Whole corpus / authentic works only / with editorial material
curl -OJ http://127.0.0.1:8000/opera-omnia.zip
curl -OJ "http://127.0.0.1:8000/opera-omnia.zip?sections=OM,QD,OL,CP,CB,CL"
curl -OJ "http://127.0.0.1:8000/opera-omnia.zip?extras=1"
```

In a browser you can just open e.g. `http://127.0.0.1:8000/works/de-ente-et-essentia.txt`.

## 4. Command line (no server needed)

On Windows, type `py` instead of `python3`.

```bash
python3 thomas.py list                          # all works: id, section, title
python3 thomas.py list --section CB
python3 thomas.py export de-ente-et-essentia    # -> output/de-ente-et-essentia.txt
python3 thomas.py export summa-theologiae de-malo --max-words 300000
python3 thomas.py export de-ente-et-essentia de-regno --bundle   # -> output/bundle/
python3 thomas.py export all                    # -> output/opera-omnia/
python3 thomas.py export --sections OM,QD,OL,CP,CB,CL --out output/authentic
python3 thomas.py fetch                          # only download (warm the cache)
python3 test_thomas.py                           # self-checks
python3 make_works_md.py                         # rebuild WORKS.md from the live catalog
```

## 5. What the text files look like

```text
Corpus Thomisticum: De ente et essentia (Thomas Aquinas, Latin text)
File 1 of 1. Contents: De ente et essentia

========================================================================
# De ente et essentia
Author: Thomas Aquinas (S. Thomas de Aquino)
Section: Opuscula > Opuscula philosophica [authentic]
Language: Latin
Edition: Textum a L. Baur Monasterii Westfalorum 1933 editum emendatum a J. Koch ...
Source: Corpus Thomisticum, ed. Enrique Alarcón, https://www.corpusthomisticum.org/oee.html
Reference format: [canonical reference] text, e.g. [I q. 1 a. 1 co.]
========================================================================

## De ente et essentia
(Source: https://www.corpusthomisticum.org/oee.html)

###### Prooemium

[De ente et essentia, pr.] Quia parvus error in principio magnus est in fine, ...

#### Caput 1

[De ente et essentia, cap. 1] Sciendum est igitur quod, sicut in V metaphysicae ...
```

- Every paragraph starts with its **canonical reference** (`[Iª q. 2 a. 3 co.]`,
  `[Super Sent., lib. 1 d. 1 q. 1 a. 1 ad 2]`, ...). NotebookLM quotes these when it
  cites a passage, so you can find the passage in any edition.
- Headings are Markdown (`#` ... `######`), which NotebookLM uses for structure.
- Each page of the site starts with a `## ...` line (its place in the work) and its source URL.
- **Edition** is the printed edition the text follows, as the site states it (in Latin). Some works
  come from several, e.g. the *Summa Theologiae* from nine volumes of the Leonine edition (1888–1906)
  or *De veritate* partly from the Leonine edition and partly from the Turin 1953 one. Their header
  lists all of them under **Editions**, and each page adds its own `(Edition: ...)` line. Every work's
  edition is also in [WORKS.md](WORKS.md).
- When a long work continues in another file, that file repeats the work's header with
  "(continued)".
- In the autograph fragments, words Thomas crossed out are kept as `⟨deleted: ...⟩`.

## 6. Uploading to Gemini Notebook / NotebookLM

1. Get the files: run `python3 thomas.py export all` and take them from `output/opera-omnia/`,
   or download <http://127.0.0.1:8000/opera-omnia.zip> from the running service and unzip it.
2. In the notebook, *Add source → Upload* and select the `.txt` files (several at once is fine).
3. `00_index.txt` lists which works are in which file. Uploading it too lets the notebook
   answer "which works do you have?", but it is optional.

Limits to keep in mind (Google's figures): 500,000 words per source; 50 sources per notebook
on the free plan (more on paid plans). The whole corpus is 37 files. Files are never shared between
sections, so files `01`–`29` (sections OM, QD, OL, CP, CB, CL) are exactly Thomas's authentic works,
and `30`–`37` hold the documents, probable, doubtful and spurious works: skip those if you don't want them.

## 7. About the texts

The texts belong to the [Corpus Thomisticum](https://www.corpusthomisticum.org/) (ed. Enrique
Alarcón, © Fundación Tomás de Aquino), whose pages state *"Iura omnia asservantur"* (all rights
reserved). **This repository contains no texts.** The tool downloads them from the site when
you ask, for your own study. It is gentle with the site: at most about 4 requests per second,
and every page is downloaded only once.

Please don't republish the generated files.

## 8. License

The code is released under the [MIT License](LICENSE). It covers the code only, not the
texts it downloads (see [section 7](#7-about-the-texts)).
