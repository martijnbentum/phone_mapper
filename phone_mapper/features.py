'''Distinctive features: the feature definitions and a phone's values.

A Feature is the definition of one binary feature, shared by all phones.
FEATURES holds the full ordered set (Hayes 2009, 27 features: the 25 first
ported from phraser, then tap and trill from Hayes's chart, appended so
that positions 0-24 keep their meaning); FEATURE_ORDER is the fixed
positional order of feature vectors.

Features holds the values of all features for one phone: '+', '-' or '0'
(not applicable, or left unspecified). Features objects are immutable;
unspecify() and override() return changed copies.

The values are derived from a phone's articulatory descriptors by the
rules in consonant_features() and vowel_features(), ported from phraser's
build_ipa_features.py (checked there against panphon: 620/630 shared cells
agree; the rest are deliberate conventions).
'''
from dataclasses import dataclass

VALUES = ('+', '-', '0')
_NUMBERS = {'+': 1, '-': -1, '0': 0}


@dataclass(frozen=True)
class Feature:
    '''The definition of one distinctive feature.'''
    name: str
    group: str
    description: str


FEATURES = {feature.name: feature for feature in (
    Feature('syllabic', 'major class', 'forms a syllable peak'),
    Feature('long', 'length', 'long duration'),
    Feature('consonantal', 'major class', 'constriction in the oral tract'),
    Feature('sonorant', 'major class', 'no build-up of air pressure'),
    Feature('continuant', 'manner', 'air keeps flowing through the mouth'),
    Feature('delayed_release', 'manner', 'release into a fricative'),
    Feature('approximant', 'major class', 'no turbulence'),
    Feature('nasal', 'manner', 'lowered velum'),
    Feature('voice', 'laryngeal', 'vocal folds vibrate'),
    Feature('spread_glottis', 'laryngeal', 'aspiration, breathy'),
    Feature('constricted_glottis', 'laryngeal', 'glottal closure'),
    Feature('labial', 'place: labial', 'lips involved'),
    Feature('round', 'place: labial', 'lips rounded'),
    Feature('labiodental', 'place: labial', 'lower lip to upper teeth'),
    Feature('coronal', 'place: coronal', 'tongue tip or blade'),
    Feature('anterior', 'place: coronal', 'at or in front of the ridge'),
    Feature('distributed', 'place: coronal', 'long constriction (laminal)'),
    Feature('strident', 'manner', 'noisy fricative'),
    Feature('lateral', 'manner', 'air past the side of the tongue'),
    Feature('dorsal', 'place: dorsal', 'tongue body'),
    Feature('high', 'place: dorsal', 'tongue body raised'),
    Feature('low', 'place: dorsal', 'tongue body lowered'),
    Feature('front', 'place: dorsal', 'tongue body fronted'),
    Feature('back', 'place: dorsal', 'tongue body retracted'),
    Feature('tense', 'place: dorsal', 'tense (peripheral) vowel'),
    Feature('tap', 'manner', 'one brief closure (tap, flap)'),
    Feature('trill', 'manner', 'repeated closures (trill)'),
)}
FEATURE_ORDER = tuple(FEATURES)


