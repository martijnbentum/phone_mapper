# IPA library data

`phones.tsv`: one row per IPA label, language-neutral (see
`phone_mapper/library.py` for the columns). It is the reviewed source of
truth: edit it per line.

Seeded from phraser's reviewed declarations
(`scripts/ipa_declarations/<iso>.tsv`, deu eng fra hun ita pol spa) and
phraser's Dutch lists (`scripts/build_ipa_features.py`), keeping only
language-neutral columns (no sample counts, no language notes). Where
languages declared one label differently, the IPA value was kept:
`β ð ɣ` are fricatives (Spanish declared its lenited b d g as approximants,
which IPA writes `β̞ ð̞ ɣ̞`; to be fixed in the Spanish mapping).
Derived features agree with phraser's vectors for 420 of 424
phone-language pairs; the other four are those three Spanish phones and
the tenseness of `ɔː` and `ɨ`, which languages classify differently.

`ʀ` was added from phraser's Dutch lists (German MAUS `R`). Labels in the
current inventories that are not yet in the library (descriptors to review
per language): nld `aːi eːu iu oːi yu ãː õː ɔ̃ː ɛ̃ː`; deu `p͡f ãː æ̃ː õ õː
œ̃ː ɛ̃ː ẽ`; eng `ae iə iːə oe oə oʊ æo æ̃ː õ ŋ̩ ɒɪ ɔe ɔə ɔɛ ɛə ɪiː ɾ̃ ʊʉ ʌi
ʌə ʌʉ ʌʊ ʍ ʳ ẽ`.

Status: the rows seeded from phraser's non-Dutch declarations are not
reviewed (those files were work in progress, and 248 of their 354 rows
were copied from a Dutch template); a row counts as reviewed once its
language has been reviewed here. Tenseness is left to the languages for
`ɔː` and `ɨ` (tense column empty, feature 0).
