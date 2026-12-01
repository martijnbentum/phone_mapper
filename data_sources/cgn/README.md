# CGN phone set: source documents

`cgn_nld.tsv`: the CGN symbol set with the IPA its documentation gives,
typed by hand (the PDFs' text layer is unreadable for the
IPA column). Columns: label (CGN symbol), example (the document's word),
ipa (the IPA meant), printed (the glyph as printed, when it differs),
page (in the rationale).

Sources (CGN release 2 documentation; licensed, not copied into this
repository; paths are relative to the CGN release):

- Rationale: "Fonemische Transcriptie", versie 2 (4 april 2000),
  `doc_Dutch/topics/annot/phonetics/fon_verantw_nl.pdf`,
  section 3 "Representatie van segmenten", pp. 10-15: tables with IPA,
  YAPA, CGN, SAMPA, CELEX and DISC per segment. Its IPA column is "based
  on Booij (1995), Collier & Droste (1975), De Schutter (1979), Kager
  (1989), Trommelen & Zonneveld (1989)" (p. 10).
- Protocol: "Protocol voor Brede Fonetische Transcriptie", versie 12
  (24/09/2001), same directory, `fon_prot.pdf`: the symbol set with
  example words (pp. 1-2); rule B.9 (p. 3): the loan vowel and nasal
  vowel symbols `E: Y: O: E~ A~ O~ Y~` only in loan words.

- Lexicon: CGN lexicon 2.0, `data/lexicon/text/cgnlex_2.0.txt` (fields separated by `\`; field 7 Dutch canonical
  transcription, field 10 "Uitspraak CELEX": syllables and main stress,
  CGN symbol set, mostly checked by hand, field 11 status V/O). Field
  documentation: `doc_Dutch/topics/lexicon/README_cgnlex_V2.0.htm`, which
  calls the CELEX-column representation "phonemic, at a level between
  phonological and phonetic". Source of most Dutch example transcriptions
  (`phone_mapper/data/languages/nld/examples.tsv`).

Notes on the rationale's IPA column:

- Length is not marked on the native long vowels (`i y e ø a o u`): "since
  vowel length is not phonologically distinctive in Dutch ... the CGN
  does not mark vowel lengthening" (p. 11). Loan long vowels carry `ː`.
- The document's IPA font maps some glyphs wrongly in print: `´` stands
  for `ɛ`, `å` for `ɑ`, `ø` for `ɔ`. Evidence: the diphthong of koud is
  printed `åu/øu` and described in the text as "a /ɑ/ ... or a /ɔ/"
  (p. 12). So congé, printed `ø̃`, is `ɔ̃` (CGN `O~`; French congé
  [kɔ̃ʒe]). `w/ʊ` is read as `w/ʋ` (same font; weer).
- p. 12: CGN writes the "onechte diftongen" (a:i draai, o:i mooi, ui
  roeiboot, iu nieuw, yu duw, e:u sneeuw) as a long vowel plus a
  semivowel /j, w/, "in line with the other symbol sets and the
  phonological argument".
- p. 13: the freule vowel is written `Y:` rather than SAMPA `9:` ("the
  idiosyncratic symbol /9:/ is to be avoided").
