# English (`eng-GB`, `eng-US`, `eng-AU`, `eng-NZ`, `eng-SC`)

English is stored as five varieties. Each is a language of its own, with
its own phones, alphabets and examples. This page first describes what
the varieties share, then each variety in turn.

## Varieties

| id | variety | main description | alphabets |
| --- | --- | --- | --- |
| `eng-GB` | Southern British English (RP) | Roach 2004 | `celex_disc`, `celex_clx`, `webmaus_sampa`, `webmaus_ipa` |
| `eng-US` | General American | Hillenbrand 2003 | `arpabet`, `webmaus_sampa`, `webmaus_ipa` |
| `eng-AU` | Standard Australian English | Cox & Palethorpe 2007 | `webmaus_sampa`, `webmaus_ipa` |
| `eng-NZ` | New Zealand English | Bauer et al. 2007 | `webmaus_sampa`, `webmaus_ipa` |
| `eng-SC` | Scottish Standard English | Wikipedia: *Scottish English*; McMahon 2020 | `webmaus_sampa`, `webmaus_ipa` |

Why the varieties are separate languages.

- The sources are tied to one variety: CELEX English is British,
  ARPAbet (CMUdict) is American, and BAS has one WebMAUS map per variety
  (derived).
- Many differences between English sources are accent differences. Example:
  ARPAbet `AA` covers both the PALM and the LOT vowel, which British
  sources keep apart (see eng-US, Relations).\
  *McMahon 2020: 102*
- Ids are ISO 639-3 plus a region. They are not strict BCP-47, which
  writes `en-GB`.

Shared phones and declared differences.

- Every variety is written out in full; no variety inherits from another.
- A phone that a variety shares with `eng-GB` has the same status and
  tense, unless a declared difference says otherwise
  (`data_sources/varieties/eng.tsv`, one row per difference with a
  reason).
- A test checks that every difference is declared.

Common Voice English: the variety of a clip's labels (derived).

- The variety of the labels is the WebMAUS model that aligned the clip,
  not the speaker's accent.
