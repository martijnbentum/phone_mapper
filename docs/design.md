# Design

How phone_mapper is built: the levels of its model, the data files
behind each level, and the checks that keep them consistent. The
language pages describe the content per language; this page describes
the structure they share.

## Levels

The model has four levels.

- **Library**: IPA phones, language-neutral, with descriptors and two
  views of them, binary features and scales (`IPALibrary`,
  `ipa_library()`).
- **Languages**: the phones a language uses, with the language's
  refinements (`Language`, `language(id)`).
- **Alphabets**: one per source and notation, per language; each maps
  the source's labels onto the language's phones (`Alphabet`, `Mapping`).
- **Relations**: links between the phones of two sources where a label
  table cannot link them (`Relation`, `Language.normalise`).

Terms.

| term | meaning | example |
| --- | --- | --- |
| language | ISO 639-3 code, plus a region for a variety | `nld`, `eng-GB` |
| alphabet | one source's labels in one notation, for one language | `nld.celex_disc`, `nld.webmaus_ipa` |
| label | a string in one alphabet, as it appears in the data | DISC `K` |
| phone | named by its IPA label, with descriptors, features and scales | `ɛi` |
| mapping | label -> phone(s) in one alphabet, with a kind and a reason | DISC `K` -> `ɛi` |
| relation | phones of one source -> phones of another, with a kind | WebMAUS `ʁ` -> CELEX `r` |
| example | a word with its transcription in the language's phones | had [ɦ] ɑ t |

Calls.

```python
from phone_mapper import language
nld = language('nld')
nld.celex_disc.to_ipa('K')        # 'ɛi'
nld.celex_disc.from_ipa('ɛi')     # 'K' (main label)
nld.celex_disc.phone('K')         # the Phone, with features
nld.celex_disc.table()            # {label: ipa}; inverse() gives {ipa: label}
nld.phones['ɛi'].features
nld.example('ɦ')                  # Example('had', '[ɦ] ɑ t')
```

Each alphabet is an attribute of its language. A language that has no
data directory raises an error that names the languages available.

Data.

- Runtime data lives in the package, under `phone_mapper/data/library/`
  and `phone_mapper/data/languages/<id>/`.
- The data files are TSV files, reviewed by hand. The classes load and
  check them; they hold no knowledge of their own.
- The only general normalisation of IPA text is Unicode NFC.

### Compatibility layer

The module-level tables of the 0.1 interface remain available.

- Examples: `disc_to_ipa`, `celex_to_ipa`, `sampa_to_ipa`,
  `ipa_to_definition`, `maus.maus_sampa_to_ipa`, `cgn.cgn_to_ipa`,
  `lexique.lexique_to_ipa`, `inventory.ipa_inventory`.
- They are separate data (`phone_mapper/data/*.json` and per-source
  folders), not generated from the levels above.
