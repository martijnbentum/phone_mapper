# phone_mapper documentation

phone_mapper maps the phone labels of transcription systems (CELEX,
WebMAUS, PhonItalia, CMUdict and others) onto IPA, per language, and
relates the phone sets of different sources to each other.

- [Design](design.md): levels, library, languages, alphabets,
  relations, roles.
- [Conventions](conventions.md): statuses, the basis of a decision,
  examples.
- [References](references.md): full references; second-hand ones marked.
- Languages:
  - [Dutch](languages/nld.md)
  - [English](languages/eng.md): five varieties (British, American,
    Australian, New Zealand, Scottish)
  - [French](languages/fra.md)
  - [German](languages/deu.md)
  - [Italian](languages/ita.md)
  - [Spanish](languages/spa.md)

## How decisions are documented

Every decision about a phone, a mapping or a relation states its basis:

- **literature**: a cited source states it.
- **derived**: it follows from a source or from corpus data, but no
  source states it directly (for example, an example transcription built
  from a description, or a count in a corpus).
- **convention**: a choice of this project without support in the
  literature yet. These are the points for improvement: each one needs a
  justification from the literature, or revision.

The data files (`phone_mapper/data/languages/<language>/`) give the
source of each row in their note, source or reason column; these pages
explain the decisions behind them and list the conventions and open
points per language.
