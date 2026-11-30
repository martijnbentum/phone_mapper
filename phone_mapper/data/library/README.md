# IPA library data

The library is built from parts (see `phone_mapper/library.py`):

| file | columns |
| --- | --- |
| `consonants.tsv` | ipa, place, manner, voicing, note |
| `vowels.tsv` | ipa, height, backness, rounding, note |
| `diacritics.tsv` | mark, name, applies_to, descriptor, value, note |
| `non_speech.tsv` | ipa, note |

Long, nasal and other modified phones and diphthongs are not listed: they
follow from a base sound plus diacritics, or from vowel parts. Only rows
reviewed here go in; a row in these files is reviewed. The rows hold what
Dutch needs, plus the German additions and the English
additions (`ɹ`, syllabic mark U+0329); open points in
working notes.

The 44 base sounds are a draft for the Dutch review,
taken from the earlier flat library (which was seeded from phraser). That
flat library is in git history (`phones.tsv` before 0.2.x).
Composed Dutch phones agree with its rows apart from tense, which the
library no longer holds: each language sets it (,
working notes).
