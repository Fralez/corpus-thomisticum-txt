# Works available

201 works from the [Corpus Thomisticum opera omnia index](https://www.corpusthomisticum.org/iopera.html), in the site's order.
Total: about 11.2 million words.
Use the **id** in the API (`/works/{id}`, `/works/{id}.txt`, `/works/{id}.zip`, `/opera-omnia.zip?works=id1,id2`)
or the CLI (`python3 thomas.py export {id}`).

- **Words**: size of the text (default output, i.e. without `extras`).
- **Files**: how many NotebookLM sources the work needs on its own (400,000 words each by default).
- **Extra pages**: editor's notes and continuations by other authors, included only with `extras=1`.
- The `--suffix` on a few ids tells apart works that share a title.
- Not listed: a handful of index entries the site does not have online (e.g. a few sermons, the
  *Reportatio altera* of *Rigans montes*, Albert the Great's lectures on Dionysius) and the links
  that point to archive.org scans (*Supplementum* of the *Summa Theologiae*, first drafts of the
  *Summa contra Gentiles*). Those have no text to convert.

## Index by section

The works follow the ten sections of the site's *Opera omnia* page. **Files** are the numbers
of the text files that hold each section in the whole-corpus export (`/opera-omnia.zip` or
`python3 thomas.py export all`): sections never share a file, so files 01–29 are exactly the
authentic works.

| Code | Section | Authenticity | Works | Words | Files |
|---|---|---|---:|---:|---|
| [OM](#om-opera-maiora-authentic-3-works) | Opera maiora | authentic | 3 | 3,946,916 | 01–11 |
| [QD](#qd-quaestiones-authentic-8-works) | Quaestiones | authentic | 8 | 1,238,485 | 12–15 |
| [OL](#ol-opuscula-authentic-29-works) | Opuscula | authentic | 29 | 335,865 | 16 |
| [CP](#cp-commentaria-authentic-16-works) | Commentaria | authentic | 16 | 1,474,970 | 17–21 |
| [CB](#cb-commentaria-biblica-authentic-24-works) | Commentaria biblica | authentic | 24 | 2,407,859 | 22–28 |
| [CL](#cl-collationes-et-sermones-authentic-10-works) | Collationes et sermones | authentic | 10 | 63,154 | 29 |
| [DO](#do-documenta-documents-4-works) | Documenta | documents | 4 | 19,876 | 30 |
| [OP](#op-opera-probabilia-authenticitate-probably-authentic-14-works) | Opera probabilia authenticitate | probably authentic | 14 | 105,385 | 31 |
| [OD](#od-opera-dubia-authenticitate-doubtful-authenticity-13-works) | Opera dubia authenticitate | doubtful authenticity | 13 | 59,288 | 32 |
| [OF](#of-opera-aliqua-false-adscripta-thomae-falsely-attributed-to-thomas-spurious-80-works) | Opera aliqua false adscripta Thomae | falsely attributed to Thomas (spurious) | 80 | 1,581,081 | 33–37 |
| | **Total** | | **201** | **11,232,879** | **01–37** |

## OM: Opera maiora (authentic, 3 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `scriptum-super-sententiis` | Scriptum super Sententiis | Commentary on the Sentences of Peter Lombard | Scriptum super Sententiis | 79 | 2 | 1,836,865 | 5 |
| `summa-contra-gentiles` | Summa contra Gentiles | Summa against the Gentiles | Summa contra Gentiles | 20 |  | 365,123 | 1 |
| `summa-theologiae` | Summa Theologiae | Summa of Theology | Summa Theologiae | 87 |  | 1,744,928 | 5 |

## QD: Quaestiones (authentic, 8 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `de-spiritualibus-creaturis` | De spiritualibus creaturis | On Spiritual Creatures | Quaestiones disputatae | 1 |  | 38,747 | 1 |
| `de-unione-verbi` | De unione Verbi | On the Union of the Incarnate Word | Quaestiones disputatae | 1 |  | 11,511 | 1 |
| `de-veritate` | De veritate | Disputed Questions on Truth | Quaestiones disputatae | 19 | 3 | 456,662 | 2 |
| `de-potentia` | De potentia | Disputed Questions on the Power of God | Quaestiones disputatae | 6 | 2 | 206,872 | 1 |
| `q-de-anima` | Q. de anima | Disputed Questions on the Soul | Quaestiones disputatae | 3 |  | 67,049 | 1 |
| `de-malo` | De malo | Disputed Questions on Evil | Quaestiones disputatae | 6 |  | 204,518 | 1 |
| `de-virtutibus` | De virtutibus | Disputed Questions on the Virtues | Quaestiones disputatae | 6 | 2 | 91,110 | 1 |
| `quaestiones-de-quolibet` | Quaestiones de quolibet | Quodlibetal Questions I-XII | Quaestiones de quolibet | 12 |  | 162,016 | 1 |

## OL: Opuscula (authentic, 29 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `de-ente-et-essentia` | De ente et essentia | On Being and Essence | Opuscula philosophica | 1 |  | 7,474 | 1 |
| `de-principiis-naturae` | De principiis naturae | On the Principles of Nature | Opuscula philosophica | 1 |  | 4,470 | 1 |
| `de-unitate-intellectus` | De unitate intellectus | On the Unity of the Intellect against the Averroists | Opuscula philosophica | 1 |  | 14,625 | 1 |
| `de-aeternitate-mundi` | De aeternitate mundi | On the Eternity of the World | Opuscula philosophica | 1 |  | 2,277 | 1 |
| `de-substantiis-separatis` | De substantiis separatis | On Separate Substances | Opuscula philosophica | 1 |  | 21,985 | 1 |
| `de-articulis-fidei` | De articulis Fidei | On the Articles of Faith and the Sacraments | Opuscula theologica | 1 |  | 6,603 | 1 |
| `de-rationibus-fidei` | De rationibus Fidei | On the Reasons of the Faith | Opuscula theologica | 1 |  | 9,670 | 1 |
| `super-decretales` | Super Decretales | Exposition of the first two Decretals | Opuscula theologica | 1 |  | 7,517 | 1 |
| `principium-rigans-montes` | Principium Rigans montes | Inaugural lecture "Rigans montes" | Opuscula theologica | 1 |  | 1,388 | 1 |
| `compendium-theologiae` | Compendium theologiae | Compendium of Theology | Opuscula theologica | 3 |  | 74,110 | 1 |
| `contra-retrahentes` | Contra retrahentes | Against those who deter men from entering religious life | Opuscula polemica pro mendicantibus | 1 |  | 19,680 | 1 |
| `de-perfectione` | De perfectione | On the Perfection of the Spiritual Life | Opuscula polemica pro mendicantibus | 1 |  | 24,041 | 1 |
| `contra-impugnantes` | Contra impugnantes | Against those who attack the worship of God and religion | Opuscula polemica pro mendicantibus | 4 |  | 70,730 | 1 |
| `contra-errores-graecorum` | Contra errores Graecorum | Against the Errors of the Greeks | Censurae | 1 | 2 | 18,024 | 1 |
| `de-forma-absolutionis` | De forma absolutionis | On the Form of Absolution | Censurae | 1 |  | 3,851 | 1 |
| `ad-bernardum` | Ad Bernardum | Letter to Bernard, Abbot of Monte Cassino | Rescripta | 1 |  | 848 | 1 |
| `ad-ducissam-brabantiae` | Ad ducissam Brabantiae | Letter to the Duchess of Brabant | Rescripta | 1 |  | 1,877 | 1 |
| `de-emptione` | De emptione | On Buying and Selling on Credit | Rescripta | 1 |  | 662 | 1 |
| `de-iudiciis-astrorum` | De iudiciis astrorum | On the Judgments of the Stars | Rescripta | 1 |  | 440 | 1 |
| `de-mixtione-elementorum` | De mixtione elementorum | On the Mixture of the Elements | Rescripta | 1 |  | 1,053 | 1 |
| `de-motu-cordis` | De motu cordis | On the Motion of the Heart | Rescripta | 1 |  | 1,822 | 1 |
| `de-operationibus-occultis` | De operationibus occultis | On the Hidden Workings of Nature | Rescripta | 1 |  | 2,009 | 1 |
| `liber-de-sortibus` | Liber de sortibus | On Lots | Rescripta | 1 | 1 | 5,343 | 1 |
| `de-regno` | De regno | On Kingship, to the King of Cyprus | Rescripta | 1 | 2 | 13,917 | 1 |
| `de-6-articulis` | De 6 articulis |  | Responsiones | 1 |  | 947 | 1 |
| `de-30-articulis` | De 30 articulis |  | Responsiones | 1 |  | 2,541 | 1 |
| `de-36-articulis` | De 36 articulis |  | Responsiones | 1 |  | 4,530 | 1 |
| `de-43-articulis` | De 43 articulis |  | Responsiones | 1 |  | 4,402 | 1 |
| `de-108-articulis` | De 108 articulis |  | Responsiones | 1 |  | 9,029 | 1 |

## CP: Commentaria (authentic, 16 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `expositio-libri-peryermeneias` | Expositio libri Peryermeneias | Commentary on Aristotle's On Interpretation | In Aristotelem | 1 | 2 | 33,759 | 1 |
| `expositio-libri-posteriorum-analyticorum` | Expositio libri Posteriorum Analyticorum | Commentary on Aristotle's Posterior Analytics | In Aristotelem | 2 |  | 92,020 | 1 |
| `in-libros-physicorum` | In libros Physicorum | Commentary on Aristotle's Physics | In Aristotelem | 5 |  | 208,262 | 1 |
| `in-libros-de-caelo-et-mundo` | In libros De caelo et mundo | Commentary on Aristotle's On the Heavens | In Aristotelem | 4 | 2 | 114,655 | 1 |
| `in-libros-de-generatione-et-corruptione` | In libros De generatione et corruptione | Commentary on Aristotle's On Generation and Corruption | In Aristotelem | 2 | 2 | 23,266 | 1 |
| `sentencia-super-meteora` | Sentencia super Meteora | Commentary on Aristotle's Meteorology | In Aristotelem | 2 | 4 | 42,191 | 1 |
| `sentencia-libri-de-anima` | Sentencia libri De anima | Commentary on Aristotle's On the Soul | In Aristotelem | 3 |  | 98,836 | 1 |
| `sentencia-libri-de-sensu-et-sensato` | Sentencia libri De sensu et sensato | Commentary on Aristotle's On Sense and Memory | In Aristotelem | 2 |  | 47,630 | 1 |
| `sententia-libri-ethicorum` | Sententia libri Ethicorum | Commentary on Aristotle's Nicomachean Ethics | In Aristotelem | 9 |  | 219,357 | 1 |
| `tabula-ethicorum` | Tabula Ethicorum | Subject index to the Ethics | In Aristotelem | 3 | 1 | 66,806 | 1 |
| `sententia-libri-politicorum` | Sententia libri Politicorum | Commentary on Aristotle's Politics | In Aristotelem | 1 | 6 | 59,905 | 1 |
| `sententia-libri-metaphysicae` | Sententia libri Metaphysicae | Commentary on Aristotle's Metaphysics | In Aristotelem | 13 |  | 283,309 | 1 |
| `super-librum-de-causis` | Super librum De causis | Commentary on the Book of Causes | In neoplatonicos | 2 |  | 30,066 | 1 |
| `super-de-divinis-nominibus` | Super De divinis nominibus | Commentary on Dionysius' Divine Names | In neoplatonicos | 6 |  | 99,011 | 1 |
| `expositio-libri-de-ebdomadibus` | Expositio libri De ebdomadibus | Commentary on Boethius' De hebdomadibus | In Boethium | 1 |  | 6,735 | 1 |
| `super-de-trinitate` | Super De Trinitate | Commentary on Boethius' De Trinitate | In Boethium | 2 | 1 | 49,162 | 1 |

## CB: Commentaria biblica (authentic, 24 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `super-psalmos` | Super Psalmos | Commentary on the Psalms | In Vetus Testamentum | 9 | 1 | 197,835 | 1 |
| `super-iob` | Super Iob | Commentary on Job | In Vetus Testamentum | 8 |  | 115,838 | 1 |
| `in-jeremiam` | In Jeremiam | Commentary on Jeremiah | Commentaria cursoria | 1 |  | 60,818 | 1 |
| `super-isaiam` | Super Isaiam | Commentary on Isaiah | Commentaria cursoria | 6 |  | 101,653 | 1 |
| `super-matthaeum` | Super Matthaeum | Commentary on Matthew | In Novum Testamentum | 12 | 4 | 245,975 | 1 |
| `super-ioannem` | Super Ioannem | Commentary on John | In Novum Testamentum | 11 | 1 | 322,252 | 1 |
| `catena-in-matthaeum` | Catena in Matthaeum | Golden Chain on Matthew | Catena aurea | 11 |  | 272,202 | 1 |
| `catena-in-marcum` | Catena in Marcum | Golden Chain on Mark | Catena aurea | 4 |  | 79,351 | 1 |
| `catena-in-lucam` | Catena in Lucam | Golden Chain on Luke | Catena aurea | 9 |  | 194,362 | 1 |
| `catena-in-ioannem` | Catena in Ioannem | Golden Chain on John | Catena aurea | 6 |  | 177,543 | 1 |
| `super-romanos` | Super Romanos | Commentary on Romans | In Epistolas S. Pauli | 6 |  | 132,652 | 1 |
| `super-i-ad-corinthios` | Super I ad Corinthios | Commentary on 1 Corinthians | In Epistolas S. Pauli | 3 | 2 | 117,182 | 1 |
| `super-ii-ad-corinthios` | Super II ad Corinthios | Commentary on 2 Corinthians | In Epistolas S. Pauli | 1 |  | 67,071 | 1 |
| `super-gal` | Super Gal. | Commentary on Galatians | In Epistolas S. Pauli | 1 |  | 49,178 | 1 |
| `super-eph` | Super Eph. | Commentary on Ephesians | In Epistolas S. Pauli | 1 |  | 49,361 | 1 |
| `super-philip` | Super Philip. | Commentary on Philippians | In Epistolas S. Pauli | 1 |  | 18,640 | 1 |
| `super-col` | Super Col. | Commentary on Colossians | In Epistolas S. Pauli | 1 |  | 19,682 | 1 |
| `super-i-thes` | Super I Thes. | Commentary on 1 Thessalonians | In Epistolas S. Pauli | 1 |  | 12,680 | 1 |
| `super-ii-thes` | Super II Thes. | Commentary on 2 Thessalonians | In Epistolas S. Pauli | 1 |  | 8,747 | 1 |
| `super-i-tim` | Super I Tim. | Commentary on 1 Timothy | In Epistolas S. Pauli | 1 |  | 28,281 | 1 |
| `super-ii-tim` | Super II Tim. | Commentary on 2 Timothy | In Epistolas S. Pauli | 1 |  | 17,166 | 1 |
| `super-tit` | Super Tit. | Commentary on Titus | In Epistolas S. Pauli | 1 |  | 12,737 | 1 |
| `super-philem` | Super Philem. | Commentary on Philemon | In Epistolas S. Pauli | 1 |  | 3,210 | 1 |
| `super-epistolam-ad-hebraeos` | Super Epistolam ad Hebraeos | Commentary on Hebrews | In Epistolas S. Pauli | 5 | 1 | 103,443 | 1 |

## CL: Collationes et sermones (authentic, 10 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `in-symbolum-apostolorum` | In Symbolum Apostolorum | On the Apostles' Creed | Collationes | 1 |  | 15,851 | 1 |
| `expositio-salutationis-angelicae` | Expositio Salutationis angelicae | On the Hail Mary | Collationes | 1 |  | 1,802 | 1 |
| `de-decem-praeceptis` | De decem praeceptis | On the Ten Commandments | Collationes | 1 |  | 16,797 | 1 |
| `in-orationem-dominicam` | In orationem dominicam | On the Lord's Prayer | Collationes | 2 | 2 | 8,442 | 1 |
| `attendite-a-falsis` | Attendite a falsis |  | Sermones | 1 |  | 3,672 | 1 |
| `ecce-rex-tuus-venit` | Ecce Rex tuus venit |  | Sermones | 1 |  | 3,271 | 1 |
| `exiit-qui-seminat` | Exiit qui seminat |  | Sermones | 1 |  | 4,176 | 1 |
| `homo-quidem-fecit-cenam` | Homo quidem fecit cenam |  | Sermones | 1 | 1 | 4,049 | 1 |
| `osanna-filio-david` | Osanna Filio David |  | Sermones | 1 |  | 909 | 1 |
| `puer-jesus` | Puer Jesus |  | Sermones | 1 |  | 4,185 | 1 |

## DO: Documenta (documents, 4 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `inventarium-castri-traiecti` | Inventarium castri Traiecti |  | Acta | 1 | 1 | 691 | 1 |
| `de-secreto` | De secreto |  | Opera collectiva | 1 |  | 959 | 1 |
| `ordinationes-pro-promotione-studii` | Ordinationes pro promotione studii |  | Opera collectiva | 1 |  | 689 | 1 |
| `de-divinis-nominibus` | De divinis nominibus |  | Reportationes Alberti Magni Super Dionysium | 2 |  | 17,537 | 1 |

## OP: Opera probabilia authenticitate (probably authentic, 14 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `lectura-romana-in-primum-sententiarum-petri-lombardi` | Lectura Romana in primum Sententiarum Petri Lombardi | Roman commentary on Book I of the Sentences | Lectura Romana in primum Sententiarum Petri Lombardi | 2 | 1 | 59,065 | 1 |
| `de-libro-vitae` | De libro vitae | On the Book of Life | Quaestiones | 1 |  | 2,542 | 1 |
| `officium-corporis-christi` | Officium Corporis Christi | Office of Corpus Christi ("Sacerdos") | Opera liturgica | 1 | 2 | 20,273 | 1 |
| `abjiciamus-opera` | Abjiciamus opera |  | Sermones | 1 |  | 300 | 1 |
| `beata-gens` | Beata gens |  | Sermones | 1 |  | 3,428 | 1 |
| `beati-qui-habitant` | Beati qui habitant |  | Sermones | 1 |  | 2,414 | 1 |
| `beatus-vir` | Beatus vir |  | Sermones | 1 |  | 2,647 | 1 |
| `coelum-et-terra` | Coelum et terra |  | Sermones | 1 |  | 544 | 1 |
| `ecce-ego` | Ecce ego |  | Sermones | 1 |  | 235 | 1 |
| `germinet-terra` | Germinet terra |  | Sermones | 1 |  | 4,088 | 1 |
| `homo-quidam-erat-dives` | Homo quidam erat dives |  | Sermones | 1 |  | 3,917 | 1 |
| `lux-orta` | Lux orta |  | Sermones | 1 |  | 3,091 | 1 |
| `hic-est-liber` | Hic est liber | Biblical inaugural lecture | Sermones | 1 |  | 2,613 | 1 |
| `adoro-te-deuote` | Adoro te deuote | Hymn "Adoro te devote" | Preces | 1 |  | 228 | 1 |

## OD: Opera dubia authenticitate (doubtful authenticity, 13 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `de-cognitione-animae` | De cognitione animae |  | Quaestiones | 1 | 1 | 3,354 | 1 |
| `de-immortalitate-animae` | De immortalitate animae |  | Quaestiones | 1 | 1 | 5,338 | 1 |
| `de-fallaciis` | De fallaciis |  | Opuscula philosophica | 1 |  | 10,128 | 1 |
| `de-propositionibus-modalibus` | De propositionibus modalibus |  | Opuscula philosophica | 1 |  | 843 | 1 |
| `de-sortibus-recensio-brevior` | De sortibus [Recensio brevior] |  | Rescripta | 1 |  | 2,267 | 1 |
| `in-threnos` | In Threnos |  | Commentaria cursoria | 1 |  | 13,050 | 1 |
| `officium-corporis-christi-sapientia-et-missa-ego-sum-panis` | Officium Corporis Christi «Sapientia» et Missa «Ego sum panis» |  | Opera liturgica | 1 | 1 | 16,524 | 1 |
| `anima-mea` | Anima mea |  | Sermones | 1 | 1 | 107 | 1 |
| `petite-et-accipietis` | Petite et accipietis |  | Sermones | 1 |  | 2,025 | 1 |
| `sapientia-confortabit` | Sapientia confortabit |  | Sermones | 1 |  | 225 | 1 |
| `tria-retinent` | Tria retinent |  | Sermones | 1 | 1 | 386 | 1 |
| `concede-michi` | Concede michi |  | Preces | 1 | 1 | 403 | 1 |
| `acta-capitulorum-provincialium-provinciae-romanae` | Acta Capitulorum Provincialium Provinciae Romanae |  | Opera collectiva | 11 | 1 | 4,638 | 1 |

## OF: Opera aliqua false adscripta Thomae (falsely attributed to Thomas (spurious), 80 works)

| id | Title | English | Group / author | Pages | Extra pages | Words | Files |
|---|---|---|---|---:|---:|---:|---:|
| `de-natura-beatitudinis` | De natura beatitudinis |  | Thomas de Aquino | 1 |  | 1,574 | 1 |
| `de-motoribus-corporum-caelestium` | De motoribus corporum caelestium |  | Thomas de Aquino | 1 |  | 2,503 | 1 |
| `de-ordine-agendi-in-creaturis` | De ordine agendi in creaturis |  | Thomas de Aquino | 1 |  | 600 | 1 |
| `ars-musyce` | Ars musyce |  | Unknown author | 1 |  | 5,391 | 1 |
| `de-arte-musica` | De arte musica |  | Unknown author | 1 |  | 2,047 | 1 |
| `de-demonstratione` | De demonstratione |  | Unknown author | 1 |  | 984 | 1 |
| `de-intellectu-et-intelligibili` | De intellectu et intelligibili |  | Unknown author | 1 |  | 1,721 | 1 |
| `de-inventione-medii` | De inventione medii |  | Unknown author | 1 |  | 651 | 1 |
| `de-natura-loci` | De natura loci |  | Unknown author | 1 |  | 2,976 | 1 |
| `de-natura-materiae` | De natura materiae |  | Unknown author | 1 |  | 9,249 | 1 |
| `de-natura-syllogismorum` | De natura syllogismorum |  | Unknown author | 1 |  | 2,960 | 1 |
| `de-potentiis-animae` | De potentiis animae |  | Unknown author | 1 |  | 6,457 | 1 |
| `de-tempore` | De tempore |  | Unknown author | 1 |  | 5,357 | 1 |
| `de-universalibus-circa` | De universalibus «Circa» |  | Unknown author | 1 |  | 3,368 | 1 |
| `de-universalibus-quoniam` | De universalibus «Quoniam» |  | Unknown author | 1 |  | 2,785 | 1 |
| `de-universalibus-universale` | De universalibus «Universale» |  | Unknown author | 1 |  | 6,632 | 1 |
| `de-vitiis-et-virtutibus` | De vitiis et virtutibus |  | Unknown author | 1 |  | 4,817 | 1 |
| `summa-totius-logicae-aristotelis` | Summa totius Logicae Aristotelis |  | Unknown author | 1 |  | 57,001 | 1 |
| `de-usuris-in-communi` | De usuris in communi |  | Aegidius de Lessinia | 1 |  | 22,315 | 1 |
| `de-eruditione-principum` | De eruditione principum |  | Guillelmus Peraldus | 8 |  | 77,393 | 1 |
| `de-praescientia-et-praedestinatione` | De praescientia et praedestinatione |  | Leonardus Pistoriensis | 1 |  | 9,780 | 1 |
| `de-pluralitate-formarum` | De pluralitate formarum |  | Thomas de Sutton | 2 |  | 15,287 | 1 |
| `de-instantibus` | De instantibus |  | Thomas de Sutton (?) | 1 |  | 4,822 | 1 |
| `de-natura-accidentis` | De natura accidentis |  | Thomas de Sutton (?) | 1 |  | 2,074 | 1 |
| `de-natura-generis` | De natura generis |  | Thomas de Sutton (?) | 1 |  | 17,891 | 1 |
| `de-natura-verbi-intellectus` | De natura verbi intellectus |  | Thomas de Sutton (?) | 1 |  | 3,070 | 1 |
| `de-principio-individuationis` | De principio individuationis |  | Thomas de Sutton (?) | 1 |  | 1,613 | 1 |
| `de-quatuor-oppositis` | De quatuor oppositis |  | Thomas de Sutton (?) | 1 |  | 7,044 | 1 |
| `de-beatitudine` | De beatitudine |  | Unknown author | 1 |  | 13,902 | 1 |
| `de-divinis-moribus` | De divinis moribus |  | Unknown author | 1 |  | 4,950 | 1 |
| `de-humanitate-jesu-christi-d-n` | De humanitate Jesu Christi D.N. |  | Unknown author | 1 |  | 45,185 | 1 |
| `de-officio-sacerdotis` | De officio sacerdotis |  | Unknown author | 1 |  | 9,347 | 1 |
| `de-sacramento-eucharistiae` | De sacramento Eucharistiae |  | Unknown author | 1 |  | 7,471 | 1 |
| `de-venerabili-sacramento-altaris` | De venerabili sacramento altaris |  | Unknown author | 1 |  | 38,330 | 1 |
| `principium-intravit-rex` | Principium Intravit Rex |  | Unknown author | 1 |  | 1,691 | 1 |
| `de-dilectione-dei-et-proximi` | De dilectione Dei et proximi |  | Helvicus Theutonicus | 1 |  | 45,841 | 1 |
| `de-adventu-antichristi` | De adventu Antichristi |  | Jacobus de Benevento | 1 |  | 12,649 | 1 |
| `de-praeambulis-ad-judicium` | De praeambulis ad judicium |  | Jacobus de Benevento | 1 |  | 16,558 | 1 |
| `de-modo-confitendi-et-puritate-conscientiae` | De modo confitendi et puritate conscientiae |  | Matthaeus de Cracovia | 1 |  | 12,039 | 1 |
| `de-modo-studendi` | De modo studendi |  | Thomas de Aquino | 1 |  | 279 | 1 |
| `pertransibunt-plurimi` | Pertransibunt plurimi |  | Thomas de Sutton (?) | 1 |  | 7,389 | 1 |
| `in-de-somno-et-vigilia` | In De somno et vigilia |  | Adamus de Buckfield | 1 |  | 7,175 | 1 |
| `in-de-somniis` | In De somniis |  | Adamus de Buckfield | 1 |  | 4,616 | 1 |
| `in-de-divinatione-per-somnum` | In De divinatione per somnum |  | Adamus de Buckfield | 1 |  | 2,540 | 1 |
| `in-boethii-de-scholarium-disciplina` | In Boethii De scholarium disciplina |  | Guillelmus Wheatley | 1 |  | 56,487 | 1 |
| `in-boethii-de-consolatione-philosophia` | In Boethii De consolatione philosophia |  | Guillelmus Wheatley | 6 |  | 118,192 | 1 |
| `de-pulchro-et-bono` | De pulchro et bono |  | S. Albertus Magnus Super Dionysium De divinis nominibus | 1 |  | 10,972 | 1 |
| `de-fato` | De fato |  | S. Albertus Magnus Super Dionysium De divinis nominibus | 1 |  | 6,651 | 1 |
| `super-pater-noster-prima-petitio` | Super Pater noster, prima petitio |  | Aldobrandinus de Toscanella | 1 |  | 689 | 1 |
| `expositio-missae` | Expositio Missae |  | Richardus de Wedinghausen | 1 |  | 3,193 | 1 |
| `postilla-in-libros-geneseos` | Postilla in libros Geneseos |  | Unknown author | 5 |  | 129,204 | 1 |
| `super-apocalypsim` | Super Apocalypsim |  | Unknown author | 10 |  | 192,142 | 1 |
| `in-canticum` | In Canticum |  | Aegidius de Roma | 1 |  | 31,421 | 1 |
| `in-canticum--haimo-altissiodorensis` | In Canticum |  | Haimo Altissiodorensis | 1 |  | 27,128 | 1 |
| `super-apocalypsim--hugo-de-sancto-caro` | Super Apocalypsim |  | Hugo de Sancto Caro (?) | 9 |  | 183,148 | 1 |
| `in-danielem` | In Danielem |  | Johannis Michaelis | 1 |  | 55,884 | 1 |
| `in-libros-machabaeorum` | In libros Machabaeorum |  | Johannis Michaelis | 1 |  | 31,742 | 1 |
| `in-vii-epistolas-canonicas` | In VII Epistolas Canonicas |  | Nicolaus de Gorran | 8 |  | 90,409 | 1 |
| `super-matthaeum--petrus-de-scala` | Super Matthaeum |  | Petrus de Scala | 3 |  | 12,953 | 1 |
| `super-i-ad-corinthios-cap-7-10` | Super I ad Corinthios cap. 7-10 |  | Petrus de Tarantasia | 1 |  | 24,321 | 1 |
| `adaperiat-deus` | Adaperiat Deus |  | Unknown author | 1 |  | 533 | 1 |
| `que-autem-in-celis` | Que autem in celis |  | Unknown author | 1 |  | 450 | 1 |
| `sermones-dominicales` | Sermones dominicales |  | Aldobrandinus de Cavalcantibus | 1 |  | 58,583 | 1 |
| `sermones-festivi` | Sermones festivi |  | Aldobrandinus de Cavalcantibus | 1 |  | 30,074 | 1 |
| `hodiernae-festivitatis` | Hodiernae festivitatis |  | Clemens V (?) | 1 |  | 1,105 | 1 |
| `cecidit-sors` | Cecidit sors |  | Fr. Stephanus | 1 |  | 1,256 | 1 |
| `omnia-parata` | Omnia parata |  | Thomas Brito | 1 |  | 1,390 | 1 |
| `officium-de-festo-s-augustini` | Officium de festo S. Augustini |  | Unknown author | 1 |  | 1,910 | 1 |
| `ad-te-fontem` | Ad te fontem |  | Unknown author | 1 |  | 285 | 1 |
| `creator-ineffabilis` | Creator ineffabilis |  | Unknown author | 1 |  | 197 | 1 |
| `gratias-tibi-ago` | Gratias tibi ago |  | Unknown author | 1 |  | 245 | 1 |
| `laudo-glorifico` | Laudo, glorifico |  | Unknown author | 1 |  | 229 | 1 |
| `o-beatissima-et-dulcissima` | O beatissima et dulcissima |  | Unknown author | 1 |  | 498 | 1 |
| `o-deus-omnipotens` | O Deus omnipotens |  | Unknown author | 1 |  | 308 | 1 |
| `omnipotens-sempiterne-deus` | Omnipotens sempiterne Deus |  | Unknown author | 1 |  | 264 | 1 |
| `praeco-lucerna` | Praeco lucerna |  | Unknown author | 1 |  | 143 | 1 |
| `sit-jesu-dulcissime` | Sit, Jesu dulcissime |  | Unknown author | 1 |  | 132 | 1 |
| `te-deum-totius-consolationis` | Te Deum totius consolationis |  | Unknown author | 1 |  | 240 | 1 |
| `tanto-ha-virtu` | Tanto ha virtù |  | Unknown author | 1 |  | 192 | 1 |
| `poscia-che-tutte` | Poscia che tutte |  | Unknown author | 1 |  | 187 | 1 |
