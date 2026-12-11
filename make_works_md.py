#!/usr/bin/env python3
"""Rebuild WORKS.md, the list of works by section, from the live catalog.

    python3 make_works_md.py

Word and file counts come from converting every work, so on a fresh copy this first
downloads the whole corpus into cache/ (about 5 minutes). Run it again after the site
changes, or after a change to thomas.py that affects the catalog or the output.
"""
import os, re
import thomas

# English names for the best-known works (documentation only, not used by the API).
EN = {
 "scriptum-super-sententiis": "Commentary on the Sentences of Peter Lombard",
 "summa-contra-gentiles": "Summa against the Gentiles", "summa-theologiae": "Summa of Theology",
 "de-spiritualibus-creaturis": "On Spiritual Creatures", "de-unione-verbi": "On the Union of the Incarnate Word",
 "de-veritate": "Disputed Questions on Truth", "de-potentia": "Disputed Questions on the Power of God",
 "q-de-anima": "Disputed Questions on the Soul", "de-malo": "Disputed Questions on Evil",
 "de-virtutibus": "Disputed Questions on the Virtues", "quaestiones-de-quolibet": "Quodlibetal Questions I-XII",
 "de-ente-et-essentia": "On Being and Essence", "de-principiis-naturae": "On the Principles of Nature",
 "de-unitate-intellectus": "On the Unity of the Intellect against the Averroists",
 "de-aeternitate-mundi": "On the Eternity of the World", "de-substantiis-separatis": "On Separate Substances",
 "de-articulis-fidei": "On the Articles of Faith and the Sacraments", "de-rationibus-fidei": "On the Reasons of the Faith",
 "super-decretales": "Exposition of the first two Decretals", "principium-rigans-montes": "Inaugural lecture \"Rigans montes\"",
 "compendium-theologiae": "Compendium of Theology",
 "contra-retrahentes": "Against those who deter men from entering religious life",
 "de-perfectione": "On the Perfection of the Spiritual Life",
 "contra-impugnantes": "Against those who attack the worship of God and religion",
 "contra-errores-graecorum": "Against the Errors of the Greeks", "de-forma-absolutionis": "On the Form of Absolution",
 "ad-bernardum": "Letter to Bernard, Abbot of Monte Cassino", "ad-ducissam-brabantiae": "Letter to the Duchess of Brabant",
 "de-emptione": "On Buying and Selling on Credit", "de-iudiciis-astrorum": "On the Judgments of the Stars",
 "de-mixtione-elementorum": "On the Mixture of the Elements", "de-motu-cordis": "On the Motion of the Heart",
 "de-operationibus-occultis": "On the Hidden Workings of Nature", "liber-de-sortibus": "On Lots",
 "de-regno": "On Kingship, to the King of Cyprus",
 "expositio-libri-peryermeneias": "Commentary on Aristotle's On Interpretation",
 "expositio-libri-posteriorum-analyticorum": "Commentary on Aristotle's Posterior Analytics",
 "in-libros-physicorum": "Commentary on Aristotle's Physics", "in-libros-de-caelo-et-mundo": "Commentary on Aristotle's On the Heavens",
 "in-libros-de-generatione-et-corruptione": "Commentary on Aristotle's On Generation and Corruption",
 "sentencia-super-meteora": "Commentary on Aristotle's Meteorology", "sentencia-libri-de-anima": "Commentary on Aristotle's On the Soul",
 "sentencia-libri-de-sensu-et-sensato": "Commentary on Aristotle's On Sense and Memory",
 "sententia-libri-ethicorum": "Commentary on Aristotle's Nicomachean Ethics", "tabula-ethicorum": "Subject index to the Ethics",
 "sententia-libri-politicorum": "Commentary on Aristotle's Politics", "sententia-libri-metaphysicae": "Commentary on Aristotle's Metaphysics",
 "super-librum-de-causis": "Commentary on the Book of Causes", "super-de-divinis-nominibus": "Commentary on Dionysius' Divine Names",
 "expositio-libri-de-ebdomadibus": "Commentary on Boethius' De hebdomadibus", "super-de-trinitate": "Commentary on Boethius' De Trinitate",
 "super-psalmos": "Commentary on the Psalms", "super-iob": "Commentary on Job", "in-jeremiam": "Commentary on Jeremiah",
 "super-isaiam": "Commentary on Isaiah", "super-matthaeum": "Commentary on Matthew", "super-ioannem": "Commentary on John",
 "catena-in-matthaeum": "Golden Chain on Matthew", "catena-in-marcum": "Golden Chain on Mark",
 "catena-in-lucam": "Golden Chain on Luke", "catena-in-ioannem": "Golden Chain on John",
 "super-romanos": "Commentary on Romans", "super-i-ad-corinthios": "Commentary on 1 Corinthians",
 "super-ii-ad-corinthios": "Commentary on 2 Corinthians", "super-gal": "Commentary on Galatians", "super-eph": "Commentary on Ephesians",
 "super-philip": "Commentary on Philippians", "super-col": "Commentary on Colossians", "super-i-thes": "Commentary on 1 Thessalonians",
 "super-ii-thes": "Commentary on 2 Thessalonians", "super-i-tim": "Commentary on 1 Timothy", "super-ii-tim": "Commentary on 2 Timothy",
 "super-tit": "Commentary on Titus", "super-philem": "Commentary on Philemon", "super-epistolam-ad-hebraeos": "Commentary on Hebrews",
 "in-symbolum-apostolorum": "On the Apostles' Creed", "expositio-salutationis-angelicae": "On the Hail Mary",
 "de-decem-praeceptis": "On the Ten Commandments", "in-orationem-dominicam": "On the Lord's Prayer",
 "lectura-romana-in-primum-sententiarum-petri-lombardi": "Roman commentary on Book I of the Sentences",
 "de-libro-vitae": "On the Book of Life", "officium-corporis-christi": "Office of Corpus Christi (\"Sacerdos\")",
 "hic-est-liber": "Biblical inaugural lecture", "adoro-te-deuote": "Hymn \"Adoro te devote\"",
}
# An edition statement is cut before the digitization credits ("et automato translatum a
# Roberto Busa SJ ... recognovit Enrique Alarcón"), leaving the printed edition it follows.
CUT = re.compile(r"\s+(?:(?:et|ac|atque)\s+)?(?:automato|translat|recognov|denuo|instrux|transcript)")
YEAR = re.compile(r"\b(?:1[0-9]{3}|20[0-9]{2})\b")