- The model is not stored with the alignments. It was reconstructed per
  clip from the labels: four models have labels of their own (US `` 3` ``
  `N=` `h\`; AU `Ii:` `QI` `U}` `VU` `Vi` `{o`; NZ `i:@`; SC `@~` `E@`
  `O@` …); GB has none.
- The New Zealand clips write r as `r` (26.1 per 1,000 labels, never
  `r\`), the Australian clips as `r\` (26.3 per 1,000). So the New Zealand
  clips were aligned with the NZ model, not the AU model.

| WebMAUS model | Common Voice accents | clips | share |
| --- | --- | --- | --- |
| eng-US | (empty), us, canada, other, philippines, malaysia, bermuda, singapore, southatlandtic | 406,845 | 83.0% |
| eng-GB | england, indian, african, ireland, hongkong, wales | 64,526 | 13.2% |
| eng-AU | australia | 12,930 | 2.6% |
| eng-NZ | newzealand | 2,952 | 0.6% |
| eng-SC | scotland | 3,126 | 0.6% |

## All varieties: consonants

### Consonants (literature)

Shared inventory: /p b t d k ɡ f v θ ð s z ʃ ʒ h t͡ʃ d͡ʒ m n ŋ l ɹ j w/.

- RP.\
  *Roach 2004: 240*
- General American.\
  *Hillenbrand 2003: 122*
- Australian English.\
  *Cox & Palethorpe 2007: 342*
- New Zealand English: no difference in the number of consonant phonemes
  from comparable varieties.\
  *Bauer et al. 2007: 97-98*
- Most accents of English share one consonant inventory.\
  *McMahon 2020: 102*

Systemic differences: /x/ and /ʍ/.

- Scottish Standard English (SSE) and Scots have /x/, contrasting with
  /k/ (loch – lock); other accents lack it.\
  *McMahon 2020: 102*
- SSE, Scots and NZE contrast /w/ and /ʍ/ (witch – which).\
  *McMahon 2020: 102*
- For most New Zealanders /ʍ/ is no independent phoneme; some
  conservative or southern speakers keep it.\
  *Bauer et al. 2007: 97*

| phone | eng-GB | eng-US | eng-AU | eng-NZ | eng-SC |
| --- | --- | --- | --- | --- | --- |
| x | marginal | marginal | undescribed | undescribed | core |
| ʍ | (no label) | marginal | undescribed | marginal | core |

### r: one sound, written ɹ (literature)

English /r/ is one sound, an approximant.

- RP /r/ is usually a post-alveolar approximant [ɹ].\
  *Roach 2004: 241*
- Australian /r/ is an alveolar approximant.\
  *Cox & Palethorpe 2007: 343*
- /r/ is an alveolar or slightly retroflex approximant in SSBE and GA.\
  *McMahon 2020: 106*

Consequence for the labels.

- Every r label maps to ɹ: CELEX `r`, ARPAbet `R`, WebMAUS `r`, `R`
  and `r\`.
- BAS gives `r` the generic value alveolar trill and `R` uvular trill;
  for English both are corrected to ɹ (literature, the descriptions
  above).
- In SSE /r/ is often a tap between vowels; no WebMAUS Scottish label
  writes the tap (open 9).\
  *McMahon 2020: 106*

### Syllabic consonants (literature)

Syllabic l̩ m̩ n̩ ŋ̩.

- In RP /m n ŋ l r/ may be syllabic in place of a weak syllable (bottle,
  button).\
  *Roach 2004: 241*
- In Australian English: bottle, bottom, button, cotton.\
  *Cox & Palethorpe 2007: 343*
- m, n, l and r can be a syllable nucleus in English generally; the
  basis for eng-US and eng-NZ.\
  *Wikipedia: English phonology*
- No source writes a syllabic r; no phone for it (derived).
- ŋ̩ is written by CELEX (eng-GB) and the WebMAUS US map (eng-US) only.
- eng-SC has none: the WebMAUS Scottish map has no syllabic label.

How the corpora write them (derived: Common Voice).

- The GB, US and AU canonical tiers write ə + consonant (bottle `ə l`).
- The US model writes `l= m= n=` in the realised tier only.
- The NZ model writes syllabic labels in the canonical tier (little,
  even).

### Glottal stop and flap (literature)

Glottal stop [ʔ], mostly for /t/.

- RP: syllable-final /p t k t͡ʃ/ are often preceded by [ʔ]; /t/ is
  sometimes replaced by it, mainly before a syllabic nasal (button
  [bʌʔn̩]).\
  *Roach 2004: 240-241*
- Australian English: [ʔ] for /t/ syllable-finally before syllabic /n/
  and other sonorants.\
  *Cox & Palethorpe 2007: 343*
- NZE: word-final /t/ (less often /p k/) is increasingly reinforced or
  replaced by [ʔ].\
  *Bauer et al. 2007: 100*
- General American: /t/ as [ʔ] after a vowel or liquid, before a
  syllabic n or a consonant.\
  *Wikipedia: General American English*
- Status: core in eng-GB, eng-US, eng-AU, eng-NZ; marginal in eng-SC
  (colloquial allophone of /t/; see eng-SC).

Flap [ɾ] of /t d/.

- General American: the narrow transcription writes a flap (disputing).\
  *Hillenbrand 2003: 125*
- Australian English: between vowels before a weak vowel (butter, water)
  and before syllabic l and m (bottle, bottom).\
  *Cox & Palethorpe 2007: 343*
- NZE: /t/ between vowels is usually voiced, possibly tapped.\
  *Bauer et al. 2007: 100*
- Status: core in eng-US, eng-AU, eng-NZ. The GB and SC WebMAUS maps have
  no flap label, and Roach describes none.

## All varieties: linking r

### Non-rhotic and rhotic varieties (literature)

Where /r/ occurs.

- In non-rhotic accents /r/ occurs only before a vowel; in rhotic accents
  in all positions.\
  *McMahon 2020: 108*
- Non-rhotic: RP, Australian English, NZE.\
  *McMahon 2020: 102; Cox & Palethorpe 2007: 343; Bauer et al. 2007: 98*
- Rhotic: GA and SSE.\
  *McMahon 2020: 102, 108*

Linking and intrusive r.

- Linking r: an r-sound at a word boundary before a vowel (here it is),
  where the word alone has none (here).\
  *Mompean 2022: 246*
- Intrusive r: the same where the spelling has no r (idea of).\
  *Mompean 2022: 246*
- Australian English: linking r is typical within and across words;
  intrusive r is common.\
  *Cox & Palethorpe 2007: 343*

### How CELEX writes it

A symbol of its own.

- CELEX English writes a possible linking r as DISC `R`, CELEX notation
  `r*`; the guide's IPA column writes `*` (guide example: father).\
  *CELEX English guide: Table 3, p. 4-25*
- 9,902 CELEX English forms contain it (derived: count).
- No WebMAUS map and no ARPAbet label writes a linking r (derived).

### How phone_mapper writes it (convention 2)

One phone, `ʳ`.

- `ʳ` (U+02B3) is a library exception: ɹ marked optional, with the
  features of ɹ.
- It is not an IPA segment symbol: in the IPA a superscript letter is a
  diacritic.

Its meaning is a relation.

- `ʳ` -> ɹ before a vowel-initial word; `ʳ` -> nothing elsewhere.
- Without context (an isolated word) the default is nothing: the
  citation form.
- Toward ARPAbet (rhotic GA) `ʳ` -> ɹ (CMUdict car `K AA1 R`).
- The condition lies outside the word. Conditional relations are
  documented but not executed yet (open 1).

## All varieties: vowels

### The same vowels, different symbols (literature)

Lexical sets as the common reference.

- Wells's standard lexical sets name each vowel by a keyword (KIT,
  DRESS, TRAP …), so that accents can be compared set by set.\
  *McMahon 2020: 87-88*
- The NZE description identifies its vowels by these sets.\
  *Bauer et al. 2007: 98*

The choice of symbol is free.

- Where a vowel lies between two cardinal values either symbol may be
  chosen; the English vowel of get is the example.\
  *IPA 1999: 30*
- A phonologist may choose symbols close to each accent's main
  allophone, or common symbols across accents.\
  *McMahon 2020: 89-90*
- Several RP symbols lie far from their cardinal values (/æ ɔː uː ʌ e/),
  for historical reasons.\
  *Roach 2004: 241*
- The Australian description uses the set of Harrington et al. (1997),
  replacing Mitchell's (1946), which reflects a British rather than an
  Australian standard.\
  *Cox & Palethorpe 2007: 345, citing Harrington et al. 1997 and
  Mitchell 1946 (second-hand)*

### How phone_mapper handles it (convention 1)

Each source's symbol is a phone of its own (convention 1).

- Same vowel, different symbol: two phones, joined by a relation of kind
  `symbol`.
- DRESS: CELEX ɛ, Roach and WebMAUS e (eng-GB).
- FLEECE: WebMAUS iː, GA i (eng-US).

A WebMAUS model's symbols for a variety's vowels (the WebMAUS symbol
rule).

- The status of a vowel comes from the description (literature). Which
  WebMAUS label stands for that vowel is read from what the model writes
  (derived).
- The US, NZ and SC models write the variety's vowels with symbols of
  another variety (RP-style or Australian-style). These symbols are core,
  with the description's symbol in the note.
- The AU model writes the Harrington et al. symbols; its British-style
  and older diphthong labels are rarely or never used and are
  undescribed.

### Correspondences: eng-GB and eng-US

· = not written by the source or not determined from the data.

| set | Roach 2004 | WebMAUS gb | CELEX | Hillenbrand 2003 | ARPAbet | WebMAUS us |
| --- | --- | --- | --- | --- | --- | --- |
| KIT | ɪ | ɪ | ɪ | ɪ | ɪ `IH` | ɪ |
| DRESS | e | e | ɛ | ɛ | ɛ `EH` | ɛ |
| TRAP | æ | æ | æ | æ | æ `AE` | æ |
| STRUT | ʌ | ʌ | ʌ | ʌ | ʌ `AH` | ʌ |
| LOT | ɒ | ɒ | ɒ | ɑ | ɑ `AA` | ɒ |
| FOOT | ʊ | ʊ | ʊ | ʊ | ʊ `UH` | ʊ |
| FLEECE | iː | iː | iː | i | i `IY` | iː |
| GOOSE | uː | uː | uː | u | u `UW` | uː |
| PALM | ɑː | ɑː | ɑː | · | ɑ `AA` | · |
| THOUGHT | ɔː | ɔː | ɔː | ɔ | ɔ `AO` | ɔː |
| NURSE | ɜː | ɜː | ɜː | ɝ | ɝ `ER` | ɝ |
| FACE | eɪ | eɪ | eɪ | e | eɪ `EY` | eɪ |
| PRICE | aɪ | aɪ | aɪ | aɪ | aɪ `AY` | aɪ |
| CHOICE | ɔɪ | ɔɪ | ɔɪ | ɔɪ | ɔɪ `OY` | ɔɪ |
| GOAT | əʊ | əʊ | əʊ | o | oʊ `OW` | əʊ |
| MOUTH | aʊ | aʊ | aʊ | aʊ | aʊ `AW` | aʊ |
| NEAR | ɪə | ɪə | ɪə | · | ɪ ɹ `IH R` | · |
| SQUARE | eə | eə | ɛə | · | ɛ ɹ `EH R` | · |
| CURE | ʊə | ʊə | ʊə | · | u ɹ `UW R` | · |
| happY | i | ɪ | · | · | i `IY` | iː |

Sources of the cells.

- Roach: vowel table and keywords.\
  *Roach 2004: 243*
- Hillenbrand: vowel charts and keywords (cot, caught, bat, bet, bait,
  boat, boot, book).\
  *Hillenbrand 2003: 122-123*
- CELEX: the guide's vowel table.\
  *CELEX English guide: Table 4, p. 4-26*
- ARPAbet NEAR, SQUARE, CURE: CMUdict peer `P IH1 R`, pair `P EH1 R`,
  poor `P UW1 R` (derived).
- WebMAUS columns and happY: Common Voice canonical tiers (derived).
- CELEX has no symbol for the weak happY vowel; the relations map weak i
  to ɪ (see eng-GB).

### Correspondences: eng-AU, eng-NZ, eng-SC

| set | Cox & Palethorpe 2007 (= WebMAUS au) | Bauer et al. 2007 | WebMAUS nz | SSE (Wikipedia) | WebMAUS sc |
| --- | --- | --- | --- | --- | --- |
| KIT | ɪ | ɘ | ɪ | ɪ | ɪ |
| DRESS | e | e | e | ɛ | e |
| TRAP | æ | ɛ | æ | a | æ |
| STRUT | ɐ | ɐ | ɐ | ʌ | ʌ |
| LOT | ɔ | ɒ | ɔ | ɔ | ɒ |
| FOOT | ʊ | ʊ | ʊ | ʉ | ʊ |
| FLEECE | iː | iː | iː | i, iː | iː |
| GOOSE | ʉː | ʉː | ʉː | ʉ | uː |
| PALM, START | ɐː | ɐː | ɐː | a | ɑː |
| THOUGHT | oː | oː | oː | ɔ | ɔː |
| NURSE | ɜː | ɵː | ɜː | · | ɜː |
| FACE | æɪ | æe | æɪ | e | eɪ |
| PRICE | ɑe | ɑe | ɑe | ae, ʌi | aɪ |
| CHOICE | oɪ | oe | oɪ | oe | ɔɪ |
| GOAT | əʉ | ɐʉ | əʉ | o | əʊ |
| MOUTH | æɔ | æo | æɔ | ʌʉ | aʊ |
| NEAR | ɪə | iə | ɪə | · | · |
| SQUARE | eː | eə | eː | · | · |
| CURE | ʊə (marginal) | ʉə | ʊə | · | · |
| happY | iː | i | iː | · | · |

Sources of the cells.

- Cox & Palethorpe: vowel table (bead, bid, bed …).\
  *Cox & Palethorpe 2007: 343-344*
- Bauer et al.: vowel list by lexical set.\
  *Bauer et al. 2007: 99*
- SSE: the description used for eng-SC.\
  *Wikipedia: Scottish English, citing Wells 1982: 399 ff. (second-hand)*
- WebMAUS columns: Common Voice canonical tiers and the phone notes
  (derived).

### Weak vowels: happY (literature)

The final vowel of happy.

- RP: weak i and u are not true phonemes; they stand where the contrast
  of iː/ɪ and uː/ʊ is neutralised, with a quality closer to iː and uː.\
  *Roach 2004: 241, 243*
- SSE, GA and NZE have tense /i/ in happy; SSBE allows only lax vowels in
  unstressed syllables.\
  *McMahon 2020: 108*
- Australian English has /iː/ word-finally (city, happy).\
  *Cox & Palethorpe 2007: 345*
- New Zealanders perceive happY and FLEECE as one phoneme.\
  *Bauer et al. 2007: 101*

### Tense (convention 3)

Tense = free.

- Long vowels and diphthongs are tense; short checked vowels are lax;
  ə, ɚ, ɨ and ʉ are left empty.
- RP weak i and u (happY) are left empty: they stand where the tense/lax
  contrast is neutralised.\
  *Roach 2004: 241, 243*
- Where i is a full vowel (FLEECE in eng-US and eng-SC, happY in eng-NZ)
  it is tense; these are declared differences with eng-GB.
- Tenseness is the language's classification of the vowel, not the
  symbol's.

What the literature says.

- In SSBE and GA the long vowels are also more peripheral; /i u ɑ ɔ/ can
  be taken as tense with length redundant, or the reverse.\
  *McMahon 2020: 91-92*
- In SSE and Scots length is predictable (Scottish Vowel Length Rule);
  lax are the three vowels that never lengthen (KIT, DRESS, STRUT), tense
  are all others.\
  *McMahon 2020: 92*
- The extension to ɜː and the diphthongs follows the free/checked
  division of Wikipedia: *English phonology*.

### Labels no English description writes

BAS generic nasal vowels.

- The WebMAUS maps contain nasal vowels whose BAS examples are French or
  German (`a~`, `o~`, `e~`, `E~`, `O~`, `@~`).
- They are undescribed in every variety. The eng-GB nasal vowels of
  CELEX are a separate matter (see eng-GB, marginal).

Three-part vowel labels (convention 4).

- AU `Ii:` (ɪiː) and NZ `i:@` (iːə) have three vowel parts.
- Both are one phone, built as a diphthong: a label without spaces is
  one phone.
- Both are undescribed and never used in Common Voice.

## All varieties: conventions

### Conventions (no support in the literature yet)

1. Every source's vowel symbol is a phone of its own, joined to the
   other symbols for the same vowel by a `symbol` relation.\
   The literature leaves the choice of symbol free; it does not say
   whether a phone set should hold two symbols for one vowel. The
   alternative is one phone per vowel, with the other symbols as labels
   only. A source on comparing transcription systems that takes either
   position would make this a literature decision.\
   *IPA 1999: 30; McMahon 2020: 89-90*
2. Possible linking r as one phone `ʳ` (ɹ marked optional).\
   Rests on CELEX, which writes it apart from r, and on the superscript
   r of pronouncing dictionaries (not checked here). The literature
   describes linking r as a sandhi process, not as a segment. A
   pronouncing dictionary's introduction stating its notation would
   support the symbol; the relation itself rests on the descriptions.\
   *Mompean 2022: 246; McMahon 2020: 108*
3. Tense = free: long vowels and diphthongs tense, short checked vowels
   lax; ə, ɚ, ɨ, ʉ and the weak vowels i u empty.\
   McMahon names /i u ɑ ɔ/ tense for SSBE and GA; the extension to ɜː
   and the diphthongs rests on Wikipedia's free/checked division. For
   SSE McMahon gives a different division (see eng-SC, Tense). A
   description classifying every vowel of each variety would make this
   a literature decision.\
   *McMahon 2020: 91-92*
4. Labels with three vowel parts (`Ii:`, `i:@`) are one phone, a
   diphthong.\
   Follows the project's label convention (no spaces = one phone); no
   source describes these vowels.

## eng-GB

Southern British English as in the JIPA illustration of RP. 65 phones
(3 of them pause and noise markers): the union of CELEX English and the
WebMAUS gb map.\
*Roach 2004*

### Phones: core (literature)

Inventory.

- Consonants: the shared set.\
  *Roach 2004: 240*
- Short vowels /ɪ e æ ʌ ɒ ʊ ə/; long /iː ɑː ɔː uː ɜː/.\
  *Roach 2004: 243*
- Closing diphthongs /eɪ aɪ ɔɪ əʊ aʊ/; centring /ɪə eə ʊə/.\
  *Roach 2004: 243*
- Schwa is the most frequent vowel.\
  *Roach 2004: 241*
- CELEX's DRESS ɛ and SQUARE ɛə: core beside e and eə (convention 1).\
  *CELEX English guide: Table 4, p. 4-26*

Weak vowels i u.

- Not true phonemes: they stand where the long/short contrast is
  neutralised.\
  *Roach 2004: 241*
- Core: the description writes them as part of the transcription.\
  *Roach 2004: 243*

Allophones and markers.

- ʔ: see Glottal stop.\
  *Roach 2004: 240-241*
- l̩ m̩ n̩ ŋ̩: see Syllabic consonants.\
  *Roach 2004: 241*
- ʳ: see Linking r (convention 2).

### Phones: marginal

x: loans and Scottish names.

- /x/ belongs to SSE and Scots; other accents lack it.\
  *McMahon 2020: 102*
- In most dialects x can be replaced by k (loch).\
  *Wikipedia: Help:IPA/English*
- CELEX and WebMAUS gb write it; the GB clips of Common Voice never do
  (derived).

Nasal vowels æ̃ æ̃ː ɑ̃ː ɒ̃ː: French loans (literature, second-hand).

- Wells counts ɒ̃, æ̃ and ɜ̃ː as marginal members of the RP vowel system.\
  *Wikipedia: Received Pronunciation, citing Wells 2008: xxix
  (second-hand)*
- The Cambridge dictionary distinguishes ɑ̃ː from ɒ̃ (written ɔ̃ː).\
  *Wikipedia: Received Pronunciation, citing Jones 2011 (second-hand)*
- CELEX ɒ̃ː = Wells ɒ̃ = Cambridge ɔ̃ː; CELEX ɑ̃ː = Cambridge ɑ̃ː; CELEX
  æ̃ = Wells and Cambridge æ̃.
- CELEX æ̃ː: no description writes a long æ̃ (derived).
- Guide examples: timbre, detente, lingerie, bouillon.\
  *CELEX English guide: Table 4, p. 4-26*

### Phones: undescribed

WebMAUS gb nasal vowels ã õ ɛ̃.

- `a~ o~ E~`: BAS examples French and German; no English description
  writes them.
- The GB clips never use them (derived).

### Described, not in the phone set

Allophones no GB alphabet writes.

- [ɦ]: /h/ is usually voiced in a voiced environment.\
  *Roach 2004: 241*
- Clear and dark l: clear before vowels, dark elsewhere.\
  *Roach 2004: 241*
- Aspiration of /p t k/ before stressed vowels.\
  *Roach 2004: 240*

### Relations

CELEX to WebMAUS (`celex__webmaus.tsv`).

- `ɛ` -> `e`, `ɛə` -> `eə`: symbol (literature).\
  *Roach 2004: 243*
- `l̩ m̩ n̩` -> `ə l`, `ə m`, `ə n`; `ŋ̩` -> `ə n`: sequence; the WebMAUS
  canonical tier has no syllabic labels (derived: examples).
- `ʳ` -> nothing; `ʳ` -> `ɹ` before a vowel-initial word (convention 2).\
  *Mompean 2022: 246*
- `æ̃ æ̃ː ɑ̃ː` -> `ã`, `ɒ̃ː` -> `õ`: nearest; WebMAUS gb has only ã õ ɛ̃
  (derived).

WebMAUS to CELEX (`webmaus__celex.tsv`).

- `e` -> `ɛ`, `eə` -> `ɛə`: symbol (literature).\
  *Roach 2004: 243*
- `i` -> `ɪ`, `u` -> `uː`: nearest; CELEX has no weak vowels (derived).\
  *Roach 2004: 241, 243*
- `ʔ` -> `t`: nearest; the glottal stop mostly stands for /t/; CELEX
  does not write it.\
  *Roach 2004: 240-241*

CELEX to ARPAbet, eng-US (`celex__eng-US.arpabet.tsv`).

- Symbol: `iː` -> `i`, `uː` -> `u`, `ɑː` -> `ɑ`, `ɔː` -> `ɔ`, `əʊ` ->
  `oʊ`, `ɜː` -> `ɝ` (the usual ARPAbet conversion).
- Nearest, with CMUdict examples: `ɒ` -> `ɑ` (pot); `ɪə` -> `ɪ ɹ`
  (peer); `ɛə` -> `ɛ ɹ` (pair); `ʊə` -> `u ɹ` (poor); `ŋ̩` -> `n̩`
  (bacon; ARPAbet has no syllabic ŋ here); `ʳ` -> `ɹ` (car).
- Nearest: the nasal vowels -> the oral vowel (`æ̃` -> `æ`; `ɑ̃ː æ̃ː
  ɒ̃ː` -> `ɑ`); CMUdict writes vowel + N (genre `ZH AA1 N R AH0`).

### Examples

Every core and marginal phone has an example word (`examples.tsv`); see
[conventions](../conventions.md#examples).

Core phones.

- Words: Roach's keywords, example words of the CELEX English guide, or
  Wells lexical-set keywords.\
  *Roach 2004: 240, 243*
- Transcriptions: Common Voice GB-model canonical tier (KAN-MAU), each
  checked against CELEX (derived).
- One phone changed where the corpus does not write the phone: syllabic
  m̩ ŋ̩ and ʳ as CELEX writes them; CELEX's ɛ ɛə; weak i u as Roach writes
  them. The note says so.

From the literature.

- bottle /bɒtl̩/, button /bʌtn̩/, button [bʌʔn̩]: Roach's own
  transcriptions.\
  *Roach 2004: 241*
- x and the nasal vowels (loch, timbre, lingerie, détente, bouillon):
  English Wiktionary RP transcriptions, with CELEX's vowel symbol where
  the two differ.

### Conventions and open points

Conventions: shared conventions 1, 2 and 3 apply.

Open.

1. Conditional relations: `ʳ` -> `ɹ` before a vowel-initial word needs
   the next word, which a word-level relation does not see.
2. The marginal nasal vowels rest on second-hand evidence (Wells 2008
   and the Cambridge dictionary, via Wikipedia). A check in the
   dictionaries' introductions would make them first-hand.
3. `ʳ` as the symbol for possible linking r is taken to be the
   Cambridge dictionary's notation; not checked in the dictionary
   (convention 2).

### Alphabets

`celex_disc`, `celex_clx`: labels of English CELEX.

- 54 labels each, from the guide's tables.\
  *CELEX English guide: Tables 3-4, pp. 4-25 to 4-26*
- Checked against CELEX English (257,136 pronunciations, variants
  included): every symbol is in the tables, every table label occurs
  (derived).
- `r` -> ɹ (see r); `R`, `r*` -> `ʳ` (see Linking r).
- Affricates carry a tie bar (`t͡ʃ d͡ʒ`) instead of the guide's ligatures.
- DISC `c`, CELEX `&~` -> æ̃: the guide's IPA cell lacks the tilde, but
  the CELEX token and the example word mark a nasal vowel (derived).

`webmaus_sampa`, `webmaus_ipa`: the BAS gb map (see Alphabets, shared).

- Common Voice GB-model clips (64,526; 3.87 million labels): every label
  is in the table (derived).
- Never used: `?`, `x`, `a~ o~ E~`, the weak vowels `i u`, the pause
  variants.

## eng-US

General American, as described for southern Michigan; the consonants and
major rules follow Ladefoged's description of southern California. 71
phones (3 of them pause and noise markers): the union of ARPAbet and the
WebMAUS us map.\
*Hillenbrand 2003: 122; Ladefoged 1999 (second-hand)*

### Phones: core (literature)

Inventory.

- Consonants: the shared set.\
  *Hillenbrand 2003: 122*
- Monophthongs /i ɪ e ɛ æ ɑ ɔ o ʊ u ʌ ɝ/; diphthongs /aɪ aʊ ɔɪ/.\
  *Hillenbrand 2003: 122-123*
- cot /ɑ/ and caught /ɔ/ contrast in southern Michigan; in many other
  regions they have largely or entirely merged.\
  *Hillenbrand 2003: 122*
- ə and ɚ in the transcription (traveler, stronger).\
  *Hillenbrand 2003: 125*

FACE and GOAT: eɪ, e and oʊ.

- Hillenbrand writes /e o/ (bait, boat); both tend to be diphthongised.\
  *Hillenbrand 2003: 123-124*
- ARPAbet `EY` `OW` convert to eɪ and oʊ; WebMAUS us writes eɪ and əʊ.
- Phones: eɪ, oʊ and e. No phone o: no US alphabet writes it (derived).

Allophones.

- ɾ: the flap (see Glottal stop and flap).\
  *Hillenbrand 2003: 125*
- ɾ̃: /nt/ and /n/ between vowels as a nasal flap; winter = winner.\
  *Wikipedia: General American English; Wikipedia: English phonology,
  citing Wells 1982: 252 (second-hand)*
- ɨ: the unstressed vowel of roses, against Rosa's [ə].\
  *Wikipedia: General American English*
- ʉ: fronted /u/, [u ~ ʉ].\
  *Wikipedia: General American English, citing Wells 1982: 476, 487
  (second-hand)*
- ʔ: see Glottal stop.\
  *Wikipedia: General American English*
- l̩ m̩ n̩ ŋ̩: see Syllabic consonants.

WebMAUS's RP-style symbols for GA vowels (the WebMAUS symbol rule).

- iː uː ɒ ɔː əʊ: the US model's symbols for GA /i u ɑ ɔ oʊ/; core, joined
  to the GA symbols by symbol relations.

### Phones: marginal

ʍ: voiceless w.

- wine and whine are homophones for most speakers; [ʍ] is kept in some
  conservative accents (southern US, New England).\
  *Wikipedia: General American English*

x: limited distribution.

- Outside SSE and Scots, /x/ is absent.\
  *McMahon 2020: 102*
- ARPAbet `X` writes it; the WebMAUS us map has no label for it.

### Phones: undescribed

ɦ and ɐ: written by WebMAUS, not described for GA.

- `h\` (ɦ) and `6` (ɐ) occur in the realised tier only (2,821 and 2,318
  labels in the Common Voice US-model clips; derived).
- No GA description consulted describes them; Roach describes voiced [ɦ]
  for RP.\
  *Roach 2004: 241*

RP-style labels for vowels GA lacks.

- ɪə eə ʊə ɜː ɑː: GA is rhotic and lacks the centring diphthongs; LOT
  and PALM share /ɑ/.\
  *McMahon 2020: 102*
- ɪə occurs 66 times in the US-model clips; the others never (derived).

Nasal vowels ã õ ẽ.

- BAS examples French; never used.

### One symbol, two vowels: e

- Hillenbrand's /e/ is the vowel of bait (FACE).\
  *Hillenbrand 2003: 123*
- The BAS map describes WebMAUS `e` as the vowel of US bear; the US clips
  never use it.
- The phone e is core and tense in eng-US (FACE); in eng-GB it is lax
  (DRESS). The difference is declared.

### Tense

- /i u ɑ ɔ/ tense, as McMahon names them for GA; the other free vowels
  and diphthongs follow convention 3.\
  *McMahon 2020: 92*
- ɒ (the US model's LOT symbol) is tense in eng-US, lax in eng-GB:
  declared difference.

### Relations

ARPAbet to WebMAUS (`arpabet__webmaus.tsv`).

- Symbol: `i` -> `iː`, `u` -> `uː`, `ɑ` -> `ɒ`, `ɔ` -> `ɔː`, `oʊ` -> `əʊ`
  (derived: examples beat, boot, got, thought, boat).
- Nearest: `ɨ` -> `ɪ`; `ʉ` -> `uː`; `ɾ̃` -> `n` (the canonical tier
  writes n).
- Merge: `ʍ` -> `w`.

WebMAUS to ARPAbet (`webmaus__arpabet.tsv`).

- Symbol: the reverse of the five vowels above.
- `ɚ` -> `ɝ`: nearest; CMUdict writes `ER0` for the unstressed vowel
  (butter), and the ARPAbet table has no `AXR`.
- `ɦ` -> `h`: merge.
- `ŋ̩` -> `ə ŋ`: sequence; the ARPAbet table has no syllabic ŋ (TIMIT
  writes `eng`, Washington).

ARPAbet to CELEX, eng-GB (`arpabet__eng-GB.celex.tsv`).

- Symbol: `i` -> `iː`, `u` -> `uː`, `ɔ` -> `ɔː`, `oʊ` -> `əʊ`, `ɝ` ->
  `ɜː`.
- `ɑ` -> `ɑː`: nearest. `AA` covers PALM (balm) and LOT (bot), which
  CELEX writes ɑː and ɒ; no context-free relation makes the two agree
  (open 4).
- Nearest, with CMUdict examples: `ɨ` -> `ɪ` (roses); `ʉ` -> `uː`
  (dude); `ɾ` -> `t` (butter; a flapped d would be d); `ɾ̃` -> `n`
  (winner); `ʔ` -> `t` (button); `ʍ` -> `w` (which).

### Examples

Core phones.

- Words: Hillenbrand's keywords or Common Voice words.\
  *Hillenbrand 2003: 122-123*
- Transcriptions: Common Voice US-model canonical tier, each checked
  against CMUdict (derived).
- The GA symbols i u ɑ ɔ oʊ e: one phone changed from the model's
  RP-style symbol; the note says so.

From documented sources.

- ɾ ɾ̃ ʔ l̩ m̩ n̩ ŋ̩ ʉ: the TIMIT phone-code examples (muddy, winner,
  button, bottle, bottom, Washington, toot).\
  *Garofolo et al. 1993*
- ɨ (roses) and ʍ (which).\
  *Wikipedia: General American English*
- x (loch): English Wiktionary.

### Conventions and open points

Conventions: shared conventions 1 and 3 apply.
The WebMAUS symbol rule applies (see All varieties: vowels).

Open.

4. ARPAbet `AA` to CELEX: PALM or LOT depends on the word, not the
   phone.
5. ɦ and ɐ: a General American description (Ladefoged 1999, not
   consulted) may describe them.
6. The Common Voice US-model clips of the accents philippines,
   malaysia, bermuda, singapore and southatlandtic (2,413 clips) still
   write unstressed `V` and `` 3` `` where the other US-model clips have
   `@` and `` @` ``; the post-processing that split them covered only the
   accents (empty), us, canada and other (derived).

### Alphabets

`arpabet`: ARPAbet as used by CMUdict and TIMIT.

- 51 labels; the usual ARPAbet conversion: American vowel qualities, no
  length marks.\
  *Wikipedia: ARPABET*
- CMUdict (135,166 entries): every CMUdict phone is in the table
  (derived).
- Labels CMUdict does not use: `AX DX EL EM EN H IX NX Q UX WH X` (TIMIT
  symbols).\
  *Garofolo et al. 1993*
- `H` is a variant of `HH`.

`webmaus_sampa`, `webmaus_ipa`: the BAS us map (see Alphabets, shared).

- `R` is the main r label, `r` a variant (49,994 against 76 in the US
  clips; derived).
- `` @` `` (ɚ) is added; it is not in the BAS map. The Common Voice
  post-processing writes it for unstressed `` 3` `` (CMUdict `ER0`: over,
  never, other).
- Never used: `3: A: U@ e@ e N=`, the nasal vowels, the pause variants.
- Realised tier only: `4 6 ? I@ h\ l= m= n= u`.

## eng-AU

Standard Australian English as in the JIPA illustration. 79 phones (3
pause and noise markers): the WebMAUS au map.\
*Cox & Palethorpe 2007*

### Phones: core (literature)

Inventory (Harrington et al. symbols).

- Consonants: the shared set.\
  *Cox & Palethorpe 2007: 342*
- Vowels /iː ɪ e æ ɐː ɐ ɔ oː ʊ ʉː ɜː æɪ ɑe æɔ əʉ oɪ ɪə eː/.\
  *Cox & Palethorpe 2007: 343-344*
- Schwa: the most common vowel in unstressed syllables; it does not
  contrast with /ɪ/ there.\
  *Cox & Palethorpe 2007: 345*

Length.

- Length contrasts for some pairs: /ɐː/–/ɐ/ (cart, cut), /iː/–/ɪ/,
  /eː/–/e/ (bared, bed).\
  *Cox & Palethorpe 2007: 345*

Allophones.

- ɾ ʔ l̩ m̩ n̩: see Syllabic consonants, Glottal stop and flap.\
  *Cox & Palethorpe 2007: 343*

### Phones: marginal

ʊə: older speakers.

- /ʊə/ (pure, sure) is rare among young speakers and is left out of the
  phonemes; some, mainly older, speakers keep it.\
  *Cox & Palethorpe 2007: 345*
- Young speakers say pure in two syllables and sure with /oː/.\
  *Cox & Palethorpe 2007: 345*

### Phones: undescribed

British-style labels: aɪ aʊ eə eɪ ɑː ɒ ɛ i o ɔː ɔɪ u uː ʌ əʊ.

- Close to Mitchell's symbols, which reflect a British rather than an
  Australian standard.\
  *Cox & Palethorpe 2007: 345*
- The AU clips use them rarely or never: ɛ 255, i 320, uː 70, əʊ 54, o 3
  labels; the rest never (derived).
- Each note names the Harrington et al. counterpart.

Older diphthong labels: ɪiː ʌi ɒɪ ʌʊ æo ʊʉ.

- Not in the current description; never in the AU clips.

Other labels.

- ç x ʍ ã õ ɛ̃: not mentioned by Cox & Palethorpe; never in the AU
  clips.

### Relations

- None built. The symbol correspondences are in the phone notes (see
  Correspondences).

### Examples

- Words: Cox & Palethorpe's keywords or Common Voice words.\
  *Cox & Palethorpe 2007: 342-345*
- Transcriptions: Common Voice AU-model canonical tier. No Australian
  pronouncing dictionary was available to check them.
- ɾ ʔ l̩ m̩: Cox & Palethorpe's own transcriptions (butter, bottle,
  bottom, button).\
  *Cox & Palethorpe 2007: 343*
- ʊə: poor, the vowel as in Cox & Palethorpe's pure and sure.\
  *Cox & Palethorpe 2007: 345*

### Conventions and open points

Conventions: shared conventions 1, 3 and 4 apply.
The WebMAUS symbol rule applies (see All varieties: vowels).

Open.

7. Relations from the British-style and older diphthong labels to the
   Harrington et al. phones are not built.

### Alphabets

`webmaus_sampa`, `webmaus_ipa`: the BAS au map (see Alphabets, shared).

- `r\` is the main r label (BAS: English alveolar approximant); `r` and
  `R` are variants (20,792 `r\` against 534 `r` in the Australian clips;
  derived).
- Every label of the Australian (791,931 labels) and New Zealand clips
  is in the table (derived).

## eng-NZ

New Zealand English as in the JIPA illustration. 63 phones (3 pause and
noise markers): the WebMAUS nz map.\
*Bauer et al. 2007*

### Phones: core (literature)

Inventory.

- Consonants: the shared set; /ʍ/ and /x/ see below.\
  *Bauer et al. 2007: 97-98*
- The vowel system matches other non-rhotic standard varieties (RP,
  Australian English).\
  *Bauer et al. 2007: 98*

The WebMAUS NZ symbols (the WebMAUS symbol rule).

- The NZ model writes NZE vowels with Australian-style symbols; these are
  core, Bauer et al.'s symbol in the note.
- KIT `ɪ` for ɘ; TRAP `æ` for ɛ; LOT `ɔ` for ɒ; NURSE `ɜː` for ɵː;
  FACE `æɪ` for æe; MOUTH `æɔ` for æo; CHOICE `oɪ` for oe; GOAT `əʉ` for
  ɐʉ; NEAR `ɪə` for iə; SQUARE `eː` for eə; CURE `ʊə` for ʉə.\
  *Bauer et al. 2007: 99*
- Bauer et al.'s own symbols are not phones, except where the map shares
  them (e ɐ ɐː ɑe iː oː ʉː ʊ eə i).

Phonemic differences from RP.

- KIT and commA are one phoneme in NZE.\
  *Bauer et al. 2007: 98-99; McMahon 2020: 102*
- Many, particularly younger, speakers merge NEAR and SQUARE.\
  *Bauer et al. 2007: 98*
- The NZ model writes both ways (there `eː`, they're `ɪə`; derived).
- SQUARE eə is core: Bauer et al.'s symbol, also a NZ label (`e@`),
  never used in the clips.
- happY i is core: perceived as one phoneme with FLEECE.\
  *Bauer et al. 2007: 99, 101*

Allophones.

- ç: an allophone of /j/ (huge, pewter).\
  *Bauer et al. 2007: 97*
- ɾ and ʔ: see Glottal stop and flap. The NZ model writes the flap in
  the canonical tier (city).\
  *Bauer et al. 2007: 100*
- l̩ m̩ n̩: see Syllabic consonants.\
  *Wikipedia: English phonology*

### Phones: marginal

ʍ.

- Most New Zealanders have no independent /ʍ/; some conservative or
  southern speakers keep it (which, whale).\
  *Bauer et al. 2007: 97*
- McMahon lists NZE among the accents with a /w/–/ʍ/ contrast; the more
  specific description is followed.\
  *McMahon 2020: 102*

### Phones: undescribed

- x: New Zealanders do not have an /x/ phoneme.\
  *Bauer et al. 2007: 97*
- iːə (`i:@`, BAS example memorial): three-part label (convention 4).
- o (`o`, BAS example US sore): 2 labels in the clips; no NZE source
  describes it.
- ʉ (`}`, BAS example Scottish pool): NZE has no short ʉ.
- ã ẽ õ: nasal vowels; never in the clips.

### Described, not in the phone set

- GOLD: most speakers have a separate vowel phoneme in the GOLD set
  (ɒɯ); no WebMAUS label writes it (open 8).\
  *Bauer et al. 2007: 98-99*
- treacLE (ɯ): no label.\
  *Bauer et al. 2007: 99*

### Relations

- None built. The symbol correspondences are in the phone notes.

### Examples

- Words: Bauer et al.'s keywords and minimal pairs or Common Voice words.\
  *Bauer et al. 2007: 98, 100*
- Transcriptions: Common Voice NZ-model canonical tier. No New Zealand
  pronouncing dictionary was available to check them.
- eə ʊə i ʔ ç ʍ: from Bauer et al.'s descriptions (tare, tour, happy,
  got, huge, which).\
  *Bauer et al. 2007: 97, 99-100*

### Conventions and open points

Conventions: shared conventions 1, 3 and 4 apply.
The WebMAUS symbol rule applies (see All varieties: vowels).

Open.

8. The GOLD vowel: a phone when a source writes it.

### Alphabets

`webmaus_sampa`, `webmaus_ipa`: the BAS nz map (see Alphabets, shared).

- `r` is the main r label; `r\` a variant (the New Zealand clips never
  use `r\`; derived).
- Every label of the New Zealand clips (176,157 labels) is in the table
  (derived).

## eng-SC

Scottish Standard English (SSE). No JIPA illustration exists. The main
source is McMahon 2020, which uses SSE as a reference accent; the vowel
inventory and symbols follow Wikipedia's description, which cites Wells
1982 (second-hand). 73 phones (3 pause and noise markers): the WebMAUS sc
map.\
*McMahon 2020: 88-89, 92, 101-104; Wikipedia: Scottish English, citing
Wells 1982: 399 ff. (second-hand)*

### Phones: core (literature)

Inventory.

- Consonants: the shared set, /x/ (loch – lock) and /ʍ/ (which –
  witch).\
  *McMahon 2020: 101-102; Wikipedia: Scottish English*
- Vowels: /ɪ ɛ a ʌ ɔ ʉ i e o ə/ and the diphthongs ae (ʌi), ʌʉ, oe
  (second-hand).\
  *Wikipedia: Scottish English*

Mergers (literature, first-hand).

- TRAP and PALM are one vowel (Sam = psalm).\
  *McMahon 2020: 89, 103*
- LOT and THOUGHT are one vowel (cot = caught).\
  *McMahon 2020: 103-104*
- FOOT and GOOSE are one vowel (pull = pool).\
  *McMahon 2020: 103-104*
- Speakers in more contact with SSBE may keep some of these contrasts.\
  *McMahon 2020: 104*

No centring diphthongs, no NURSE vowel.

- SSE is rhotic: NEAR, SQUARE and CURE share the vowels of FLEECE, FACE
  and GOOSE, followed by [ɹ].\
  *McMahon 2020: 103*
- SSE typically lacks the NURSE vowel, with [ɹ] instead.\
  *McMahon 2020: 103*
- For many speakers KIT and STRUT neutralise before /r/ (fir = fur).\
  *McMahon 2020: 95*

Scottish Vowel Length Rule.

- Vowels are long before /r v ð z ʒ/ and word-finally, short elsewhere.\
  *McMahon 2020: 92*
- Phones i and iː are both kept: the WebMAUS sc map writes both (derived).

WebMAUS's RP-style symbols for SSE vowels (the WebMAUS symbol rule).

- e æ ɑː ɒ ɔː ʊ uː eɪ aɪ əʊ aʊ ɔɪ: the canonical tier writes SSE vowels with
  RP-style symbols; core, the SSE counterpart in the note.
- The Scottish labels `a o O E i` occur in the realised tier only
  (derived).
- One symbol, two vowels: `e` is the description's symbol for FACE and
  the model's RP-style symbol for DRESS (treasure). The phone is FACE:
  core and tense; DRESS words written `e` carry the DRESS vowel ɛ
  (derived).

### Phones: marginal

ʔ: colloquial.

- In colloquial speech the glottal stop may be an allophone of /t/
  after a vowel (butter [ˈbʌʔər]).\
  *Wikipedia: Scottish English*

### Phones: undescribed

RP-style and other centring labels.

- ɜː ɪə eə ɛə ʊə: SSE is rhotic and has no such vowels; the clips use
  some of them.\
  *McMahon 2020: 103*
- iə oə ɔə ʌə ɔe ɔɛ: no description; never in the clips.

Other labels.

- u (`u`, BAS example English soon): never in the clips; the model writes
  GOOSE `uː`.
- Nasal vowels ã ẽ ɛ̃ õ ɔ̃ ə̃; `@~` (ə̃) occurs 610 times in the clips.

### Tense

Lax and tense (literature).

- Only KIT, DRESS and STRUT (ɪ ɛ ʌ) are lax: the three vowels that never
  lengthen. All other full vowels are tense: the Scottish Vowel Length Rule
  lengthens them.\
  *McMahon 2020: 92*
- Declared differences with eng-GB: e tense (FACE), ʊ tense (FOOT =
  GOOSE), æ and ɒ tense (the model's symbols for SSE a and ɔ).

### Relations

- None built. The symbol correspondences are in the phone notes.

### Examples

- Words: Common Voice words from the Scottish clips.
- Transcriptions: Common Voice SC-model canonical tier; the SSE vowels
  are written in from the description (one phone changed, noted).
- x (loch): English Wiktionary, Scottish pronunciation.

### Conventions and open points

Conventions (no support in the literature yet).

5. SSE vowel symbols follow Wikipedia (LOT = THOUGHT ɔ, FOOT = GOOSE ʉ).\
   McMahon writes ɒ and u for the same vowels. The WebMAUS sc map has
   labels for both choices. A first-hand SSE description would make this
   a literature decision.\
   *McMahon 2020: 88-89, 103*

Shared convention 1 applies. Tense follows McMahon (see Tense), not
convention 3. The WebMAUS symbol rule applies (see All varieties:
vowels).

Open.

9. SSE /r/ is often a tap between vowels; WebMAUS sc writes `r`, mapped
   to ɹ.\
   *McMahon 2020: 106*
10. The vowel inventory and its symbols rest on second-hand evidence
    (Wikipedia, citing Wells 1982). A first-hand phonological
    description of SSE vowels would confirm them.
11. No syllabic consonants or flap: the WebMAUS sc map has no labels for
    them.

### Alphabets

`webmaus_sampa`, `webmaus_ipa`: the BAS sc map (see Alphabets, shared).

- `r` is the r label.
- BAS writes the nasal mark of `@~` as U+0342 (combining Greek
  perispomeni); corrected to the IPA tilde U+0303.
- Every label of the Scottish clips (191,075 labels) is in the table
  (derived).

## Alphabets

### `webmaus_sampa`, `webmaus_ipa` (all varieties)

One BAS map per variety.

- Every label of the variety's map is listed: gb 58, us 66, au 85, nz
  68, sc 77 labels (with the pause labels; us with the added `` @` ``).
