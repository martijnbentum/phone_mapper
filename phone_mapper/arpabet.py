'''ARPAbet phoneme set for American English.

Tied to the American-English tradition (ARPA, CMUdict), not a
cross-language transcription system.

IPA values follow the usual ARPAbet conversion: American vowel qualities
without length marks (IY i, UW u, AA ɑ, AO ɔ, ER ɝ, OW oʊ). MAUS English
and CELEX English write these vowels iː uː ɑː/ɒ ɔː ɜː əʊ, so ARPAbet and
MAUS labels do not match one to one; AA covers both balm (ɑː) and American
bot (ɒ). See the README table before comparing CMUdict with MAUS output.

Exact tables (one phoneme each way; DISC is English CELEX DISC):
- arpabet_to_ipa / ipa_to_arpabet
- arpabet_to_disc / disc_to_arpabet: only the symbols English CELEX has;
  IX UX DX NX Q WH have no English CELEX phone. H is a variant of HH.
Nearest-match tables (closest symbol in the other system, following
CMUdict practice; never use them as inverses):
- disc_to_arpabet_nearest, ipa_to_arpabet_nearest: every English CELEX
  symbol or label, e.g. ɪə (peer) -> IH, as CMUdict writes P IH1 R
- arpabet_to_disc_nearest: every ARPAbet symbol, e.g. DX -> t (butter)
The reason for each approximation, with CELEX and CMUdict examples, is in
data_sources/arpabet/nearest_*.tsv. Built by scripts/build_arpabet.py.
'''
from .mapper import _load_json, _load_mapping_pair

name = 'arpabet'

arpabet_to_ipa, ipa_to_arpabet = _load_mapping_pair(
    'arpabet/arpabet_to_ipa.json')
arpabet_to_disc, disc_to_arpabet = _load_mapping_pair(
    'arpabet/arpabet_to_disc.json')
arpabet_to_example_words = _load_json('arpabet/arpabet_to_example_words.json')

_nearest = _load_json('arpabet/nearest.json')
disc_to_arpabet_nearest = _nearest['disc_to_arpabet_nearest']
ipa_to_arpabet_nearest = _nearest['ipa_to_arpabet_nearest']
arpabet_to_disc_nearest = _nearest['arpabet_to_disc_nearest']
