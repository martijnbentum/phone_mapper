# Dutch (`nld`)

Standard Dutch as described in Booij's phonology and the JIPA
illustration, as one variety; regional variants are noted where a source
describes them.\
*Booij 1995; Gussenhoven 1992*

## Phones

### Core (literature)

Inventory: the phonemes of the standard language.

- Consonants: /p b t d k f v s z x ɣ ɦ m n ŋ l r ʋ j/.\
  *Booij 1995: 7*
- Vowels: /ɪ ʏ ɛ ɑ ɔ i y u eː øː aː oː ə/.\
  *Booij 1995: 4; Gussenhoven 1992: 46*
- Diphthongs: /ɛi œy ɑu/ (written ɔu by Booij, ʌu by Gussenhoven; see
  convention 1).\
  *Booij 1995: 4, 6; Gussenhoven 1992: 46*

Tense vowels /i y u/: written short.

- /i y u/ are phonetically short, except before /r/.\
  *Booij 1995: 5*
- Phonologically they behave as long vowels: two timing units.\
  *Booij 1995: 15*
- Gussenhoven writes them short, beside long /eː øː aː oː/.\
  *Gussenhoven 1992: 46*
- The CGN documentation marks no length on the native long vowels.\
  *CGN Fonemische Transcriptie 2000: 11*

Vowel /aː/: open front-central.

- /aː/ is more central than /ɑ/.\
  *Booij 1995: 5*
- Gussenhoven's chart places /aː/ open, between front and central.\
  *Gussenhoven 1992: 47*
- Booij's feature chart specifies /a/ as back.\
  *Booij 1995: 20*
- phone_mapper keeps the library's open front `aː` (literature: open,
  not back, as described above); every source writes it
  with a (U+0061), not ɑ (U+0251). No feature is adapted.

Vowel /ʏ/: front, rounded.

- /ʏ/ is the short counterpart of /øː/.\
  *Booij 1995: 5*
- Booij's feature chart gives /ʏ/ as non-back and rounded.\
  *Booij 1995: 20*

Schwa /ə/: central.

- Schwa is an unrounded central vowel, neither front, back, high nor
  low.\
  *Booij 1995: 20*

/ɦ/: the Dutch h is voiced.

- /h/ is a voiced consonant, articulated with glottal friction.\
  *Booij 1995: 8*
- It is a voiced glottal fricative.\
  *Booij 1995: 10*
- Phonetically it may be partly voiceless.\
  *Booij 1995: 8, note 10*
- Gussenhoven writes /ɦ/, "only weakly voiced".\
  *Gussenhoven 1992: 46*
- No Dutch source contrasts h and ɦ; every alphabet writes `h`, and each
  maps it to `ɦ`.

/ʋ/: labiodental approximant.

- /ʋ/ is a labiodental approximant; in the coda a bilabial vocoid.\
  *Booij 1995: 8*
- In the south of the Netherlands and in Belgium a bilabial approximant
  is used instead.\
  *Booij 1995: 8*
- Gussenhoven writes /ʋ/.\
  *Gussenhoven 1992: 46*

/ɣ/: core, although not in every variety.

- Booij lists /x ɣ/.\
  *Booij 1995: 7*
- Many western speakers neutralise /x/-/ɣ/ word-initially, to the
  voiceless fricative.\
  *Booij 1995: 7*
- Gussenhoven (western speech) lists no /ɣ/.\
  *Gussenhoven 1992: 45*
- Every Dutch alphabet writes `ɣ` (`G` in SAMPA-based alphabets).

### Covers (derived): r, x, ɣ

/r/: one phone for any Dutch r.

- /r/ may be an alveolar roll or flap, a uvular roll, fricative or
  approximant; postvocalically also a palatal approximant.\
  *Booij 1995: 8*
- The majority of speakers have a uvular r.\
  *Gussenhoven 1992: 46*
- Every Dutch alphabet writes one r; the CELEX guide gives "ʀ, r" for
  its single label.\
  *CELEX Dutch guide: Table 2, p. 3-27*
- phone_mapper writes `r` with its place features unspecified (open 1).

/x ɣ/: one phone each for the dorsal fricatives.

- They vary from postvelar to postpalatal; postpalatal in the southern
  Netherlands and in Belgium.\
  *Booij 1995: 8*
- Western speakers also realise /x/ as uvular [χ].\
  *Booij 1995: 8*
- Gussenhoven writes uvular χ (gat).\
  *Gussenhoven 1992: 45*
- No uvular variant of /ɣ/ is described.
- phone_mapper writes `x` and `ɣ` with high, front and back unspecified
  (open 1).

