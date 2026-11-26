'''CELEX phoneme sets, one table per language.

CELEX writes pronunciations in DISC (one character per phone) and in its
own CELEX notation. The same DISC symbol can stand for different sounds
in different languages (w is ʋ in Dutch), so each language has its own
tables, keyed by ISO 639-3 code:

- disc_to_ipa / ipa_to_disc
- celex_to_ipa / ipa_to_celex

Each table holds only the symbols that occur in that language's CELEX
word forms. Labels follow the language's inventory
(phone_mapper.inventory). Built by scripts/build_celex_disc.py from the
source tables in data_sources/celex/ (the language's CELEX guide for deu
and eng, the shared CELEX tables for nld) plus the reviewed overrides.
'''
from .mapper import _load_json

name = 'celex_disc'

languages = ('nld', 'deu', 'eng')


def _load_tables():
    '''Load the four tables for every language.'''
    tables = {key: {} for key in ('disc_to_ipa', 'ipa_to_disc',
        'celex_to_ipa', 'ipa_to_celex')}
    for language in languages:
        data = _load_json(f'celex/{language}.json')
        for key in tables:
            tables[key][language] = data[key]
    return tables


_tables = _load_tables()
disc_to_ipa = _tables['disc_to_ipa']
ipa_to_disc = _tables['ipa_to_disc']
celex_to_ipa = _tables['celex_to_ipa']
ipa_to_celex = _tables['ipa_to_celex']
