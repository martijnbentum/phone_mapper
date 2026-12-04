'''Scales: the scalar view of a phone, beside its binary features.

The binary features (phone_mapper.features) give natural classes; they
fold the seven vowel heights into high and low, and give a diphthong the
features of its first part. The scalar view keeps what the descriptors
say: height and backness as ordinal numbers, and one set of values per
diphthong part.

    vowel       height 1-7 (close 1, near-close 2, close-mid 3, mid 4,
                open-mid 5, near-open 6, open 7), backness 1-3 (front 1,
                central 2, back 3), round, long, nasal, rhotic, syllabic
    consonant   place, manner, voicing (named values, not yet ordinal),
                long, nasal, syllabic, aspirated
    diphthong   no values of its own; parts holds the Scales of each part

A value is None when the language leaves it open (a cover, such as Dutch
r: place and manner None). Tense is not a scale: it is each language's
classification and stays in the binary view.
'''
from .features import BACKNESSES, HEIGHTS

HEIGHT = {name: number for number, name in enumerate(HEIGHTS, 1)}
BACKNESS = {name: number for number, name in enumerate(BACKNESSES, 1)}
VOWEL_SCALES = ('height', 'backness', 'round', 'long', 'nasal', 'rhotic',
    'syllabic')
CONSONANT_SCALES = ('place', 'manner', 'voicing', 'long', 'nasal',
    'syllabic', 'aspirated')


class Scales:
    '''The scalar values of one phone (immutable).
    category        vowel, consonant or diphthong
    parts           for a diphthong: the Scales of each part, in order
    '''

    def __init__(self, category, values, parts=()):
        self.category = category
        self._values = dict(values)
        self.parts = tuple(parts)

    def __getitem__(self, name):
        return self._values[name]

    def __iter__(self):
        return iter(self._values)

    def __len__(self):
        return len(self._values)

    def get(self, name, default=None):
        return self._values.get(name, default)

    def items(self):
        return self._values.items()

    def __eq__(self, other):
        if not isinstance(other, Scales): return NotImplemented
        return (self.category, self._values, self.parts) == (
            other.category, other._values, other.parts)

    def __hash__(self):
        return hash((self.category, tuple(self._values.items()), self.parts))

    def __repr__(self):
        if self.parts:
            return f'Scales(diphthong, parts={list(self.parts)})'
        values = ', '.join(f'{k}={v!r}' for k, v in self._values.items())
        return f'Scales({self.category}, {values})'

    def as_dict(self):
        '''Return the values as a plain dict; a diphthong as
        {'parts': [dict per part]}.'''
        if self.parts: return {'parts': [p.as_dict() for p in self.parts]}
        return dict(self._values)

    def differs(self, other):
        '''Return the names of the values that differ; for diphthongs,
        "part i: name" per part (a different number of parts: "parts").'''
        if self.category != other.category: return ('category',)
        if self.parts or other.parts:
            if len(self.parts) != len(other.parts): return ('parts',)
            return tuple(f'part {i}: {name}'
                for i, (a, b) in enumerate(zip(self.parts, other.parts), 1)
                for name in a.differs(b))
        return tuple(name for name in self._values
            if self._values[name] != other._values.get(name))


def derive_scales(category, d, parts=()):
    '''Return Scales from a phone's category and descriptors; parts are
    the part Phones of a diphthong. None for non-speech labels.'''
    if category == 'non-speech': return None
    if category == 'diphthong':
        return Scales('diphthong', {}, tuple(p.scales for p in parts))
    long = d.get('length') == 'long'
    nasal = d.get('nasality') == 'nasal'
    if category == 'vowel':
        rounding = d.get('rounding')
        return Scales('vowel', {
            'height': HEIGHT.get(d.get('height')),
            'backness': BACKNESS.get(d.get('backness')),
            'round': None if rounding is None else rounding == 'rounded',
            'long': long, 'nasal': nasal,
            'rhotic': d.get('rhotic') == 'yes',
            'syllabic': d.get('syllabic') != 'no'})
    return Scales('consonant', {
        'place': d.get('place'), 'manner': d.get('manner'),
        'voicing': d.get('voicing'), 'long': long, 'nasal': nasal,
        'syllabic': d.get('syllabic') == 'yes',
        'aspirated': d.get('aspirated') == 'yes'})
