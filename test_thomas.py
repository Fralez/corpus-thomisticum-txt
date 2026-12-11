"""Smoke checks: python3 test_thomas.py  (catalog checks need network or a warm cache)."""
import thomas

PAGE = """<HTML><HEAD><TITLE>x</TITLE><SCRIPT>document.write('<OPTION>INDEX');</SCRIPT></HEAD><BODY>
<DIV CLASS="tres">CORPUS THOMISTICUM</DIV><DIV CLASS="uno">De ente et essentia</DIV>
<DIV CLASS="centro"><TABLE><TR><TH><IMG ALT="x"></TH></TR></TABLE>
<SPAN CLASS="tres">Textum a L. Baur editum<BR>recognovit E. Alarc&oacute;n</SPAN><BR><HR></DIV>
<DIV CLASS="C">Caput 1</DIV>
<P TITLE="t"><A NAME="1"><SPAN CLASS="ref">[69872] De ente, cap. 1 </SPAN></A>Sciendum <I>est</I> igitur
<SPAN CLASS="T">deleta</SPAN> quod ens.</P>
<DIV CLASS="cuatro"><A NAME="2"><SPAN CLASS="tit">[64] q. 1 a. 1 tit. </SPAN></A>Utrum frui</DIV>
<P><SPAN CLASS="ref">[88176] Adoro </SPAN>
<DIV CLASS="centro">Te deuote laudo,<BR>te que latitas.</DIV>
<DIV CLASS="centro"><ADDRESS>&copy; 2011 Fundaci&oacute;n</ADDRESS></DIV></BODY></HTML>"""


def test_page_text():
    p = thomas.PageText()
    p.feed(PAGE)
    p.close()
    assert p.blocks == ["#### Caput 1",
                        "[De ente, cap. 1] Sciendum est igitur ⟨deleted: deleta⟩ quod ens.",
                        "[q. 1 a. 1 tit.] Utrum frui",
                        "[Adoro] Te deuote laudo,\nte que latitas."], p.blocks
    assert " ".join(p.edition.split()) == "Textum a L. Baur editum recognovit E. Alarcón"
    p = thomas.PageText(notes=True)
    p.feed('<P><SPAN CLASS="ref">[1] q. 1 </SPAN>Ro.<SPAN CLASS="nota" TITLE="om. codd.">quod</SPAN> est</P>')
    p.close()
    assert p.blocks == ["[q. 1] Ro.quod ⟨nota: om. codd.⟩ est"], p.blocks
    assert thomas.decode(b"a\x00b") == "ab"


def test_pack():
    w = {"id": "w"}
    one = lambda n: " ".join(["x"] * n)
    files = thomas.pack([[(w, [one(6), one(6), one(6)], []), ({"id": "v"}, [one(5)], [])]], 12)
    assert [[len(s["chunks"]) for s in f] for f in files] == [[2], [1, 1]]  # big work split, small one kept whole
    assert files[1][0]["cont"] and not files[1][1]["cont"]
    files = thomas.pack([[(w, ["## Liber 1\n(src)", one(6), one(6)], [])]], 10)
    assert files[1][0]["chunks"] == ["## Liber 1 (continued)\n(src)", one(6)]  # continuation says where it is
    files = thomas.pack([[(w, [one(3)], [])], [({"id": "v"}, [one(3)], [])]], 100)
    assert len(files) == 2  # groups (sections) never share a file


def test_catalog():
    works = thomas.catalog()
    ids = [w["id"] for w in works]
    assert len(ids) == len(set(ids)) and len(works) >= 190
    st = thomas.get_work("summa-theologiae")
    assert st and st["section_code"] == "OM" and not any(p["extra"] for p in st["parts"])
    q = thomas.get_work("quaestiones-de-quolibet")
    assert [p["page"] for p in q["parts"]] == [f"q{i:02d}.html" for i in range(1, 13)]
    pol = thomas.get_work("sententia-libri-politicorum")  # Peter of Auvergne's continuation is an extra
    assert [p["page"] for p in pol["parts"] if not p["extra"]] == ["cpo.html"]
    assert thomas.get_work("contra-errores-graecorum")["parts"][0]["page"] == "ocen.html"  # note goes with next work
    chunks, eds = thomas.work_chunks(thomas.get_work("sentencia-super-meteora"))  # two editions
    heads = [c for c in chunks if c.startswith("## ")]
    assert len(eds) == 2 and [h.split("(Edition: ")[1][:-1] for h in heads] == eds, (eds, heads)
    chunks, eds = thomas.work_chunks(thomas.get_work("de-ente-et-essentia"))  # one edition: not on every page
    assert len(eds) == 1 and not any("(Edition: " in c for c in chunks)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