- Corrections made in the language data do not reach these tables.
- `validate()` checks these tables; `report()` checks the language data
  (see [Report](#report)).

## Library

### Parts

The library is built from parts in `phone_mapper/data/library/`.

| file | columns | holds |
| --- | --- | --- |
| `consonants.tsv` | ipa, place, manner, voicing, note | base consonants; an affricate with tie bar is one base |
| `vowels.tsv` | ipa, height, backness, rounding, note | base vowels |
| `diacritics.tsv` | mark, name, applies_to, descriptor, value, note | marks that set one descriptor |
| `non_speech.tsv` | ipa, note | labels that are not sounds (WebMAUS pauses and noise) |
| `exceptions.tsv` | ipa, base, descriptor, value, note | labels that do not follow from parts |

Rows.

- Only reviewed rows are in the files: a row in the library is reviewed.
- Descriptor values are checked against fixed lists (for example
  backness: front, central, back; height: seven values from close to
  open).
- IPA labels in the files are NFC.

### Building a phone

A label is split into segments.

- A segment is a base followed by its diacritics.
- A base written as one precomposed letter keeps its own mark (`ç` is
  `c` + cedilla in NFD, and stays the base `ç`).
- `ɚ` and `ɝ` have no Unicode decomposition; they are read as `ə` and
  `ɜ` plus the rhotic hook `˞`.

The segments decide the category.

- One segment: a consonant or a vowel. Its descriptors are those of the
  base, changed by its diacritics.
- Two or more vowel segments: a diphthong. Its descriptors and binary
  features come from its first part; `Phone.parts` holds every part as a
  phone, and the descriptor `components` lists them.
- Any other sequence is not a library phone (`ValueError`).

Diacritics.

| mark | name | applies to | sets |
| --- | --- | --- | --- |
| `ː` | long | any | length long |
| `̃` | nasalized | any | nasality nasal |
| `̯` | non-syllabic | vowel | syllabic no |
| `̩` | syllabic | consonant | syllabic yes |
| `˞` | rhotacized | vowel | rhotic yes (no feature) |
| `ʰ` | aspirated | consonant | aspirated yes (spread glottis +) |

### Exceptions

Labels that do not follow from parts are listed in `exceptions.tsv`.

- Each row names a base sound and one descriptor it sets.
- `ʳ` (linking r) is `ɹ` with the descriptor optional yes; its features
  are those of `ɹ`.
- `ʳ` is not an IPA segment symbol: in the IPA, a superscript letter is a
  diacritic. It is a pronouncing-dictionary convention, kept so that a
  source's distinction survives in the tables.
- Its meaning is a relation (see [Relations](#relations) and
  [English, linking r](languages/eng.md#all-varieties-linking-r)).

### Features

Each phone has a value for each of 27 binary features.\
*Hayes 2009 (feature chart)*

- The first 25 are the set phraser used; `tap` and `trill`, from Hayes's
  chart, follow at the end, so positions 0-24 keep their meaning.
- `tap` is + for taps (`ɾ`), `trill` + for trills (`r`, `ʀ`); both are -
  for every other phone, vowels included.

- Values are `+`, `-` or `0` (not applicable, or left unspecified).
- The features are in a fixed order (`FEATURE_ORDER`); `Features.vector()`
  gives them as numbers (1, -1, 0).
- `Features` objects are immutable; `override()` and `unspecify()` return
  changed copies.
- `differs()`, `matches()` (`0` matches anything) and `distance()`
  compare two phones.

Features are derived from the descriptors, never stored.

- Consonants: from place, manner and voicing (`consonant_features`),
  then length, syllabic, nasal and aspirated.
- Vowels: from height, backness, rounding, length and nasality
  (`vowel_features`); non-syllabic sets syllabic -.
- Non-speech labels have no features.
- Library vowels have tense `0`: tenseness is set by each language (see
  [Tense](#tense)).

### Scales

The second view of the descriptors: `Phone.scales`.

The binary features fold the seven vowel heights into high and low, and
give a diphthong the features of its first part. Phones that differ in
their descriptors can then have identical features (Italian `e` and `ɛ`;
German `aɪ` and `aʊ`). The scales keep what the descriptors say.

| category | values |
| --- | --- |
| vowel | height 1-7, backness 1-3, round, long, nasal, rhotic, syllabic |
| consonant | place, manner, voicing (named values), long, nasal, syllabic, aspirated |
| diphthong | no values of its own; `parts` holds the scales of each part |

- Height: close 1, near-close 2, close-mid 3, mid 4, open-mid 5,
  near-open 6, open 7.
- Backness: front 1, central 2, back 3.
- A value the language leaves open is `None` (see [Covers](#covers)).
- Tense is not a scale: it is each language's classification and stays
  in the binary features (see [Tense](#tense)).
- `Scales.differs()` names the values that differ; for diphthongs, per
  part.
- Non-speech labels have no scales.

Use the binary features for natural classes and rules; use the scales
for phonetic comparison (vowel height and backness as ordinal values).

### Plain data

`Phone.as_dict()` returns a phone as plain, JSON-serialisable data: the
stored fields and both views. The keys are the same for every phone.

| key | value |
| --- | --- |
| ipa, language, category, status | strings (`language` None for a library phone, `status` '' when not reviewed) |
| descriptors | the articulatory descriptors (None where a cover leaves one open) |
| features | feature name to `+`, `-` or `0`, in feature order; None for non-speech |
| scales | the scale values; a diphthong as `{'parts': [...]}`; None for non-speech |
| parts | the IPA labels of a diphthong's parts |
| refinements | `tense`, `unspecified`, `adaptations` (feature, value, source, reason) and `note`, empty when unused |

The library phone a language phone refines is not included;
`phone.base.as_dict()` gives it.

### Feature values of symbols

The library describes the IPA symbol, the same for every language.

- Values follow the IPA chart and general sources only, never one
  language's descriptions.
- How a language uses a symbol differently is recorded in that language
  (see [Feature adaptations](#feature-adaptations)).

Approximants at palatal, labial-velar, labial-palatal, labiodental and
alveolar places are glides: consonantal - (`j w ɥ ʋ ɹ`).

- Consonantal means a radical obstruction in the midsagittal region of
  the vocal tract, which an approximant lacks.\
  *Chomsky & Halle 1968: 302*

Laryngeals `h ɦ ʔ`: consonantal -, sonorant -.

- Sonorant follows the IPA chart's manner: `h ɦ` are fricatives, `ʔ` a
  plosive.
- Consonantal -: the glottis is not in the mouth.\
  *Chomsky & Halle 1968: 302*
- `h ɦ` have spread glottis +, `ʔ` constricted glottis +.

Palatal consonants `ɲ ç ʎ j`: dorsal, not coronal.

- Consonants made with the body of the tongue are noncoronal.\
  *Chomsky & Halle 1968: 304-305*

Strident: labiodental, alveolar, postalveolar and alveolo-palatal
fricatives and affricates.

- Labiodental against bilabial is a general case of strident against
  nonstrident (`f v` +).\
  *Chomsky & Halle 1968: 329*
- Uvular stridency depends on the language (`ʁ` -).\
  *Chomsky & Halle 1968: 305*

Other values.

- Schwa `ə` and the close central vowels `ɨ ʉ` are central: front -,
  back -.
- `a` is open front, as on the IPA chart.
- Labials have anterior `0`: anterior applies to coronals.
- The tap `ɾ` is continuant +.\
  *Hayes 2009 (feature chart)*
- A fricative at a labial-velar place (`ʍ`) is a glide with friction:
  consonantal -, sonorant -, spread glottis +.\
  *Hayes 2009 (feature chart)*
- The rhotic hook changes no feature: `ɚ` has the features of `ə`.

### Cross-check

The library is compared with PanPhon in a test.

- Every part of every language phone must be a PanPhon segment.
- Features must agree with PanPhon, apart from a reviewed list of known
  differences (for example `a ə` back, labials anterior, `ʋ` consonantal,
  the laryngeals).
- PanPhon is a development dependency only.

## Languages

A language is a subset of library phones with refinements.

- Its phones are listed in `languages/<id>/phones.tsv`.
- Every label of every alphabet of the language maps onto one of its
  phones, so the set holds every phone that a source of the language
  writes.
- A language phone keeps a reference to its library phone (`base`);
  `phone.base.features` gives the features of the IPA symbol.

### Phones file

`phones.tsv` has the columns ipa, status, tense, unspecified, note.

| column | meaning |
| --- | --- |
| ipa | the library label |
| status | core, marginal, undescribed; empty = not yet decided |
| tense | tense, lax or empty (vowels and diphthongs only) |
| unspecified | features the language leaves open, comma separated |
| note | the source and remarks |

The statuses are defined in [conventions](conventions.md#status).
Status is separate from the role of a phone (see [Roles](#roles)).

### Tense

Tenseness is the language's classification, not the symbol's.

- Library vowels have tense `0`.
- Each language sets tense or lax per vowel and diphthong in its
  `phones.tsv`.
- The same symbol can differ between languages and varieties.

### Covers

A cover is a phone whose language leaves some features open.

- The `unspecified` column names the features; they are set to `0`.
- The descriptors those features follow from are open too (`None` in
  `descriptors` and `scales`): Dutch `r` has no place and no manner,
  Dutch `x` no place. `base.descriptors` keeps the symbol's values.
- Example: Dutch `r` has its place features unspecified, since every
  Dutch source writes one r for any r (see
  [Dutch, covers](languages/nld.md#covers-derived-r-x-ɣ)).
- The label stays the library label.

### Feature adaptations

A language may use a symbol with a different feature value.

- Recorded in `languages/<id>/feature_adaptations.tsv`, columns ipa,
  feature, value, source, reason; one row per phone and feature.
- A row names a feature (value `+`, `-` or `0`) or a descriptor (place,
  manner, voicing, height, backness, rounding, with one of its values).
- A descriptor adaptation changes the descriptors, and the features are
  derived again from them; feature adaptations apply after that.\
  Example: Spanish `β ð ɣ` manner approximant (see
  [Spanish](languages/spa.md)).
- Source and reason are required.
- The language phone's features are the library features with the
  adaptations applied.
- Example: German `ʁ` sonorant + (see
  [German](languages/deu.md)).

Order of preference for a deviation from the symbol.

- Fix the mapping (map the label to the phone meant).
- Leave features unspecified (a cover).
- Adapt a feature value, with source and reason.

### Examples

Example words are in `languages/<id>/examples.tsv`.

- Columns: word, ipa, phones, source, note.
- ipa is the word's transcription in the language's phones, separated by
  spaces; phones names the phone(s) it illustrates.
- The first word for a phone is its main example.
- `Language.example(ipa)`, `Language.examples(ipa)`,
  `Language.example_table()`; `Example.in_alphabet(name)` writes the
  word in one alphabet's main labels.
- How examples are chosen: [conventions](conventions.md#examples).

### Varieties

A variety is a language of its own (`eng-GB`, `eng-US`).

- Its phones, alphabets and examples are written out in full.
- Differences on shared phones are declared in a differences file with a
  reason; a test checks that every difference is declared.
- Code does not distinguish a language from a variety.

## Alphabets

An alphabet is one source's labelling of one language.

- Each source is its own alphabet, also when it writes IPA.
- Names are `<source>_<notation>`: `celex_disc`, `celex_clx`,
  `webmaus_sampa`, `webmaus_ipa`.
- The language makes the source specific: `nld.webmaus_sampa` is Dutch
  WebMAUS.
- A source with one notation has its name only (`arpabet`, `lexique`,
  `phonitalia`).
- Mapping an `_ipa` alphabet to phones normalises that source's IPA
  output.

### Mapping files

One file per alphabet: `languages/<id>/mappings/<alphabet>.tsv`.

| column | meaning |
| --- | --- |
| label | the source's label |
| ipa | the phone, or phones separated by spaces |
| kind | exact, variant or sequence |
| variant_of | for a variant: the main label |
| source_ipa | what the source document says, when it differs from the phone chosen |
| reason | why |

Every label of the source is listed, identity rows included.

- A forgotten label then shows up as missing, instead of being read as a
  valid but wrong phone.

### Mapping kinds

| kind | meaning | inverse |
| --- | --- | --- |
| exact | the label spells the phone | yes |
| variant | another label for a phone that has a main label in the same alphabet | no: `from_ipa` gives the main label |
| sequence | the label stands for several phones | no |

Label tables are one-to-one and invertible.

- Each phone has at most one exact label per alphabet; further labels
  are variants.
- `table()` gives `{label: ipa}`; `inverse()` gives `{ipa: label}` for the
  exact rows.
- Merges and splits between sources are relations, not mappings.

### Overrides

An override is a mapping whose phone differs from what the source says.

- In most alphabets: `source_ipa` is filled.
- In an `_ipa` alphabet the label is what the source says: a label that
  differs from its phone is the override, and `source_ipa` stays empty.
- `Alphabet.overrides()` lists them; the report warns for one without a
  reason.

### Checks at load

A language does not load when its alphabets break a rule.

- A label occurs twice in one alphabet.
- A label maps to a phone that is not a phone of the language.
- Two exact rows map to the same phone.
- A variant points to a label that is not an exact row, or to another
  phone.
- `variant_of` is set without kind variant, or a sequence has one phone.
- `source_ipa` equals the phone, or is set in an `_ipa` alphabet.
- A label of an `_ipa` alphabet is not NFC.

## Relations

A relation links phones of one source to phones of another, where the
one-label-one-phone tables cannot.

- The two sources write the same sound with different symbols, or cut
  the sound stream differently, or one distinguishes what the other does
  not.
- A relation works on phones (IPA), after the label tables.
- A source is the first part of an alphabet name (`celex` for
  `celex_disc` and `celex_clx`); its phone set is the union of the
  phones its alphabets use (`Language.source_phones`).

### Relation files

One file per direction, in the language's folder.

- `languages/<id>/relations/<from>__<to>.tsv`, for example
  `deu/relations/webmaus__celex.tsv`.
- Across varieties the target names its variety:
  `eng-US/relations/arpabet__eng-GB.celex.tsv`.
- Columns: from, to, kind, condition, exceptions, source, reason.
- from and to are phones separated by spaces; an empty to means the
  phones are dropped.
- Every row needs a reason.
- The phones are checked against the two sources' phone sets at load.

### Kinds

| kind | shape | example |
| --- | --- | --- |
| symbol | same sound, different symbol | WebMAUS eng-US `iː` = ARPAbet `i` |
| merge | several phones -> one: the target does not distinguish them | WebMAUS `ʁ`, `ɐ̯` -> CELEX `r` |
| split | one phone -> several, by context | CELEX `r` -> `ʁ` in the onset |
| sequence | phones cut differently, or dropped | PhonItalia `t t` -> WebMAUS `tː`; WebMAUS `ʔ` -> nothing |
| nearest | no equivalent; the closest phone, approximate | ARPAbet `ɨ` -> CELEX `ɪ` |

Direction is stated per row and never derived.

- The reverse of a merge is a split, in its own file.
- The inverse of a split loses information: it cannot be undone without
  context.\
  *Bale & Reiss 2018 (section 25.3)*

### Conditions

A condition is the context in which a relation applies.

- An empty condition: the relation always applies.
- A condition is written out as text; exceptions are listed in their
  own column (German Kuchen – Kuhchen for `x`/`ç`).
- The elsewhere case is left implicit or stated as its own row (German
  `ç` -> `ç` elsewhere).\
  *Bale & Reiss 2018: 201-204*
- Conditions need not be natural classes, and a relation may need
  exceptions: the formal model is a guide, the data are messy.

### Stages

Stage 1: unconditional relations are applied.

- `Language.normalise(phones, source, target)` rewrites a phone sequence
  of one source into the phone set of another.
- At each position the longest matching unconditional relation applies.
- A phone without a relation is kept; when it is not in the target's
  phone set, it is reported as unmapped. Non-speech labels pass.
- The result (`Normalised`) has `phones`, `unmapped` and `applied`.

Stage 2: conditional relations are stored, not applied.

- Splits and conditioned sequences are data with their condition
  written out.
- An unconditional row for the same phones is the default; for `ʳ` the
  default is nothing, and `ɹ` before a vowel-initial word is a
  conditional row.

Example.

```python
deu = language('deu')
deu.normalise(['ʁ', 'aː', 't'], 'webmaus', 'celex').phones   # ['r', 'aː', 't']
```

## Roles

The role of a phone says what it is in the language's phonology:
`Language.role(ipa)`.

| role | derived from |
| --- | --- |
| non-speech | category non-speech |
| cover | features left unspecified in `phones.tsv` |
| marker | a library exception with optional yes (`ʳ`) |
| allophone | the output of a split relation |
| phoneme | otherwise |

Role and status are separate.

- Status says how central and how described a phone is; role says what
  it does.
- A phone can be core and an allophone (German `ç` and `x`).
- The role is derived, not stored: "allophone of what, where" is
  relation information and is not stated twice.

## Report

`report()` lists what deserves a look; structural errors already stop a
language from loading (see [Checks at load](#checks-at-load)).

```python
from phone_mapper import report
r = report()        # every language; report('nld') for one
r.warnings
print(r)
```

Per phone.

- Warning: no status (speech phones).
- Warning: no alphabet maps to the phone.
- Warning: a core or marginal phone without an example word.
- Warning: an adaptation that equals the library value.
- Warning: front + and back +, or high + and low +, together.
- Info: with its adaptations, the phone has the features of another
  library symbol; the two are shown with their descriptions and code
  points.

Per language.

- Info: counts of adaptations, covers and overrides, and phones per
  status.
- Warning: an override without a reason.

Across languages.

- Info: one row per symbol and feature that languages adapt, with the
  languages that keep the library value.
- Counts are information only: no number of differences counts as too
  many.

## Conventions and open points

### Conventions (no support in the literature yet)

1. Spaces separate phones in a transcription.\
   A label without spaces is one phone; two vowels in one label are a
   diphthong (`ɛi`), written as the sources do, without a non-syllabic
   mark; a hiatus is two labels (`e i`).
2. A diphthong takes its descriptors and binary features from its first
   part; its scales hold every part.
3. `ʳ` is a library exception (`ɹ`, optional yes) and its role is
   marker.\
   It keeps a source's distinction; its meaning is a relation.
4. The role of a phone is derived, not stored (see [Roles](#roles)).\
   It may need revision when derived roles turn out wrong.
5. Varieties are languages written out in full, with declared
   differences, instead of one variety built on another.
6. Height has seven values; the IPA chart labels four.
7. The library holds only rows that a language needs.

### Open

1. Unspecified against not applicable.\
   A cover sets its open features to `0`, the value also used for "does
   not apply" (anterior of a labial), so the binary features cannot tell
   the two apart. The scales can: an open value is `None`.
2. A cover per source.\
   A source that writes uvular and alveolar r apart would need `ʀ`, `r`
   and a cover r in one language, two of them named `r`; the model
   cannot hold that.
3. Stage 2 of the relations.\
   Conditions are free text; a machine-readable form (before or after a
   phone class, within a syllable, at a word boundary) and their
   execution are not built. Conditions across words (linking r) lie
   outside what a label sequence shows.
4. Relations for `nld`, `eng-AU`, `eng-NZ`, `eng-SC` and `fra`, `spa` are
   not built.
5. A feature for rhotic.\
   Without it `ɚ` has the features of `ə`; the scales tell them apart
   (rhotic).
6. `ɐ` low + (from the height rule for near-open vowels); PanPhon gives
   low -. With low -, `ɐ` and `ə` would get identical features; the
   scales give `ɐ` height 6 and `ə` height 4 either way.
7. Labels with three vowel parts (English `ɪiː`) are built as
   diphthongs; whether they need a category of their own is open.
8. Feature adaptations: whether phones without a difference get a row,
   and whether tense moves into the adaptations file.
9. The compatibility layer is to be removed in one release once every
   language of the 0.1 tables is in the language data.
10. Scales still to add.\
    Consonant place and manner are named values, not yet ordinal;
    backness has three values (the IPA chart also has near-front and
    near-back); the scales give the symbol's values, with no
    per-language vowel qualities yet (a broad transcription's symbol is
    an approximation of the vowel).