def edition_short(statements):
    """The printed edition(s) a work follows, merging volumes of one edition that differ
    only in their year: "Textum Leoninum Romae 1888, 1889, ... editum"."""
    groups = {}
    for s in statements:
        clause = CUT.split(s)[0]
        years = YEAR.findall(clause)
        key = YEAR.sub("{}", clause) if len(years) == 1 else clause
        groups.setdefault(key, []).extend(years if len(years) == 1 else [])
    return "; ".join(k.format(", ".join(dict.fromkeys(ys))) if ys else k for k, ys in groups.items())


assert edition_short(["Textum Parmae 1856 editum et automato translatum", "Fragmenta a X 1961 edita denuo",
                      "Textum Parmae 1858 editum ac translatum"]) == "Textum Parmae 1856, 1858 editum; Fragmenta a X 1961 edita"
works = thomas.catalog()
assert set(EN) <= {w["id"] for w in works}, f"EN names ids not in the catalog: {set(EN) - {w['id'] for w in works}}"
out = ["# Works available", "",
       f"{len(works)} works from the [Corpus Thomisticum opera omnia index]({thomas.BASE}{thomas.INDEX_PAGE}), in the site's order.",
       "Use the **id** in the API (`/works/{id}`, `/works/{id}.txt`, `/works/{id}.zip`, `/opera-omnia.zip?works=id1,id2`)",
       "or the CLI (`python3 thomas.py export {id}`).", "",
       "- **Words**: size of the text (default output, i.e. without `extras`).",
       "- **Files**: how many NotebookLM sources the work needs on its own (400,000 words each by default).",
       "- **Extra pages**: editor's notes and continuations by other authors, included only with `extras=1`.",
       "- **Edition**: the printed edition the site's text follows, in the site's own Latin words. The full",
       "  statements, which also say who digitized and revised the text, are in the header of each text",
       "  file and in `/works/{id}`. Volumes of one edition are merged: *Textum Leoninum Romae 1888, 1889 editum*.",
       "  Glossary: *Leoninum, Leonino*: the Leonine edition, the critical edition of Thomas's works;",
       "  *Parmae*: Parma; *Taurini*: Turin; *Lutetiae Parisiorum, Parisius*: Paris; *Romae*: Rome;",
       "  *editum, edita*: edited; *adaequatum*: brought into line with; *praebitum, praebito*: supplied;",
       "  *ex plagulis de prelo emendatum*: corrected from the printer's proofs; *fragmenta*: fragments.",
       "- The `--suffix` on a few ids tells apart works that share a title.",
       "- Not listed: a handful of index entries the site does not have online (e.g. a few sermons, the",
       "  *Reportatio altera* of *Rigans montes*, Albert the Great's lectures on Dionysius) and the links",
       "  that point to archive.org scans (*Supplementum* of the *Summa Theologiae*, first drafts of the",
       "  *Summa contra Gentiles*). Those have no text to convert.",
       "- This file is generated by `python3 make_works_md.py`: rebuild it rather than editing it by hand.", ""]