- `webmaus_ipa` holds the map's IPA column; `webmaus_sampa` the MAUS
  symbols.

Shared label conventions.

- Pauses: `<p:>` (optional pause) -> (...); `<p>`, `#`, `<`, `>` are
  variants. `<usb>` -> (..), `<nib>` -> (.).
- Affricates carry a tie bar (`tS` -> t͡ʃ, `dZ` -> d͡ʒ).
- Every r label maps to ɹ (see r).
- Generic BAS labels with French or German examples (nasal vowels) are
  listed and undescribed.

## Sources

Full references: [references](../references.md).

Descriptions.

- eng-GB: Roach 2004.
- eng-US: Hillenbrand 2003 (Ladefoged 1999 second-hand); Wikipedia:
  *General American English*.
- eng-AU: Cox & Palethorpe 2007.
- eng-NZ: Bauer et al. 2007.
- eng-SC: Wikipedia: *Scottish English* (Wells 1982 second-hand).
- All: McMahon 2020 (lexical sets, accent differences, tense);
  Mompean 2022 (linking r); IPA 1999; Wikipedia: *English phonology*,
  *Help:IPA/English*, *Received Pronunciation*.

Alphabets and corpora.

- CELEX English (Baayen et al. 1995), with its guide.
- ARPAbet: CMUdict; TIMIT phone codes (Garofolo et al. 1993).
- WebMAUS English, five BAS maps (Kisler et al. 2017).
- Common Voice English, aligned with WebMAUS: examples and label counts.
- English Wiktionary: examples for x and the nasal vowels.

Checked or consulted, not used as an alphabet.

- Montreal Forced Aligner pronunciation dictionaries (v3.1.0, UK and
  US): narrow, modern notation (aspiration, ɫ, TRAP a, GOOSE ʉː, THOUGHT
  ɒː, ej aj əw), no nasal vowels, no x.
- PHOIBLE: the General American inventory from Ladefoged 1999.
