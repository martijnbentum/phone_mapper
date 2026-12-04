'''Phone: one general class for library phones and language phones.

A library phone (language None) is language-neutral: an IPA label, its
category, articulatory descriptors and the features derived from them. A
language phone is made from a library phone with in_language(): it keeps a
reference to the library phone (base) and adds language refinements
(tense, status, unspecified features, feature adaptations, notes). Its features are the
library features with those refinements applied; base.features gives the
textbook IPA features.

A phone has two views (docs/design.md, Views): features, the binary
features, and scales, the scalar view of its descriptors (height and
backness as numbers, one set of values per diphthong part).
'''
from dataclasses import dataclass, field
from types import MappingProxyType

from .features import (COVERED_DESCRIPTOR, DESCRIPTOR_VALUES, FEATURES,
    VALUES, derive_features)
from .scales import derive_scales

CATEGORIES = ('consonant', 'vowel', 'diphthong', 'non-speech')
STATUSES = ('core', 'marginal', 'undescribed')


@dataclass(frozen=True)
class Adaptation:
    '''How a language uses a symbol differently: one feature value (+ - 0)
    or one descriptor value (manner approximant), with its source and
    reason (languages/<id>/feature_adaptations.tsv). A descriptor
    adaptation changes the descriptors; the features are derived again
    from them.'''
    feature: str
    value: str
    source: str
    reason: str

    def __post_init__(self):
        if self.feature in FEATURES: allowed = VALUES
        elif self.feature in DESCRIPTOR_VALUES:
            allowed = DESCRIPTOR_VALUES[self.feature]
        else:
            m = f'unknown feature or descriptor {self.feature!r}'
            raise ValueError(m)
        if self.value not in allowed:
            raise ValueError(f'{self.feature}: value {self.value!r}')
        if not (self.source and self.reason):
            raise ValueError(f'{self.feature}: source and reason required')

    @property
    def is_descriptor(self):
        '''True if the adaptation changes a descriptor, not a feature.'''
        return self.feature in DESCRIPTOR_VALUES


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
    refinements     language refinements: tense, status, unspecified,
                    adaptations, note
    parts           for a diphthong: the library Phones of its parts
    '''
    ipa: str
    category: str
    descriptors: MappingProxyType = field(default_factory=dict)
    features: object = None
    language: str = None
    base: 'Phone' = None
    refinements: MappingProxyType = field(default_factory=dict)
    parts: tuple = ()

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
    def scales(self):
        '''The scalar view (Scales): height and backness as numbers, one
        set of values per diphthong part; None for non-speech labels.'''
        return derive_scales(self.category, self.descriptors, self.parts)

    def as_dict(self):
        '''Return the phone as plain data (JSON-serialisable): the stored
        fields and both views (docs/design.md, Plain data).'''
        features = self.features
        scales = self.scales
        r = self.refinements
        adaptations = [{'feature': a.feature, 'value': a.value,
            'source': a.source, 'reason': a.reason}
            for a in r.get('adaptations', ())]
        return {
            'ipa': self.ipa,
            'language': self.language,
            'category': self.category,
            'status': self.status,
            'descriptors': dict(self.descriptors),
            'features': None if features is None else dict(features.items()),
            'scales': None if scales is None else scales.as_dict(),
            'parts': [part.ipa for part in self.parts],
            'refinements': {
                'tense': r.get('tense', ''),
                'unspecified': list(r.get('unspecified', ())),
                'adaptations': adaptations,
                'note': r.get('note', ''),
            },
        }

    @property
    def is_library_phone(self):
        return self.language is None

    @property
    def syllabic(self):
        '''True if the phone forms a syllable peak (feature syllabic +).'''
        return self.features is not None and self.features['syllabic'] == '+'

    @property
    def status(self):
        '''core, marginal or undescribed for a language phone; '' when not
        yet reviewed or for a library phone.'''
        return self.refinements.get('status', '')

    @property
    def optional(self):
        '''True for a phone that may or may not be pronounced (ʳ).'''
        return self.descriptors.get('optional') == 'yes'

    def in_language(self, language, unspecified=(), adaptations=(), note='',
            tense='', status=''):
        '''Return this library phone as used in one language.
        language        language id, e.g. 'nld' or 'eng-GB'
        unspecified     features the language leaves open (set to 0)
        adaptations     Adaptation rows: feature values the language uses
                        differently from the symbol, with source and reason
        note            language remarks
        tense           'tense' or 'lax' for a vowel or diphthong: how the
                        language groups it (library vowels have tense 0)
        status          core, marginal or undescribed (empty: not yet
                        reviewed)
        '''
        if not self.is_library_phone:
            raise ValueError(f'{self!r} is already a language phone')
        adaptations = tuple(adaptations)
        names = [a.feature for a in adaptations]
        if len(set(names)) != len(names):
            raise ValueError(f'{self.ipa!r}: a feature adapted twice')
        if adaptations and self.features is None:
            raise ValueError(f'{self.ipa!r}: no features to adapt')
        descriptors = dict(self.descriptors)
        features = self.features
        moved = {a.feature: a.value for a in adaptations if a.is_descriptor}
        for name in moved:
            if name not in descriptors:
                m = f'{self.ipa!r}: a {self.category} has no {name}'
                raise ValueError(m)
        if moved:
            descriptors.update(moved)
            features = derive_features(self.category, descriptors)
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
            covered = COVERED_DESCRIPTOR.get(self.category, {})
            for name in unspecified:
                if name in covered: descriptors[covered[name]] = None
        if status and status not in STATUSES:
            raise ValueError(f'{self.ipa!r}: status {status!r}')
        changes = {a.feature: a.value for a in adaptations
            if not a.is_descriptor}
        if changes: features = features.override(changes)
        refinements = {}
        if tense: refinements['tense'] = tense
        if unspecified: refinements['unspecified'] = tuple(unspecified)
        if status: refinements['status'] = status
        if adaptations: refinements['adaptations'] = adaptations
        if note: refinements['note'] = note
        return Phone(self.ipa, self.category, descriptors, features,
            language, self, refinements, self.parts)
