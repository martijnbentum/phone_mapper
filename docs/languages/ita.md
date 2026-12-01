# Italian (`ita`)

Standard Italian as described in the JIPA illustration (Rogers &
d'Arcangeli 2004), with regional variants where a source writes them.

## Sources

Descriptions:

- Rogers, D. & d'Arcangeli, L. (2004). Italian. *Journal of the
  International Phonetic Association* 34(1): 117-121.
  doi:10.1017/S0025100304001628. Main source for the inventory, the
  statuses and the example words.
- Bertinetto, P. M. & Loporcaro, M. (2005). The sound pattern of Standard
  Italian, as compared with the varieties spoken in Florence, Milan and
  Rome. *Journal of the International Phonetic Association* 35(2):
  131-151. doi:10.1017/S0025100305002148.
- Ledgeway, A. (2016). Italian, Tuscan, and Corsican. In A. Ledgeway &
  M. Maiden (eds.), *The Oxford Guide to the Romance Languages*,
  206-227. Oxford: Oxford University Press.
- Sampson, R. (2016). Sandhi phenomena. In Ledgeway & Maiden (eds.),
  669-680.
- Schmid, S. (2016). Segmental phonology. In Ledgeway & Maiden (eds.),
  ch. 25.

Transcription systems (alphabets):

- `webmaus_sampa`, `webmaus_ipa`: WebMAUS Italian (BAS phoneme map).
- `phonitalia`: PhonItalia 1.10. Goslin, J., Galluzzi, C. & Romani, C.
  (2014). PhonItalia: a phonological lexicon for Italian. *Behavior
  Research Methods* 46(3): 872-886. doi:10.3758/s13428-013-0400-8.

Corpus for the examples and the label counts: Common Voice Italian
(84,358 clips), aligned with WebMAUS.

Checked, not used as an alphabet: the Montreal Forced Aligner dictionary
`italian_cv` (v2.0.0), whose phone set (from Epitran) lacks d͡z and mixes
`g` and `ɡ`. Consulted: Wikipedia, *Italian phonology*, *Help:IPA/Italian*
and *Regional Italian*.

## Alphabets

**WebMAUS.** Every label of the BAS Italian map is listed. Closure and
release labels (`t_cl`, `t_rl` …) are variants of their phone; Common
Voice Italian never uses them. The labels for glide + vowel (`ja jo ju
wa we wi wO`) are variants of their vowel for now (convention,
provisional; see open points); Common Voice Italian never uses them
either, and uses `ei` three times.

**PhonItalia.** One character per phone. Long consonants are written
double, affricates included (`cc` = t͡ʃ t͡ʃ). `s` covers both /s/ and /z/:
the lexicon writes no voicing contrast (Goslin et al. 2014: 876). The
transcriptions were produced by a speech synthesiser's letter-to-sound
rules and corrected by two linguists with a Roman accent, which may
colour the choice between e/ɛ and o/ɔ (Goslin et al. 2014: 876).

## Statuses

**Core** (literature): the phonemes of Rogers & d'Arcangeli (2004:
117-119): /p b t d k ɡ m n ɲ r t͡s d͡z t͡ʃ d͡ʒ f v s z ʃ j w l ʎ/ and
/i e ɛ a ɔ o u/. The open-close contrast of the mid vowels exists only
in stressed syllables (Rogers & d'Arcangeli 2004: 119) and is neutralised
in most regional varieties (Ledgeway 2016: 208). /s/-/z/ contrast only
between vowels and only in Tuscany (Ledgeway 2016: 210); /t͡s/-/d͡z/ only
in the standard and central varieties (Ledgeway 2016: 210). [ŋ] before
velars (Rogers & d'Arcangeli 2004: 118) is a core allophone.

**Long consonants: core, one phone** (convention, with literature for
the contrast). /p b t d k ɡ m n r t͡ʃ d͡ʒ f v s l/ geminate
contrastively; /ɲ ʃ ʎ t͡s d͡z/ are always long between vowels (Rogers &
d'Arcangeli 2004: 117-118). phone_mapper writes a long consonant as one
phone (`tː`), shared by the two syllables (`fat.to`), as WebMAUS does
(one label, one interval in the alignments). The usual phonological
analysis is two occurrences of the short phoneme; the alternative treats
the long consonant as a phoneme of its own (Rogers & d'Arcangeli 2004:
118, citing Schmid 1999: 167). PhonItalia's two-phone spelling is
related to the one phone by relations (below).

**Marginal** (literature):

- ʒ: French loans (gara[ʒ]e); the Tuscan and central allophone of /d͡ʒ/
  between vowels (Gigio [ˈd͡ʒiʒo]) (Ledgeway 2016: 210).
- ə: support vowel after a phrase-final consonant (Rogers & d'Arcangeli
  2004: 118); unstressed vowels in the upper south (napoletano
  [napələˈtanə]; Ledgeway 2016: 209).
- ð: Florentine voiced stops fricativise between vowels (i denti
  [i ˈðɛnti]; Sampson 2016: 671).
- ʔ: between two vowels at a word boundary, only in strongly
  hyperarticulated, emphatic speech (Bertinetto & Loporcaro 2005: 139).
  On WebMAUS's use of ʔ, see below.

**Undescribed**: θ øː yː, labels of the generic BAS set that no Italian
description lists.

**Not yet decided**: the closing diphthongs ai ei ɛi oi ɔi and the vowel
sequences io ue oɛ, which WebMAUS writes as single labels (open point).

**Tense**: not used; no Italian description uses a tense/lax distinction.

## WebMAUS ʔ

WebMAUS writes `?` 30,583 times in the Common Voice Italian alignments
(derived: corpus counts). Every token stands before a word-initial a, e,
ɛ or i, never before o, ɔ or u, and never before a consonant. Before the
`?` comes a vowel (66%), a pause (22%) or a consonant (12%). This
conflicts with the descriptions:

- After a vowel, two vowels across a word boundary are joined: one
  becomes a glide, they fuse, or one is deleted (Sampson 2016: 669;
  Rogers & d'Arcangeli 2004: 119); a glottal stop appears only in
  emphatic speech (Bertinetto & Loporcaro 2005: 139). Most WebMAUS tokens
  follow an unstressed vowel before the function words e and è, the
  context most liable to joining.
- After a consonant, clitics such as non, in, per and il resyllabify with
  the following word (non esce [no.ˈnɛʃ.ʃe]; Ledgeway 2016: 214), yet
  WebMAUS writes non ʔè and per ʔil, and ʔ after an elided article
  (l'anno).
- No description restricts glottal onsets to particular vowels.
- Glottalisation is reported after phrase-final stressed open syllables
  (verrà; Vayra 1994 and Stevens & Hajek 2006, cited in Sampson 2016:
  675), a context where WebMAUS writes no `?`.

After a pause the WebMAUS `?` is compatible with the descriptions: onsets
are created or strengthened after a pause, variably, across Romance
(Sampson 2016: 671; his examples are French).

The WebMAUS transcriptions may therefore need a repair before use:
deleting `?` after vowels and consonants, keeping it after a pause
(open point).

## Relations

PhonItalia to WebMAUS (unconditional):

- the 20 doubled consonants -> the long phone (`t t` -> `tː`,
  `t͡s t͡s` -> `t͡sː`) (literature: Rogers & d'Arcangeli 2004: 117-118;
  Goslin et al. 2014).

WebMAUS to PhonItalia (unconditional):

- the long phones -> doubled consonants (the reverse);
- `z` -> `s`: PhonItalia writes no voicing contrast (literature: Goslin
  et al. 2014: 876);
- `ŋ` -> `n`: allophone before velars, PhonItalia writes /n/
  (literature: Rogers & d'Arcangeli 2004: 118);
- `ʔ` -> nothing: PhonItalia writes no glottal stop (derived);
- not mapped (reported): ə ʒ ð θ øː yː.

Conditional relations (not built yet): PhonItalia `s` -> /s/ or /z/
by context, and raddoppiamento fonosintattico, the lengthening of a
word-initial consonant after a stressed final vowel or a trigger word,
in standard and central-southern Italian, not in the north (Rogers &
d'Arcangeli 2004: 118; Sampson 2016: 674-675).

## Examples

Example words for every core and marginal phone (`examples.tsv`),
following the [conventions](../conventions.md#examples):

- Rogers & d'Arcangeli's (2004: 118-119) words, with WebMAUS
  transcriptions from Common Voice. Five of their words do not occur in
  Common Voice (bare, cialda, avare, osare, sciali); other words replace
  them, and the note says so.
- Short t͡s and d͡z: word-initial words (zio, zero); Rogers &
  d'Arcangeli's words pazza and gazza contain the long phones.
- Long consonants: common Common Voice words (fatto, anno, figlio …).
- ŋ ʒ ə ð ʔ: from the literature, because the WebMAUS canonical
  transcriptions never write them. The ʔ example (paltò ʔamaranto) is
  built from Bertinetto & Loporcaro's (2005: 139) description; their
  transcription has no ʔ (derived).
- WebMAUS writes gazza with a voiceless affricate (`g a tts a`), where
  Rogers & d'Arcangeli have /d͡z/.

## Conventions and open points

Conventions (no support in the literature yet):

1. Long consonants as one phone. Matches WebMAUS; the usual analysis has
   two phonemes (see Statuses). A source that argues for the one-phone
   (or one-segment) analysis would turn this into a literature decision.
2. Glide + vowel labels (`ja`, `wO` …) as variants of their vowel,
   provisional. Rogers & d'Arcangeli (2004: 118) transcribe uomo
   /ˈwɔmo/ with a separate /w/, which supports a sequence of two phones
   (j + a); that needs a mapping from one label to two phones, which the
   library does not have yet.
3. `ʔ` -> nothing in the relation to PhonItalia.

Open:

1. The status of the closing diphthongs (ai ei ɛi oi ɔi) and the vowel
   sequences (io ue oɛ). Bertinetto & Loporcaro (2005: 139) treat closing
   diphthongs as vowel + semivowel and io, ue, oɛ as hiatus; to be
   decided together with convention 2.
2. A repair of the WebMAUS `?` labels (see WebMAUS ʔ).
3. The conditional relations (PhonItalia `s`, raddoppiamento).