class Features:
    '''The values of all features for one phone (immutable).'''

    def __init__(self, values):
        values = dict(values)
        unknown = set(values) - set(FEATURES)
        if unknown: raise ValueError(f'unknown features: {sorted(unknown)}')
        missing = set(FEATURES) - set(values)
        if missing: raise ValueError(f'missing features: {sorted(missing)}')
        bad = {k: v for k, v in values.items() if v not in VALUES}
        if bad: raise ValueError(f'values must be + - 0: {bad}')
        self._values = {name: values[name] for name in FEATURE_ORDER}

    def __getitem__(self, name):
        return self._values[name]

    def __iter__(self):
        return iter(FEATURE_ORDER)

    def __len__(self):
        return len(FEATURE_ORDER)

    def items(self):
        return self._values.items()

    def __eq__(self, other):
        if not isinstance(other, Features): return NotImplemented
        return self._values == other._values

    def __hash__(self):
        return hash(self.string())

    def __repr__(self):
        return f'Features({self.string()!r})'

    def string(self):
        '''Return the values as one string in FEATURE_ORDER, e.g. "+--+..."'''
        return ''.join(self._values.values())

    def vector(self):
        '''Return the values as numbers (+ 1, - -1, 0 0) in FEATURE_ORDER.'''
        return [_NUMBERS[value] for value in self._values.values()]

    def differs(self, other):
        '''Return the names of the features whose values differ.'''
        return tuple(name for name in FEATURE_ORDER
            if self[name] != other[name])

    def matches(self, other, ignore=()):
        '''True if both agree on every feature, where '0' on either side
        matches anything and features in ignore are skipped.'''
        for name in FEATURE_ORDER:
            if name in ignore: continue
            a, b = self[name], other[name]
            if a != b and '0' not in (a, b): return False
        return True

    def distance(self, other):
        '''Return a simple distance: 1 per +/- disagreement, 0.5 when one
        side is 0 and the other is not.'''
        total = 0.0
        for name in FEATURE_ORDER:
            a, b = self[name], other[name]
            if a == b: continue
            total += 0.5 if '0' in (a, b) else 1.0
        return total

    def unspecify(self, names):
        '''Return a copy with the named features set to 0.'''
        return self.override({name: '0' for name in names})

    def override(self, changes):
        '''Return a copy with the given feature values changed.'''
        values = dict(self._values)
        unknown = set(changes) - set(FEATURES)
        if unknown: raise ValueError(f'unknown features: {sorted(unknown)}')
        values.update(changes)
        return Features(values)


# descriptor values (the articulatory descriptions features derive from)
PLACES = ('bilabial', 'labiodental', 'dental', 'alveolar', 'postalveolar',
    'retroflex', 'alveolo-palatal', 'palatal', 'labial-palatal',
    'labial-velar', 'velar', 'uvular', 'glottal')
MANNERS = ('plosive', 'affricate', 'fricative', 'nasal', 'tap', 'trill',
    'approximant', 'lateral-approximant')
HEIGHTS = ('close', 'near-close', 'close-mid', 'mid', 'open-mid',
    'near-open', 'open')
BACKNESSES = ('front', 'central', 'back')
DESCRIPTOR_VALUES = {
    'place': PLACES,
    'manner': MANNERS,
    'voicing': ('voiced', 'voiceless'),
    'height': HEIGHTS,
    'backness': BACKNESSES,
    'rounding': ('rounded', 'unrounded'),
}
# the descriptor a feature follows from: a cover that leaves the feature
# open leaves the descriptor open too (docs/design.md, Covers)
COVERED_DESCRIPTOR = {
    'consonant': {
        'labial': 'place', 'round': 'place', 'labiodental': 'place',
        'coronal': 'place', 'anterior': 'place', 'distributed': 'place',
        'dorsal': 'place', 'high': 'place', 'low': 'place',
        'front': 'place', 'back': 'place',
        'continuant': 'manner', 'delayed_release': 'manner',
        'approximant': 'manner', 'lateral': 'manner', 'tap': 'manner',
        'trill': 'manner',
        'voice': 'voicing'},
    'vowel': {
        'high': 'height', 'low': 'height',
        'front': 'backness', 'back': 'backness',
        'labial': 'rounding', 'round': 'rounding'},
}
PALATAL = {'dorsal': '+', 'high': '+', 'low': '-', 'front': '+', 'back': '-'}

# approximants at these places are glides (consonantal -): j w ɥ, ʋ
# (as PanPhon) and ɹ (no radical obstruction, Chomsky & Halle 1968: 302;
# Hayes's chart and PanPhon agree)
GLIDE_PLACES = ('palatal', 'labial-velar', 'labial-palatal', 'labiodental',
    'alveolar')
LABIAL_PLACES = ('bilabial', 'labiodental', 'labial-velar', 'labial-palatal')
CORONAL_PLACES = ('dental', 'alveolar', 'postalveolar', 'retroflex',
    'alveolo-palatal')
DORSAL_PLACES = ('velar', 'uvular', 'palatal', 'labial-velar',
    'labial-palatal', 'alveolo-palatal')
# tap continuant + (as Hayes's chart and PanPhon; see
# docs/design.md, Conventions and open points: tap)
CONTINUANT = {'plosive': '-', 'nasal': '-', 'affricate': '-', 'tap': '+',
    'trill': '+', 'fricative': '+', 'approximant': '+',
    'lateral-approximant': '+'}


