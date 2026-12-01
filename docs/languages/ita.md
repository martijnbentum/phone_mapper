# Italian (`ita`)

Standard Italian as described in the JIPA illustration, with regional
variants where a source writes them.\
*Rogers & d'Arcangeli 2004*

## Sources

Full references: [references](../references.md#italian).

- Descriptions: Rogers & d'Arcangeli 2004 (main source for inventory,
  statuses and example words); Bertinetto & Loporcaro 2005; Ledgeway
  2016; Sampson 2016; Schmid 2016.
- Alphabets: WebMAUS Italian (BAS phoneme map); PhonItalia 1.10 (Goslin
  et al. 2014).
- Corpus for examples and label counts: Common Voice Italian, aligned
  with WebMAUS.
- Checked, not used as an alphabet: Montreal Forced Aligner `italian_cv`.
  Its phone set lacks d͡z and mixes `g` and `ɡ`.
- Consulted: Wikipedia, *Italian phonology*, *Help:IPA/Italian*,
  *Regional Italian*.

## Alphabets

`webmaus_sampa`, `webmaus_ipa`

- Every label of the BAS Italian map is listed.
- Closure and release labels (`t_cl`, `t_rl` …) are variants of their
  phone. Common Voice Italian never uses them.
- Glide + vowel labels (`ja jo ju wa we wi wO`) are variants of their
  vowel for now (convention 2). Common Voice Italian never uses them.

`phonitalia`

- One character per phone.
- Long consonants are written double, affricates included (`cc` =
  t͡ʃ t͡ʃ).
- `s` covers /s/ and /z/: no voicing contrast is written.\
  *Goslin et al. 2014: 876*
- Transcriptions come from letter-to-sound rules, corrected by two
  linguists with a Roman accent. This may colour the choice between e/ɛ
  and o/ɔ.\
  *Goslin et al. 2014: 876*

## Statuses

**Core** (literature)

- Consonants: /p b t d k ɡ m n ɲ r t͡s d͡z t͡ʃ d͡ʒ f v s z ʃ j w l ʎ/.\
  *Rogers & d'Arcangeli 2004: 117-118*
- Vowels: /i e ɛ a ɔ o u/.\
  *Rogers & d'Arcangeli 2004: 119*
- The mid vowels contrast open and close only in stressed syllables.\
  *Rogers & d'Arcangeli 2004: 119*
- Most regional varieties neutralise this contrast.\
  *Ledgeway 2016: 208*
- /s/ and /z/ contrast only between vowels, and only in Tuscany.\
  *Ledgeway 2016: 210*
- /t͡s/ and /d͡z/ contrast only in the standard and central varieties.\
  *Ledgeway 2016: 210*
- [ŋ] occurs before velars, as an allophone of /n/.\
  *Rogers & d'Arcangeli 2004: 118*

**Long consonants: core, one phone** (convention 1; the contrast is
literature)

- /p b t d k ɡ m n r t͡ʃ d͡ʒ f v s l/ geminate, with contrastive effect.\
  *Rogers & d'Arcangeli 2004: 117*
- /ɲ ʃ ʎ t͡s d͡z/ are always long between vowels.\
  *Rogers & d'Arcangeli 2004: 117*
- The usual analysis: two occurrences of the short phoneme. The
  alternative: a phoneme of its own.\
  *Rogers & d'Arcangeli 2004: 118; Schmid 1999: 167 (second-hand)*
- phone_mapper writes a long consonant as one phone (`tː`), shared by
  the two syllables (`fat.to`). WebMAUS does the same: one label, one
  interval in the alignments.
- PhonItalia's two phones relate to the one phone by relations (below).

**Marginal** (literature)

- ʒ occurs in French loans (gara[ʒ]e).\
  *Ledgeway 2016: 210*
- ʒ is the Tuscan and central allophone of /d͡ʒ/ between vowels (Gigio
  [ˈd͡ʒiʒo]).\
  *Ledgeway 2016: 210*
- ə supports a phrase-final consonant.\
  *Rogers & d'Arcangeli 2004: 118*
- ə replaces unstressed vowels in the upper south (napoletano
  [napələˈtanə]).\
  *Ledgeway 2016: 209*
- ð: Florentine voiced stops fricativise between vowels (i denti
  [i ˈðɛnti]).\
  *Sampson 2016: 671, citing Giannelli 2000: 29 (second-hand)*
- ʔ occurs between vowels at a word boundary, only in strongly
  hyperarticulated, emphatic speech. On WebMAUS's use of ʔ, see below.\
  *Bertinetto & Loporcaro 2005: 139*

**Undescribed**

- θ øː yː: labels of the generic BAS set; no Italian description lists
  them.

**Not yet decided** (open 1)

- Closing diphthongs ai ei ɛi oi ɔi.
- Vowel sequences io ue oɛ.

**Tense**: not used. No Italian description uses a tense/lax
distinction.

