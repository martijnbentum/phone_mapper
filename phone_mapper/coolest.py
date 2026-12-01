'''Phoneme set of the COOLEST dataset's textgrids.

Idiosyncratic to that dataset, not a general transcription standard.
Some IPA symbols have two dataset symbols (aliases); the inverse table
keeps one of them.
'''
from .mapper import _load_mapping_pair

name = 'coolest'

coolest_to_ipa, ipa_to_coolest = _load_mapping_pair(
    'coolest/coolest_to_ipa.json')
