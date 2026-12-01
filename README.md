# phone_mapper

Phoneme mapping between IPA, SAMPA, CELEX, DISC, CGN, ARPAbet, Baldey,
COOLEST and WebMAUS (per language) transcription systems.

Ported from `phoneme_mapper.py` in
[diphone_perception](https://github.com/martijnbentum/diphone_perception).

## Installation

```bash
pip install git+https://github.com/martijnbentum/phone_mapper
```

Requires Python 3.12+. No runtime dependencies.

## Usage

```python
from phone_mapper import Mapper

mapper = Mapper()

# General mappings are attributes:
mapper.disc_to_ipa['p']         # 'p'
mapper.ipa_to_sampa['tʃ']       # 'tS'
mapper.celex_to_ipa['w']        # 'ʋ' (w is realised as ʋ in Dutch)

# Example words per language:
mapper.ipa_to_example_words['nld']['p']    # 'put'
mapper.ipa_to_example_words['deu']['p']    # 'Pakt'
```

Phoneme sets tied to a particular language, corpus, or experiment
rather than a cross-language system (ARPAbet, CGN, Baldey, COOLEST,
diphone, MAUS) each live in their own module:

```python
from phone_mapper import arpabet, baldey, cgn, coolest, diphone

arpabet.arpabet_to_disc['AA']   # '#' (English CELEX DISC)
arpabet.disc_to_arpabet_nearest['7']  # 'IH' (peer, CMUdict P IH1 R)
arpabet.arpabet_to_example_words['IY']  # 'b(ea)t'
cgn.cgn_to_ipa['A~']            # 'ɑ̃ː'
baldey.baldey_to_disc['A+']     # 'M'
coolest.coolest_to_ipa['i']     # 'iː'
diphone.to_ipa['sh']            # 'ʃ'
```

ARPAbet follows the usual ARPAbet -> IPA conversion: American vowel
qualities without length marks. MAUS English and CELEX English write the
same vowels differently, so comparing CMUdict transcriptions with MAUS
alignments needs a mapping step; the labels do not match one to one:

| vowel (example) | ARPAbet | MAUS English (BAS, US and GB) | CELEX English |
| --- | --- | --- | --- |
| bean | `IY` `i` | `iː` | `iː` |
| boon | `UW` `u` | `uː` | `uː` |
| balm; bot (US) | `AA` `ɑ` | `ɑː`; `ɒ` | `ɑː`; `ɒ` |
| caught, story | `AO` `ɔ` | `ɔː` | `ɔː` |
| bird | `ER` `ɝ` | `ɜː`, US `ɝ` | `ɜː` |
| boat | `OW` `oʊ` | `əʊ` | `əʊ` |

`AA` covers both balm and (American) bot, which MAUS and CELEX split into
`ɑː` and `ɒ`, so no single relabelling makes the two agree.

WebMAUS alignments (SAMPA output) have one table per language, keyed by
ISO 639-3 code (`nld`, `eng`, `fra`, `deu`, `hun`, `ita`, `pol`, `spa`):

```python
from phone_mapper import maus

maus.maus_sampa_to_ipa['eng']['aI']    # 'aɪ'
maus.maus_sampa_to_ipa['spa']['r']     # 'ɾ' (tap; BAS table says r)
maus.maus_sampa_to_ipa['eng']['tS']    # 't͡ʃ'
maus.maus_sampa_to_ipa['nld']['<p:>']  # '(...)' (pause)
maus.ipa_to_maus_sampa['nld']['(...)'] # '<p:>'
maus.bas_maus_sampa_to_ipa['spa']['r'] # 'r' (BAS table as published)
```

Keys are MAUS symbols, which are not always strict SAMPA (`d_j` where
SAMPA writes `d'`). English merges the us, gb, au, nz and sc variant
tables, which agree on every shared symbol.

The BAS tables give each symbol's generic IPA across languages (`R` is
always the uvular trill). `maus_sampa_to_ipa` applies reviewed
per-language corrections (`data_sources/maus/corrections_<iso>.tsv`, each
with example words from Common Voice alignments) and normalises notation:
NFC, tie bars on affricates, palatalisation before length. Dutch has three
reviewed corrections (`w` -> `ʋ`, `ui` -> `œy`, `EI` -> `ɛi`); the CGN
WebMAUS store still has `w`, which `inventory.ipa_aliases['nld']` maps.

Per-language CELEX tables and phone inventories, keyed by ISO 639-3 code
(see `docs/` for the languages):