## WebMAUS ʔ

Counts (derived: Common Voice Italian, WebMAUS MAU tier)

- WebMAUS writes `?` 30,583 times.
- Every `?` stands before a word-initial a, e, ɛ or i.
- It never stands before o, ɔ or u, nor before a consonant.
- Before the `?` comes a vowel (66%), a pause (22%) or a consonant (12%).

Conflicts with the literature

- Two vowels across a word boundary are joined: one becomes a glide,
  they fuse, or one is deleted.\
  *Sampson 2016: 669; Rogers & d'Arcangeli 2004: 119*
- A glottal stop between them appears only in emphatic speech.\
  *Bertinetto & Loporcaro 2005: 139*
- Most WebMAUS `?` follow an unstressed vowel before the function words
  e and è: the context most liable to joining.
- Clitics such as non, in, per and il resyllabify with the following
  word (non esce [no.ˈnɛʃ.ʃe]).\
  *Ledgeway 2016: 214*
- Yet WebMAUS writes non ʔè, per ʔil, and ʔ after an elided article
  (l'anno).
- No description restricts glottal onsets to particular vowels.
- Glottalisation is reported after phrase-final stressed open syllables
  (verrà). WebMAUS writes no `?` there.\
  *Sampson 2016: 675, citing Vayra 1994 and Stevens & Hajek 2006
  (second-hand)*

Compatible with the literature

- After a pause, onsets are created or strengthened, variably, across
  Romance. The examples given are French.\
  *Sampson 2016: 671*

Consequence: the WebMAUS transcriptions may need a repair before use:
delete `?` after vowels and consonants, keep it after a pause (open 2).

## Relations

PhonItalia to WebMAUS (unconditional)

- The 20 doubled consonants become the long phone (`t t` -> `tː`,
  `t͡s t͡s` -> `t͡sː`) (literature).\
  *Rogers & d'Arcangeli 2004: 117-118; Goslin et al. 2014*

WebMAUS to PhonItalia (unconditional)

- The long phones become doubled consonants (the reverse).
- `z` -> `s`: PhonItalia writes no voicing contrast (literature).\
  *Goslin et al. 2014: 876*
- `ŋ` -> `n`: allophone before velars; PhonItalia writes /n/
  (literature).\
  *Rogers & d'Arcangeli 2004: 118*
- `ʔ` -> nothing: PhonItalia writes no glottal stop (derived).
- Not mapped (reported): ə ʒ ð θ øː yː.

Conditional (open 3)

- PhonItalia `s` -> /s/ or /z/ by context.
- Raddoppiamento fonosintattico: a word-initial consonant lengthens after
  a stressed final vowel or a trigger word. Standard and central-southern
  Italian, not the north.\
  *Rogers & d'Arcangeli 2004: 118; Sampson 2016: 674-675*

## Examples

Every core and marginal phone has an example word (`examples.tsv`); see
[conventions](../conventions.md#examples).

- Words of Rogers & d'Arcangeli, with WebMAUS transcriptions from Common
  Voice.\
  *Rogers & d'Arcangeli 2004: 118-119*
- Five of their words are not in Common Voice (bare, cialda, avare,
  osare, sciali). Other words replace them; the note says so.
- Short t͡s and d͡z: word-initial words (zio, zero). Their words pazza
  and gazza contain the long phones.
- Long consonants: common Common Voice words (fatto, anno, figlio …).
- ŋ ʒ ə ð ʔ: from the literature. WebMAUS canonical transcriptions never
  write them.
- The ʔ example (paltò ʔamaranto) is built from the description; the
  source's own transcription has no ʔ (derived).\
  *Bertinetto & Loporcaro 2005: 139*
- WebMAUS writes gazza with a voiceless affricate (`g a tts a`), where
  Rogers & d'Arcangeli have /d͡z/.

## Conventions and open points

Conventions (no support in the literature yet)

1. Long consonants as one phone.
   - Matches WebMAUS; the usual analysis has two phonemes (see
     Statuses).
   - A source arguing for a one-segment analysis would make this a
     literature decision.
2. Glide + vowel labels (`ja`, `wO` …) as variants of their vowel,
   provisional.
   - Rogers & d'Arcangeli transcribe uomo /ˈwɔmo/ with a separate /w/.
     This supports a sequence of two phones (j + a).\
     *Rogers & d'Arcangeli 2004: 118*
   - A sequence needs a mapping from one label to two phones; the
     library does not have one yet.

Open

1. Status of the closing diphthongs (ai ei ɛi oi ɔi) and the vowel
   sequences (io ue oɛ); decide together with convention 2.
   - Closing diphthongs are vowel + semivowel; io, ue, oɛ are hiatus.\
     *Bertinetto & Loporcaro 2005: 139*
2. A repair of the WebMAUS `?` labels (see WebMAUS ʔ).
3. The conditional relations (PhonItalia `s`, raddoppiamento).