bundle = [n for n, _ in thomas.export_bundle(works)]
total, index, body = 0, [], []
for sec in thomas.sections():
    ws = [w for w in works if w["section_code"] == sec["code"]]
    head = f"{sec['code']}: {sec['title']} ({sec['authenticity']}, {len(ws)} works)"
    body += [f"## {head}", "",
             "| id | Title | English | Group / author | Pages | Extra pages | Words | Files | Edition |",
             "|---|---|---|---|---:|---:|---:|---:|---|"]
    sec_words = 0
    for w in ws:
        files = thomas.export_work(w)
        words = sum(len(t.split()) for _, t in files)
        sec_words += words
        s = thomas.work_summary(w)
        who = w["author"] if sec["code"] == "OF" else (w["group"] or "")
        body.append(f"| `{w['id']}` | {w['title']} | {EN.get(w['id'], '')} | {who} | {s['pages']} | {s['extra_pages'] or ''} | {words:,} | {len(files)} | {edition_short(thomas.work_chunks(w)[1])} |")
    body.append("")
    total += sec_words
    nums = [n[:2] for n in bundle if n.split("_")[1] == sec["code"]]
    in_bundle = nums[0] if len(nums) == 1 else f"{nums[0]}–{nums[-1]}"
    anchor = re.sub(r"[^\w\- ]", "", head.lower()).replace(" ", "-")  # GitHub's heading ids
    index.append(f"| [{sec['code']}](#{anchor}) | {sec['title']} | {sec['authenticity']} | {len(ws)} | {sec_words:,} | {in_bundle} |")
out += ["## Index by section", "",
        "The works follow the ten sections of the site's *Opera omnia* page. **Files** are the numbers",
        "of the text files that hold each section in the whole-corpus export (`/opera-omnia.zip` or",
        "`python3 thomas.py export all`): sections never share a file, so files 01–29 are exactly the",
        "authentic works.", "",
        "| Code | Section | Authenticity | Works | Words | Files |",
        "|---|---|---|---:|---:|---|",
        *index,
        f"| | **Total** | | **{len(works)}** | **{total:,}** | **01–{bundle[-1][:2]}** |", "",
        *body]
out.insert(3, f"Total: about {total/1e6:.1f} million words.")
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "WORKS.md")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out))
print(f"{path}: {len(works)} works, {total:,} words")
