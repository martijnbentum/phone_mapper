'''Lexique phoneme set, one table per language (French only).

Lexique 3.83 (New & Pallier, lexique.org) writes the phon and syll fields
in its own one-character code. It looks like SAMPA but differs: Lexique
N is ɲ (agneau), G is ŋ (parking), @ is the nasal ɑ̃ (chanter), ° is
schwa, 8 is ɥ, and 5 1 § are ɛ̃ œ̃ ɔ̃. Labels equal the MAUS French labels
(maus.maus_sampa_to_ipa['fra']), so Lexique and Common Voice French share
one notation. Tables keyed by ISO 639-3 code:

- lexique_to_ipa / ipa_to_lexique

Built from data_sources/lexique/lexique_<iso>.tsv by
scripts/build_lexique.py.
'''
from .mapper import _load_json

name = 'lexique'

languages = ('fra',)


def _load_tables():
    '''Load both tables for every language.'''
    tables = {'lexique_to_ipa': {}, 'ipa_to_lexique': {}}
    for language in languages:
        data = _load_json(f'lexique/{language}.json')
        for key in tables:
            tables[key][language] = data[key]
    return tables


_tables = _load_tables()
lexique_to_ipa = _tables['lexique_to_ipa']
ipa_to_lexique = _tables['ipa_to_lexique']
