# Conventions

## Phones

Each language has a set of phones (`phones.tsv`). A phone is a symbol of
the phone library (`phone_mapper/data/library/`) with the language's
refinements. The set holds every phone that one of the language's
sources writes, so that every label of every source maps onto a phone.

## Status

The status of a phone is decided from descriptions of the language
(grammars, handbooks, JIPA illustrations), never from the materials
transcribed: a label that a corpus uses often does not become core.

| status | meaning |
| --- | --- |
| core | in the inventory of the standard language as described: phonemes and the allophones the descriptions list |
| marginal | described, but limited: loans, a regional or stylistic variant, a reduced form |
| undescribed | written by a source (often a generic label set) but not described for the language |
| (empty) | not yet decided; the package report lists these phones |

Whether a phone is a phoneme, an allophone, a marker or a cover symbol is
a separate property (`Language.role`), derived from the relations and
features, not from the status.

## Basis

Every decision states its basis: literature, derived or convention
([overview](README.md#how-decisions-are-documented)). Each language page
has a section with its conventions and open points.

## Examples

Every core and marginal phone has at least one example word
(`examples.tsv`). The preferred source is the word list of the language's
JIPA illustration or main handbook, with the transcription taken from a
corpus that uses one of the language's alphabets (for most languages:
Common Voice aligned with WebMAUS, its canonical KAN tier). Where the
corpus lacks the word, another word is chosen and the note says so;
where the corpus never writes the phone, the transcription comes from
the literature and the source column says which one.
