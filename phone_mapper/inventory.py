'''Phone inventories, one per language.

Each language's inventory is the set of IPA labels its tables may produce,
with a type per label (vowel, non-syllabic vowel, diphthong, consonant,
non-speech) and the tables that use it. Aliases map other spellings of a
label (older table versions, other corpora) to the inventory label, per
language: an alias in one language never affects another. Keyed by ISO
639-3 code.

Built by scripts/build_inventory.py from the language's tables and
data_sources/inventory/aliases_<iso>.tsv.
'''
import unicodedata

from .mapper import _load_json

name = 'inventory'

languages = ('nld', 'deu', 'eng', 'fra')


def _load():
    labels, sources, aliases = {}, {}, {}
    for language in languages:
        data = _load_json(f'inventory/{language}.json')
        labels[language] = data['labels']
        sources[language] = data['sources']
        aliases[language] = data['aliases']
    return labels, sources, aliases


ipa_inventory, ipa_sources, ipa_aliases = _load()


def normalize(label, language):
    '''Return the inventory label for a label or one of its aliases.
    label           IPA label, any Unicode normalisation form
    language        ISO 639-3 code, e.g. 'nld'
    Raises KeyError for an unknown language and ValueError for a label that
    is neither in the inventory nor an alias.
    '''
    inventory = ipa_inventory[language]
    label = unicodedata.normalize('NFC', label)
    label = ipa_aliases[language].get(label, label)
    if label not in inventory:
        raise ValueError(f'{label!r} is not in the {language} inventory')
    return label