### Marginal (literature)

Loan long vowels: iː yː ɛː œː ɔː.

- Dutch has marginal long vowels in loans (analyse, centrifuge,
  enquête, oeuvre, zone), only in stressed syllables.\
  *Booij 1995: 6*
- Gussenhoven lists them as a separate, marginal set (analyse,
  centrifuge, serre, oeuvre, zone).\
  *Gussenhoven 1992: 46*

Nasal vowels: ɛ̃ ɑ̃ ɔ̃ œ̃.

- Nasal vowels occur in some French loans (enfin, parfum, chanson,
  restaurant).\
  *Booij 1995: 6*
- Gussenhoven gives ɛ̃ ɑ̃ ɔ̃ the same marginal status as the loan long
  vowels.\
  *Gussenhoven 1992: 46*

ɡ: loans and a voiced /k/.

- [ɡ] occurs in non-native words (goal) and as /k/ before a voiced
  plosive (zakdoek).\
  *Booij 1995: 7*
- Gussenhoven: "marginal [g]" in a small number of loans.\
  *Gussenhoven 1992: 46*
- WebMAUS writes `g` for /k/ before a voiced plosive. Within a word the
  canonical tier (KAN) has it (beschikbaar, blijkbaar); across a word
  boundary only the realised tier (MAU) does: ik before ben, dacht,
  denk and similar words is `I g` in 1,404 of 1,670 cases (derived:
  Common Voice Dutch).

ʃ ʒ ɲ: /s z n/ before /j/, and loans.

- /s z t n/ are palatalised before /j/, to [ʃ ʒ c ɲ].\
  *Booij 1995: 7; Gussenhoven 1992: 46*
- [ʃ ʒ] also occur in loans (chique, chef, jury).\
  *Booij 1995: 7; Gussenhoven 1992: 46*
- CELEX writes /n j/ where CGN and WebMAUS write `ɲ` (oranje).

d͡ʒ: loans only.

- [d͡ʒ] occurs in loans (jazz); Booij notes it can be analysed as /dj/.\
  *Booij 1995: 7, note 7*

ʔ: predictable.

- [ʔ] precedes vowel-initial syllables within words after /aː ə/
  (beamen); bracketed in the chart because it is predictable.\
  *Gussenhoven 1992: 46*
- Booij lists no glottal stop.
- WebMAUS has a label for it (`?`), but it never occurs in the Dutch
  corpora checked (CELEX, CGN, Common Voice) (derived).

### Undescribed

Labels of the generic BAS set (WebMAUS).

- Long nasal vowels ãː õː ɔ̃ː ɛ̃ː: no Dutch description lists them, and
  neither CELEX nor CGN has a word with them. The BAS map marks three of
  them German and adds French, German and English phonemes for foreign
  words.
- θ ð: English sounds in the BAS map; 0 in every Dutch corpus checked.
- əʊ: the BAS label `@U`, marked Australian English; 0 in every Dutch
  corpus checked.

### Described, not in the phone set

No alphabet writes these.

- [c]: /t/ before /j/ (ketjap).\
  *Booij 1995: 7; Gussenhoven 1992: 45*
- Loan long vowels [uː] (rouge, cruise) and [ɑː] (basketball).\
  *Booij 1995: 6; Gussenhoven 1992: 46*
