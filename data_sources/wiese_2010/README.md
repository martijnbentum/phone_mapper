# Wiese (2010): German phoneme system, source notes

Source: Wiese, Richard (2010). *Phonetik und Phonologie*. Paderborn:
Wilhelm Fink (utb 3354). ISBN 9783825233549 (eBook 9783838533544).
Licensed eBook (EBSCO); the chapter PDFs are not part of this
repository.
Page numbers below are the book's printed page numbers.

Typed by hand. The PDF text layer uses a legacy IPA font
that stores IPA symbols under ordinary letter codes, so extracted text is
misleading. For example, the vowel `ɔ` (Tonne) and the fricative `ç`
(ich) both extract as the letter "ç"; `ə` extracts as "´" and `ɐ` as
"å". This is an extraction artifact only, unrelated to phonetics.
Symbols were mapped back from the example words and checked against the
page images where it mattered (table 15, p. 48).

`wiese_2010_deu.tsv`: the consonant table (14, pp. 46-47), the vowel table
(15, p. 48), the affricates (17, p. 51) and the marginal or loan sounds
discussed in 4.3. Columns: ipa, class, wiese_status (phoneme / allophone
of / questioned / predictable / marginal / loan, replaced), example
(Wiese's minimal pairs or examples), page, note. The example words and
their transcriptions are part of the language and may be reused.

Standard German (Standardvariante) throughout, unless noted.

## r (pp. 32, 45, 55, 107-108)

- One r phoneme, written `/ʁ/`. Realisations vary by region (alveolar
  trill, uvular trill, fricative, approximant); the word stays the same
  (p. 45).
- `[ʁ]` in the syllable onset; vocalised to `[ɐ]` in the rhyme, which is
  obligatory in standard German (no `[əʁ]` alternative, p. 108).
  Alternations: Lehrer `[leːʁɐ]` – Lehrerin `[leːʁəʁɪn]`, Filter `[fɪltɐ]`
  – Filtrat `[fɪltʁaːt]`, Meer `[meːɐ]` – Meere `[meːʁə]`, Autor
  `[ʔaʊtoɐ]` – Autoren `[ʔaʊtoːʁən]` (p. 55); heiter `[haɪtɐ]` – heitre
  `[haɪtʁə]`, Dekor `[dekoɐ]` – dekorieren (p. 108).
- `[ɐ]` "can be syllabic or non-syllabic (as in Dekor)" (p. 108).
- Wiese's own transcriptions mark the non-syllabic `[ɐ̯]` only sometimes:
  Tier `[tʰiːɐ̯]`, dir `[d̥iɐ̯]` (p. 118), apart `[ʔaˈpaɐ̯t]` (p. 84),
  farbig `[faɐ̯bɪç]` (p. 119), but Meer `[meːɐ]` (p. 55), Paar `[paːɐ]`
  (p. 17).
- Relevance: CELEX's single `r` matches the phoneme; MAUS `r`/`6`/`6_^`
  match `[ʁ]`/`[ɐ]`/`[ɐ̯]` (see `docs/languages/deu.md`).

## ç and x (pp. 53-55, 62, 101, 121)

- Allophones of one phoneme. `[x]` only after non-front vowels
  `u ʊ o ɔ a`: Buch `[buːx]`, Flucht, hoch, Docht, flach. `[ç]` after front
  vowels (Bücher, flüchtig, möchte, Fläche), after consonants (manch,
  durch, solch, Milch, München) and initially in loans (Chemie `[çemiː]`,
  China `[çiːna]`) (p. 54, example 20).
- Domain is the stem: Biochemie `[bioçemiː]`, not `*[bioxemiː]` (p. 101).
- Spelled `<ch>` for both (p. 62). Spirantised /g/ follows the same split
  in northern varieties: Tag `[tax]`, Weg `[veːç]` (p. 121).
- Duden lists initial `[x]` in foreign names (Juan `[xuan]`, p. 53).
- Relevance: CELEX `x` covers both and maps to `ç`; MAUS writes them
  apart (see `docs/languages/deu.md`). See also Kloster-Jensen, M.
  (1991), More on German [ç] and [x], *Journal of the International
  Phonetic Association* (letter), 42-44.

## Tense and lax, length (pp. 37-38, 49, 76, 115)

- Seven long/short pairs (`iː ɪ`, `eː ɛ`, `yː ʏ`, `øː œ`, `uː ʊ`, `oː ɔ`,
  `aː a`); the long member is longer and more peripheral ("gespannt",
  tense). Whether `aː`/`a` differ in tenseness is unclear (p. 49).
- `a`/`aː`: Wiese treats both as central, differing in length only; other
  authors write `[a]` – `[ɑː]`; the length-only version fits northern
  pronunciation (pp. 37-38).
- `ɛː` is "a long version of the same vowel" as `ɛ`; some speakers merge
  `ɛː` and `eː` (p. 48).
- No word ends in a short lax vowel `ɪ ʏ ɛ œ a ɔ ʊ` (p. 76). Stressed open
  syllables always have long vowels, also in loans: Kino, Dekade (p. 115).
- Short tense vowels in unstressed syllables are not discussed, but used
  in transcriptions: Idee `[ʔiˈdeː]`, oval `[ʔoˈvaːl]`, ok `[ʔoˈkeː]`,
  Poesie `[poeˈziː]`, Zoologe `[tsooˈloːɡə]`, Realismus `[ʁeaˈlɪsmʊs]`
  (pp. 83-84). This matches MAUS short `i e o u y` (see `docs/languages/deu.md`).

## Diphthongs, glides, non-syllabic mark (pp. 38-39, 50-53, 74)

- `/aɪ aʊ ɔʏ/` (table 15 prints `/ɔɪ/`; p. 110 has `/ɔʏ/`). Transcribed
  with the non-syllabic mark on the second part: `[aɪ̯]` (p. 39).
  Phoneme status unresolved (pp. 50-51).
- Marginal: `[ʊɪ̯]` (hui, p. 39), `[ɛɪ̯]` (ok, hey), counted as German
  because it is not replaced by `[aɪ]` (p. 53).
- Continuum `[i]` – `[i̯]` – `[j]` – `[ʝ]`, chosen by syllable structure
  (p. 39).

## Loans and nasal vowels (pp. 52-53)

- No sharp border between German and foreign words. Criterion: a sound is
  German unless there is a recognisable tendency to replace it.
- Nasal vowels in French loans (Balkon `[balˈkõ]`, Restaurant
  `[rɛstoˈrã]` in Duden) are usually replaced by vowel + `ŋ`:
  `[balˈkɔŋ]`, `[rɛstoˈraŋ]` (see `docs/languages/deu.md`).

## Glottal stop (pp. 25, 31, 56, 83-85)

- Not a phoneme. Inserted when a foot would begin with a vowel: word
  initially (Apfel, Idee, oval) and word internally before a stressed
  vowel (Theater `[teˈʔaːtɐ]`, Poet, real, chaotisch; not in Chaos,
  Poesie). May be absent in southern varieties (p. 84).

## Other processes (ch. 8, 9)

- Affricates `p͡f t͡s t͡ʃ d͡ʒ`: unit or sequence unresolved; `d͡ʒ` only in
  loans (pp. 51-52).
- Syllabic sonorants `[n̩ m̩ l̩]` alternate freely with schwa + sonorant
  and are probably more frequent: Segel `[zeːɡl̩]`, laufen `[laʊfn̩]`
  (p. 107). Not `ŋ`; r always becomes `[ɐ]`.
- Schwa: unstressed only; inserted or dropped (Segel – Segler; and(e)re)
  (pp. 56, 107-109).
- Final devoicing at the syllable end: regnen `[ʁeːk.nən]`, Händler
  `[hɛnt.lɐ]`; Duden gives `[reːɡnən]` (pp. 102-104).
- Nasal assimilation; `ŋ` possibly from `/ng/` (pp. 104-106).
- g-spirantisation: König `[køːnɪç]` (standard, after `ɪ` only), `[køːnɪk]`
  (southern); northern Tag `[tax]` (pp. 119-121).
- Plosive contrast: aspirated `[pʰ tʰ kʰ]` vs voiceless lenis
  `[b̥ d̥ ɡ̊]` in standard German (pp. 116-118). Allophones `[c]` in Kind
  (p. 31), devoiced `[l̥]` in Kleid (p. 34).

## Syllables (ch. 6; also for the syllabifier)

- Onset preference: Bonus `[boː.nʊs]` (p. 69). Sonority hierarchy:
  plosives < fricatives < nasals < `l` < `ʁ` < high vowels < vowels
  (pp. 71-72); fails for `lr` onsets and plosive-fricative clusters
  (`ts st tʃ ʃt`, p. 72).
- Ambisyllabic consonants after short lax vowels (bitte, Wasser, Lappen,
  pp. 75-76). Polster allows two parses (p. 75).

Further sources Wiese relies on: Kohler (1995), *Einführung in die
Phonetik des Deutschen*; Mangold (2005), *Duden Aussprachewörterbuch*;
Wiese (1996), *The Phonology of German*.
