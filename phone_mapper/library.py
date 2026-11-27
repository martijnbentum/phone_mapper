'''IPALibrary: every phone any language uses, language-neutral.

Loaded from phone_mapper/data/library/phones.tsv, one row per IPA label
with its category and articulatory descriptors; the features are derived
from the descriptors (phone_mapper.features). The library knows no
languages: language-specific facts (roles, cover meanings, notes, aliases)
belong to a language subset.

Descriptor columns (empty when not applicable):
    place, manner, voicing                  consonants
    height, backness, rounding, tense       vowels and diphthongs
    length, nasality, palatalized,          modifiers
    syllabic, rhotic, optional
    components                              diphthong parts, space separated
Diphthongs take their features from the first component, as in phraser.
Tenseness is how a language classifies its vowels, not a fact of the IPA
label: a vowel without a tense descriptor gets tense 0 (unspecified), and
the language sets it (English ɔː tense, Dutch ɔː lax).
Modifiers: length long sets long; palatalized yes adds a palatal secondary
articulation; syllabic yes/no sets syllabic; rhotic yes is a descriptor
only (the feature set has no rhotic feature); optional yes marks a phone
that may or may not be said (ʳ, possible linking r).
'''
import csv
import unicodedata
from functools import lru_cache
from pathlib import Path

from .features import consonant_features, vowel_features
from .phone import Phone

PATH = Path(__file__).parent / 'data' / 'library' / 'phones.tsv'
DESCRIPTORS = ('base', 'place', 'manner', 'voicing', 'height', 'backness',
    'rounding', 'tense', 'length', 'nasality', 'palatalized', 'syllabic',
    'rhotic', 'optional', 'components')
ALLOWED = {
    'voicing': ('voiced', 'voiceless'),
    'height': ('close', 'near-close', 'close-mid', 'mid', 'open-mid',
        'near-open', 'open'),
    'backness': ('front', 'central', 'back'),
    'rounding': ('rounded', 'unrounded'),
    'tense': ('tense', 'lax'),
    'length': ('long', 'short'),
    'nasality': ('nasal', 'oral'),
    'palatalized': ('yes', 'no'),
    'syllabic': ('yes', 'no'),
    'rhotic': ('yes', 'no'),
    'optional': ('yes', 'no'),
}
PALATAL = {'dorsal': '+', 'high': '+', 'low': '-', 'front': '+', 'back': '-'}


def derive_features(category, d):
    '''Return Features for one phone from its category and descriptors.'''
    if category == 'non-speech': return None
    if category == 'consonant':
        features = consonant_features(d['place'], d['manner'],
            d['voicing'] == 'voiced')
        changes = {}
        if d.get('length') == 'long': changes['long'] = '+'
        if d.get('palatalized') == 'yes': changes.update(PALATAL)
        if d.get('syllabic') == 'yes': changes['syllabic'] = '+'
        return features.override(changes) if changes else features
    features = vowel_features(d['height'], d['backness'],
        d['rounding'] == 'rounded', d.get('length') == 'long',
        d.get('tense') == 'tense', d.get('nasality') == 'nasal')
    changes = {}
    if d.get('syllabic') == 'no': changes['syllabic'] = '-'
    if not d.get('tense'): changes['tense'] = '0'
    return features.override(changes) if changes else features


class IPALibrary:
    '''All library phones, keyed by IPA label.'''

    def __init__(self, phones):
        self._phones = {}
        for phone in phones:
            if phone.ipa in self._phones:
                raise ValueError(f'duplicate library phone {phone.ipa!r}')
            if not phone.is_library_phone:
                raise ValueError(f'{phone!r} is not a library phone')
            self._phones[phone.ipa] = phone
        self._check_components()

    @classmethod
    def load(cls, path=PATH):
        '''Return the library read from a phones TSV file.'''
        with Path(path).open(encoding='utf-8') as handle:
            rows = list(csv.DictReader(handle, delimiter='\t'))
        return cls(phone_from_row(row) for row in rows)

    def __getitem__(self, ipa):
        return self._phones[unicodedata.normalize('NFC', ipa)]

    def __contains__(self, ipa):
        return unicodedata.normalize('NFC', ipa) in self._phones

    def __iter__(self):
        return iter(self._phones.values())

    def __len__(self):
        return len(self._phones)

    def __repr__(self):
        return f'IPALibrary({len(self)} phones)'

    def labels(self):
        return tuple(self._phones)

    def category(self, category):
        '''Return the phones of one category.'''
        return tuple(p for p in self if p.category == category)

    def _check_components(self):
        for phone in self:
            parts = phone.descriptors.get('components', '').split()
            missing = [part for part in parts if part not in self._phones]
            if missing:
                m = f'{phone.ipa!r}: components {missing} not in the library'
                raise ValueError(m)


def phone_from_row(row):
    '''Return a library Phone from one phones.tsv row.'''
    ipa = row['ipa']
    if unicodedata.normalize('NFC', ipa) != ipa:
        raise ValueError(f'{ipa!r} is not NFC')
    category = row['category']
    descriptors = {key: row[key] for key in DESCRIPTORS if row.get(key)}
    for key, value in descriptors.items():
        if key in ALLOWED and value not in ALLOWED[key]:
            raise ValueError(f'{ipa!r}: {key} {value!r} not in {ALLOWED[key]}')
    if category == 'diphthong' and not descriptors.get('components'):
        raise ValueError(f'{ipa!r}: a diphthong needs components')
    return Phone(ipa, category, descriptors, derive_features(category,
        descriptors))


@lru_cache(maxsize=None)
def ipa_library():
    '''Return the package's IPALibrary (loaded once).'''
    return IPALibrary.load()
