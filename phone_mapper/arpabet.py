'''ARPAbet phoneme set for American English.

Tied to the American-English tradition (ARPA, CMUdict), not a
cross-language transcription system.

IPA values follow the usual ARPAbet conversion: American vowel qualities
without length marks (IY i, UW u, AA ɑ, AO ɔ, ER ɝ, OW oʊ). MAUS English
and CELEX English write these vowels iː uː ɑː/ɒ ɔː ɜː əʊ, so ARPAbet and
MAUS labels do not match one to one; AA covers both balm (ɑː) and American
bot (ɒ). See the README table before comparing CMUdict with MAUS output.
'''
from .mapper import _load_json, _load_mapping_pair

name = 'arpabet'

arpabet_to_ipa, ipa_to_arpabet = _load_mapping_pair(
    'arpabet/arpabet_to_ipa.json')
arpabet_to_disc, disc_to_arpabet = _load_mapping_pair(
    'arpabet/arpabet_to_disc.json')
arpabet_to_example_words = _load_json('arpabet/arpabet_to_example_words.json')
