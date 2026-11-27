'''Phone: one general class for library phones and language phones.

A library phone (language None) is language-neutral: an IPA label, its
category, articulatory descriptors and the features derived from them. A
language phone is made from a library phone with in_language(): it keeps a
reference to the library phone (base) and adds language refinements
(unspecified features, declared overrides, notes). Its features are the
library features with those refinements applied; base.features gives the
textbook IPA features.
'''
from dataclasses import dataclass, field
from types import MappingProxyType

CATEGORIES = ('consonant', 'vowel', 'diphthong', 'non-speech')


def _frozen(mapping):
    return MappingProxyType(dict(mapping or {}))


@dataclass(frozen=True, eq=False)
class Phone:
    '''A phone, named by its IPA label.
    ipa             IPA label (NFC)
    category        consonant, vowel, diphthong or non-speech
    descriptors     articulatory descriptors (place, manner, height, ...)
    features        Features, or None for non-speech labels
    language        None for a library phone, else a language id ('nld')
    base            for a language phone: the library Phone it refines
    refinements     language refinements: attested, tense, unspecified,
                    override, note
    '''
    ipa: str
    category: str
    descriptors: MappingProxyType = field(default_factory=dict)
    features: object = None
    language: str = None
    base: 'Phone' = None
    refinements: MappingProxyType = field(default_factory=dict)

    def __post_init__(self):
        if self.category not in CATEGORIES:
            m = f'{self.ipa!r}: unknown category {self.category!r}'
            raise ValueError(m)
        object.__setattr__(self, 'descriptors', _frozen(self.descriptors))
        object.__setattr__(self, 'refinements', _frozen(self.refinements))
        if self.language is None and self.refinements:
            m = f'{self.ipa!r}: a library phone has no refinements'
            raise ValueError(m)
        if self.language is not None and self.base is None:
            m = f'{self.ipa!r}: make language phones with in_language'
            raise ValueError(m)

    def __repr__(self):
        where = '' if self.language is None else f', language={self.language!r}'
        return f'Phone({self.ipa!r}, {self.category!r}{where})'

    @property
    def is_library_phone(self):
        return self.language is None

    @property
    def syllabic(self):
        '''True if the phone forms a syllable peak (feature syllabic +).'''
        return self.features is not None and self.features['syllabic'] == '+'

    @property
    def attested(self):
        '''False for a language phone the language does not use (a label
        a source alphabet has, e.g. BAS Dutch ãː); True otherwise.'''
        return self.refinements.get('attested', True)

    @property
    def optional(self):
        '''True for a phone that may or may not be pronounced (ʳ).'''
        return self.descriptors.get('optional') == 'yes'

    def in_language(self, language, unspecified=(), override=None, note='',
            attested=True, tense=''):
        '''Return this library phone as used in one language.
        language        language id, e.g. 'nld' or 'eng-GB'
        unspecified     features the language leaves open (set to 0)
        override        {feature: value}, declared changes (last resort)
        note            language remarks
        attested        False for a label the language does not use
        tense           'tense' or 'lax' for a vowel or diphthong: how the
                        language groups it (library vowels have tense 0)
        '''
        if not self.is_library_phone:
            raise ValueError(f'{self!r} is already a language phone')
        features = self.features
        if tense:
            if tense not in ('tense', 'lax'):
                raise ValueError(f'{self.ipa!r}: tense {tense!r}')
            if self.category not in ('vowel', 'diphthong'):
                m = f'{self.ipa!r}: tense is set on vowels and diphthongs'
                raise ValueError(m)
            features = features.override(
                {'tense': '+' if tense == 'tense' else '-'})
        if features is not None and unspecified:
            features = features.unspecify(unspecified)
        if features is not None and override:
            features = features.override(override)
        refinements = {}
        if not attested: refinements['attested'] = False
        if tense: refinements['tense'] = tense
        if unspecified: refinements['unspecified'] = tuple(unspecified)
        if override: refinements['override'] = dict(override)
        if note: refinements['note'] = note
        return Phone(self.ipa, self.category, self.descriptors, features,
            language, self, refinements)
