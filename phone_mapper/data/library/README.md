# IPA library data

The library is built from parts (see `phone_mapper/library.py`):

| file | columns |
| --- | --- |
| `consonants.tsv` | ipa, place, manner, voicing, note |
| `vowels.tsv` | ipa, height, backness, rounding, note |
| `diacritics.tsv` | mark, name, applies_to, descriptor, value, note |
| `exceptions.tsv` | ipa, base, descriptor, value, note (symbols not built from parts, e.g. linking r `ʳ`) |
| `non_speech.tsv` | ipa, note |

Long, nasal and other modified phones and diphthongs are not listed: they
follow from a base sound plus diacritics, or from vowel parts. Every row
in these files is reviewed. The rows hold what the languages in
`phone_mapper/data/languages/` need. Tense is not held by the library:
each language sets it. The design is described in `docs/design.md`
(Library), with its open points.