```python
from phone_mapper import celex_disc, inventory

celex_disc.disc_to_ipa['nld']['w']     # 'ʋ'
celex_disc.celex_to_ipa['nld']['Q:']   # 'ɔː' (zone)
celex_disc.disc_to_ipa['nld']['}']     # 'ʏ' (put)
inventory.ipa_inventory['nld']['œy']   # 'diphthong'
inventory.ipa_sources['nld']['œy']     # tables that produce the label
inventory.normalize('ʉ', 'nld')        # 'ʏ' (older legacy Dutch label)
```

French has no CELEX; its source lexicon is Lexique 3.83, whose `phon`
code looks like SAMPA but differs (`N` is ɲ, `@` is ɑ̃, `°` is schwa).
Its labels equal the MAUS French labels:

```python
from phone_mapper import lexique

lexique.lexique_to_ipa['fra']['N']     # 'ɲ' (agneau)
lexique.lexique_to_ipa['fra']['@']     # 'ɑ̃' (chanter)
lexique.ipa_to_lexique['fra']['ʁ']     # 'R'
```

Each language's tables may only produce labels in that language's
inventory, and aliases are per language, so a change for one language
cannot affect another. Labels use one notation: NFC, IPA g (U+0261, not
the keyboard g U+0067), and a tie bar on every affricate (`d͡ʒ`). Reviewed
languages have snapshot tests (`tests/snapshots/<iso>.json`); a deliberate
change updates the snapshot in the same commit. The shared `disc_to_ipa`,
`celex_to_ipa` and `sampa_to_ipa` tables are kept unchanged for now and
will be replaced by the per-language tables
(`docs/design.md`, Compatibility layer).

Module-level helpers:

```python
from phone_mapper import ipa_to_definition, counts, validate, show

ipa_to_definition['p']   # 'voiceless bilabial plosive'
counts()                 # entry counts per phoneme set
validate()               # list of mapping inconsistencies (empty if OK)
show()                   # print IPA/SAMPA/CELEX/DISC/CGN/ARPAbet table
```

## Data

The `celex` and `disc` mappings both come from the CELEX lexical
database: `celex` is CELEX's SAM-PA variant (close to SAMPA, with nine
vowel symbols of its own), while DISC is CELEX's compact alphabet that
encodes every phoneme as a single character. DISC is shared by the
Dutch, English, and German CELEX lexicons, so it lives at the top
level, not in a language folder.

All mappings live in JSON files under `phone_mapper/data/`, one mapping
per file. A bidirectional file named `x_to_y.json` stores exactly two
dicts under the keys `x_to_y` and `y_to_x` (for example `disc_to_ipa.json`
holds `disc_to_ipa` and `ipa_to_disc`); the loader derives the key names
from the filename.

Files directly in `data/` are the general mappings loaded by the
`Mapper`. `data/example_words/<iso>.json` holds the example words of one
language (ISO 639-3 code: `nld`, `eng`, `deu`, `fra`); the `Mapper` loads them
as `ipa_to_example_words[iso]`, and adding a language means adding a file
and its code to `mapper.example_word_languages`. Each remaining subfolder
(`data/arpabet/`, `data/cgn/`, `data/baldey/`, `data/coolest/`,
`data/maus/`, `data/celex/` for `celex_disc`, `data/lexique/`,
`data/inventory/`) belongs to
the module of the same name, not to the `Mapper`.

`data/celex/<iso>.json` and `data/inventory/<iso>.json` are generated:
`scripts/build_celex_disc.py` takes the shared CELEX tables, restricted to
the language's DISC symbols, plus the reviewed
`data_sources/celex/overrides_<iso>.tsv`; `scripts/build_inventory.py`
collects every label the language's tables produce, types it from
`ipa_to_definition`, and adds `data_sources/inventory/aliases_<iso>.tsv`.
Run them after `build_maus_maps.py`. `data/lexique/<iso>.json` is built
by `scripts/build_lexique.py` from `data_sources/lexique/lexique_<iso>.tsv`
(run it before `build_inventory.py`).

`data/maus/<iso>.json` holds `maus_sampa_to_ipa` and `ipa_to_maus_sampa`
for one language. These files are generated from the BAS WebMAUS phoneme
tables in `data_sources/maus/` (not packaged) with
`.venv/bin/python scripts/build_maus_maps.py`; edit the build script or
the source tables, not the JSON.

## Development

```bash
uv venv .venv --python 3.12
uv sync
.venv/bin/python -m pytest
```

## License

MIT — see [LICENSE](LICENSE).