- The set holds the phones a source writes (see
  [conventions](../conventions.md#phones)); open 4.

### Tense

Native vowels (literature).

- Lax: ɪ ʏ ɛ ɑ ɔ. Tense: i y u eː øː aː oː. Schwa is reduced: neither.\
  *Gussenhoven 1992: 46*

Not specified: diphthongs, loan long vowels, nasal vowels.\
No source classifies these as tense or lax.

- The diphthongs behave distributionally as long vowels.\
  *Booij 1995: 18*
- Schwa does too, and schwa is not tense: behaving as long does not make
  a vowel tense.\
  *Booij 1995: 19*
- Gussenhoven lists the diphthongs apart, as "three wide diphthongs".\
  *Gussenhoven 1992: 46*
- Gussenhoven lists the loan long vowels iː yː ɛː œː ɔː as a separate
  set of marginal vowels in recent loans.\
  *Gussenhoven 1992: 46*
- Nasal vowels: no source classifies them.

## WebMAUS eu

Counts (derived: Common Voice Dutch, WebMAUS KAN-MAU and MAU tiers).

- The G2P writes `9:` for the native eu (steun `s t 9: n`, euro,
  gebeuren): 5,875 times.
- The G2P never writes `2:`.
- MAUS realises the `9:` as `2:` 1,949 times.
- CELEX and CGN write these words with øː.

Mapping (derived).

- `9:` (`œː` in WebMAUS IPA) maps to `øː`; `2:` is a variant of it.
- Mapped to `œː`, the same Dutch vowel would be two phones depending on
  the source.

Cost (open 2).

- WebMAUS yields no `œː`: freule-type loans (38 CELEX words) and the
  more open eu before r (deur) become `øː`.
- MAUS's own choice between `2:` and `9:` in the MAU tier is lost.

## Examples

Every core and marginal phone has an example word (`examples.tsv`); see
[conventions](../conventions.md#examples).

Words.

- Most words come from the example list of the CGN transcription
  protocol.\
  *CGN Protocol 2001: 1-2*
- gaat and had come from the CELEX guide's table.\
  *CELEX Dutch guide: Table 2, p. 3-27*
- beamen comes from Gussenhoven.\
  *Gussenhoven 1992: 46*

Transcriptions.

- From the CGN lexicon (its validated canonical column), not from
  WebMAUS.
- Words the CGN lexicon lacks or does not distinguish come from CELEX:
  jazz (d͡ʒ), analyse (iː), centrifuge (yː).
- ɔ̃ and œ̃: Dijon and Verdun; the protocol words congé and parfum have
  no nasal vowel in the CGN lexicon.
- ʔ: no lexicon writes it. The beamen example is the CGN lexicon
  transcription with ʔ added after Gussenhoven's description (derived).

## Conventions and open points

### Conventions (no support in the literature yet)

1. The koud diphthong as `ɑu`.\
   Rests on the transcription systems: CELEX, CGN and SAMPA write ɑu,
   and the CGN documentation gives ɑu or ɔu. Booij writes ɔu,
   Gussenhoven ʌu. A description of Dutch using ɑu, or a phonetic study
   placing the onset, would make this a literature decision.\
   *CGN Fonemische Transcriptie 2000: 11-12; Booij 1995: 6;
   Gussenhoven 1992: 46*

### Open

1. The covers `r`, `x`, `ɣ`: an unspecified feature has the same value
   as a feature that does not apply, so the data cannot tell them apart;
   the covers keep the library descriptors (alveolar trill, velar). A
   source writing uvular and alveolar r apart would need both and a
   cover in one language; the model cannot hold that yet.
2. WebMAUS `9:` -> `øː` (see WebMAUS eu): revisit if a use needs the
   freule vowel apart from eu, or MAUS's `2:`/`9:` choice.
3. Relations: none built for Dutch. Candidates in the data: CELEX /n j/
   against `ɲ` in CGN and WebMAUS; WebMAUS `g` for /k/ before a voiced
   plosive (see Phones).
4. Described phones no alphabet writes ([c], [uː], [ɑː]): added when a
   source writes them.

## Alphabets

### `celex_disc`, `celex_clx`

Labels of Dutch CELEX (DISC and CELEX's own notation).

- 44 labels each, from the Dutch guide's table; all occur in the data.\
  *CELEX Dutch guide: Table 2, p. 3-27*
- Every CELEX-notation transcription parses.

Where the guide's IPA differs from the phone (`source_ipa` column).

- Tense /i y u/: the guide gives iː yː uː; mapped to `i y u`
  (literature; see Phones).
- Loan long i and y: the guide gives iːː yːː; mapped to `iː yː` (derived:
  the loan vowels are long once the native ones are written short).
- Loan long o (zone): the guide gives ɒː; mapped to `ɔː`. Booij and
  Gussenhoven write zone with ɔː (literature). CELEX Dutch has no other
  ɔː, so nothing merges.\
  *Booij 1995: 16; Gussenhoven 1992: 46*
- Short u (put): the guide gives ʉ; mapped to `ʏ` (literature).\
  *Booij 1995: 5; Gussenhoven 1992: 46*
- h: mapped to `ɦ` (literature; see Phones).
- r: the guide gives "ʀ, r"; mapped to the cover `r` (derived; see
  Phones).
- `g` and `dʒ`: written in the library's spelling, `ɡ` (U+0261) and
  `d͡ʒ` with a tie bar.

### `webmaus_sampa`, `webmaus_ipa`

Labels of the BAS Dutch map (67 SAMPA labels, 63 IPA labels).

- Every label is listed, including those that never occur in Dutch
  output (Undescribed).
- `w` -> `ʋ`, `h` -> `ɦ` (literature; see Phones).
- Pause labels (`<p:>`, `<p>`, `#`, `<`, `>`, `<usb>`, `<nib>`) map to
  pause phones.
- CooLeSt TextGrids are WebMAUS output and use this alphabet.

Vowel + glide labels `a:i o:i e:u iu yu`: two phones (literature).

- They map to long vowel + glide (`aː j`, `oː j`, `eː ʋ`, `i ʋ`,
  `y ʋ`).\
  *Booij 1995: 7, 44*
- The CGN documentation writes these "onechte diftongen" (draai, mooi,
  nieuw, duw, sneeuw) as long vowel + /j ʋ/ too.\
  *CGN Fonemische Transcriptie 2000: 12*
- The Dutch G2P never writes these labels: it writes two (mooi
  `m o: j`, nieuw `n i w`); none in Common Voice Dutch or in WebMAUS
  output for CGN.

Diphthong labels (derived).

- `ui` is a variant of `9y` (`œy`): the G2P writes `ui` for the vowel
  of huis, uit, vliegtuig (14,729 times in KAN-MAU); MAUS replaces it by
  `9y` in 11,717 cases.
- `EI` (marked English in the BAS map) is a variant of `Ei` (`ɛi`).

Loan vowel `E:` (derived).

- The G2P writes `E:` mostly where other sources have eː or ə
  (algemene, betere, iedere); 1,433 of 1,926 before r.
- These are G2P errors in single words, not a mapping question: `E:`
  stays `ɛː`.

`9:` and `2:`: see WebMAUS eu.

### `cgn_sampa`

Labels of the CGN broad phonetic transcription (46 labels).

- The symbol set and IPA values from the CGN documentation; every label
  occurs in the CGN word-aligned tiers (12,780 files).\
  *CGN Fonemische Transcriptie 2000: 10-15; CGN Protocol 2001: 1-3*
- `J` (`ɲ`, oranje): 5,018 times in the data.
- Loan and nasal vowel labels (`E: Y: O: E~ A~ O~ Y~`) only in loans.\
  *CGN Protocol 2001: 3*

Where the documentation gives two values (literature).

- `A+` (koud): ɑu or ɔu; mapped to `ɑu` (convention 1).\
  *CGN Fonemische Transcriptie 2000: 11-12*
- `w` (weer): w or ʋ; mapped to `ʋ`.\
  *CGN Fonemische Transcriptie 2000: 15; Booij 1995: 8*
- `Y` (put): œ or ʏ; mapped to `ʏ`.\
  *CGN Fonemische Transcriptie 2000: 10; Booij 1995: 5*

Nasal vowels.

- `E~ A~ O~ Y~` are ɛ̃ ɑ̃ ɔ̃ œ̃ (vaccin, croissant, congé, parfum)
  (literature).\
  *CGN Fonemische Transcriptie 2000: 13*
- `O~` is printed ø̃. The document's font prints ɔ as ø: the koud
  diphthong is printed øu and described as /ɔ/ in the text. So `O~` is
  ɔ̃ (derived).\
  *CGN Fonemische Transcriptie 2000: 10-11, 13*

Corpus notes (derived).

- `Y:` (`œː`) is mostly the filler uh: 29,343 of its 39,372 tokens are
  in uh (all spellings), 7,469 in uhm.
- Markers (`!` for an unreliable alignment, `#`, `[]`) and empty
  intervals are not labels.

### `baldey_sampa`

Labels of the BALDEY segmentation tiers (37 labels, 5,541 files).

- Only labels that occur in the tiers are listed.
- `T` is `øː` (derived): every file with `T` (147) is a word with eu
  (teubel, peuterig).
- `h` -> `ɦ`, `w` -> `ʋ` (literature; see Phones).

### `diphone_codes`

Codes of a diphone experiment (40 labels).

- Lowercase letter codes, one per phone (`ih` ɪ, `vh` ə, `gx` ɣ,
  `dj` d͡ʒ …).
- `-` is an older code for `dj`, a variant (the DISC symbol `_` made
  safe for file names).

## Sources

Full references: [references](../references.md).

Descriptions.

- Main source for inventory, statuses and features: Booij 1995.
- JIPA illustration: Gussenhoven 1992 (lax/tense sets, marginal vowels,
  ʔ).

Alphabets and corpora.

- CELEX, Dutch (Baayen et al. 1995), with its guide.
- WebMAUS Dutch (BAS phoneme map; Kisler et al. 2017).
- Corpus Gesproken Nederlands (CGN): transcription documentation,
  protocol, lexicon and word-aligned tiers.
- BALDEY segmentation tiers (Ernestus & Cutler 2015).
- CooLeSt, Corpus of Dutch Lexical Stress: TextGrids (WebMAUS output)
  (Severijnen et al. 2024).
- Common Voice Dutch, aligned with WebMAUS: label counts.