def consonant_features(place, manner, voiced):
    '''Return Features for a consonant from place, manner and voicing.'''
    f = {name: '-' for name in FEATURE_ORDER}
    f['tense'] = '0'
    glide = manner == 'approximant' and place in GLIDE_PLACES
    # a fricative at a double glide place is a voiceless glide with
    # friction (ʍ): consonantal -, spread glottis + (Hayes's chart)
    glide_fricative = manner == 'fricative' and place in ('labial-velar',
        'labial-palatal')
    glide = glide or glide_fricative
    laryngeal = place == 'glottal'
    f['consonantal'] = '-' if glide or laryngeal else '+'
    obstruent = manner in ('plosive', 'fricative', 'affricate')
    f['sonorant'] = '-' if obstruent else '+'
    f['continuant'] = CONTINUANT[manner]
    if manner == 'affricate': f['delayed_release'] = '+'
    elif manner != 'plosive': f['delayed_release'] = '0'
    if manner in ('approximant', 'lateral-approximant'): f['approximant'] = '+'
    if manner == 'nasal': f['nasal'] = '+'
    if voiced: f['voice'] = '+'
    if (laryngeal and manner == 'fricative') or glide_fricative:
        f['spread_glottis'] = '+'
    if laryngeal and manner == 'plosive': f['constricted_glottis'] = '+'
    labial = place in LABIAL_PLACES
    if labial: f['labial'] = '+'
    if place in ('labial-velar', 'labial-palatal'): f['round'] = '+'
    if place == 'labiodental': f['labiodental'] = '+'
    elif not labial: f['labiodental'] = '0'
    if place in CORONAL_PLACES:
        f['coronal'] = '+'
        f['anterior'] = '+' if place in ('dental', 'alveolar') else '-'
        distributed = place in ('dental', 'postalveolar', 'alveolo-palatal')
        f['distributed'] = '+' if distributed else '-'
    else:
        f['anterior'] = f['distributed'] = '0'
    strident_place = place in ('labiodental', 'alveolar', 'postalveolar',
        'alveolo-palatal')
    if manner in ('fricative', 'affricate') and strident_place:
        f['strident'] = '+'
    if manner == 'lateral-approximant': f['lateral'] = '+'
    # tap and trill as Hayes's chart: + for the manner, - for all others
    if manner == 'tap': f['tap'] = '+'
    if manner == 'trill': f['trill'] = '+'
    if place in DORSAL_PLACES:
        f['dorsal'] = '+'
        high = place in ('velar', 'palatal', 'labial-velar', 'labial-palatal',
            'alveolo-palatal')
        f['high'] = '+' if high else '-'
        front = place in ('palatal', 'labial-palatal', 'alveolo-palatal')
        f['front'] = '+' if front else '-'
        back = place in ('velar', 'uvular', 'labial-velar')
        f['back'] = '+' if back else '-'
    else:
        f['high'] = f['low'] = f['front'] = f['back'] = '0'
    return Features(f)


def vowel_features(height, backness, rounded, long, tense, nasal):
    '''Return Features for a vowel from its descriptors.'''
    f = {name: '-' for name in FEATURE_ORDER}
    for name in ('syllabic', 'sonorant', 'continuant', 'approximant',
            'voice', 'dorsal'):
        f[name] = '+'
    f['delayed_release'] = f['anterior'] = f['distributed'] = '0'
    if long: f['long'] = '+'
    if nasal: f['nasal'] = '+'
    if rounded: f['labial'] = f['round'] = '+'
    if height in ('close', 'near-close'): f['high'] = '+'
    if height in ('open', 'near-open'): f['low'] = '+'
    if backness == 'front': f['front'] = '+'
    if backness == 'back': f['back'] = '+'
    if tense: f['tense'] = '+'
    return Features(f)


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
        if d.get('nasality') == 'nasal': changes['nasal'] = '+'
        if d.get('aspirated') == 'yes': changes['spread_glottis'] = '+'
        return features.override(changes) if changes else features
    features = vowel_features(d['height'], d['backness'],
        d['rounding'] == 'rounded', d.get('length') == 'long',
        False, d.get('nasality') == 'nasal')
    changes = {'tense': '0'}  # set by the language
    if d.get('syllabic') == 'no': changes['syllabic'] = '-'
    return features.override(changes)
