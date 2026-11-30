'''IPALibrary: every phone the reviewed languages use, language-neutral.

The library is built from parts, read from phone_mapper/data/library/:

    consonants.tsv      base consonants: place, manner, voicing
    vowels.tsv          base vowels: height, backness, rounding
    diacritics.tsv      marks that change one descriptor (ː long,
                        combining tilde nasal); applies_to says whether a
                        mark goes on consonants, vowels or any base
    non_speech.tsv      labels that are not sounds (MAUS pauses)
    exceptions.tsv      labels that do not follow from parts: a base
                        sound with one descriptor set (ʳ = ɹ, optional)

A label is split into segments: a base (an affricate with tie bar is one
base) followed by its diacritics. One segment gives a consonant or vowel
phone: the base's descriptors changed by its diacritics. Two or more
vowel segments give a diphthong, whose features come from its first part
(as in phraser). Anything else is not a library phone.

The library knows no languages: language-specific facts (tense,
covers, notes) belong to a language subset (phone_mapper.language). Only
rows reviewed here go into the tables. Tenseness is how a language groups
its vowels, not something the IPA label says: library vowels have tense 0
and each language sets it (phone_mapper.language).
'''
import csv
import unicodedata
from functools import lru_cache
from pathlib import Path

from .features import consonant_features, vowel_features
from .phone import Phone

DIRECTORY = Path(__file__).parent / 'data' / 'library'
CONSONANT_DESCRIPTORS = ('place', 'manner', 'voicing')
VOWEL_DESCRIPTORS = ('height', 'backness', 'rounding')
ALLOWED = {
    'voicing': ('voiced', 'voiceless'),
    'height': ('close', 'near-close', 'close-mid', 'mid', 'open-mid',
        'near-open', 'open'),
    'backness': ('front', 'central', 'back'),
    'rounding': ('rounded', 'unrounded'),
    'length': ('long', 'short'),
    'nasality': ('nasal', 'oral'),
    'palatalized': ('yes', 'no'),
    'syllabic': ('yes', 'no'),
    'rhotic': ('yes', 'no'),
    'optional': ('yes', 'no'),
    'aspirated': ('yes', 'no'),
}
APPLIES_TO = ('consonant', 'vowel', 'any')
TIE_BAR = '͡'
# letters that are a base plus a mark but have no Unicode decomposition:
# read as their parts (design_0.2.md: ɚ is ə + rhotacized ˞)
COMPOSED = {'ɚ': 'ə˞', 'ɝ': 'ɜ˞'}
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
        if d.get('nasality') == 'nasal': changes['nasal'] = '+'
        if d.get('aspirated') == 'yes': changes['spread_glottis'] = '+'
        return features.override(changes) if changes else features
    features = vowel_features(d['height'], d['backness'],
        d['rounding'] == 'rounded', d.get('length') == 'long',
        False, d.get('nasality') == 'nasal')
    changes = {'tense': '0'}  # set by the language
    if d.get('syllabic') == 'no': changes['syllabic'] = '-'
    return features.override(changes)


def nfc(text):
    return unicodedata.normalize('NFC', text)


class IPALibrary:
    '''Library phones, built on request from base sounds and diacritics.
    consonants      {ipa: {place, manner, voicing}}
    vowels          {ipa: {height, backness, rounding}}
    diacritics      {mark: {name, applies_to, descriptor, value}}
    non_speech      labels that are not sounds
    exceptions      {ipa: {base, descriptor, value}}
    '''

    def __init__(self, consonants, vowels, diacritics, non_speech=(),
            exceptions=None):
        self.consonants = {nfc(k): dict(v) for k, v in consonants.items()}
        self.vowels = {nfc(k): dict(v) for k, v in vowels.items()}
        self.diacritics = {k: dict(v) for k, v in diacritics.items()}
        self.non_speech = tuple(nfc(label) for label in non_speech)
        self.exceptions = {nfc(k): dict(v)
            for k, v in (exceptions or {}).items()}
        self._check()
        self._phones = {}

    @classmethod
    def load(cls, directory=DIRECTORY):
        '''Return the library read from its four TSV files.'''
        directory = Path(directory)
        consonants = _rows_by(directory / 'consonants.tsv', 'ipa',
            CONSONANT_DESCRIPTORS)
        vowels = _rows_by(directory / 'vowels.tsv', 'ipa', VOWEL_DESCRIPTORS)
        diacritics = _rows_by(directory / 'diacritics.tsv', 'mark',
            ('name', 'applies_to', 'descriptor', 'value'))
        non_speech = _rows_by(directory / 'non_speech.tsv', 'ipa', ())
        path = directory / 'exceptions.tsv'
        exceptions = _rows_by(path, 'ipa', ('base', 'descriptor', 'value'))\
            if path.exists() else {}
        return cls(consonants, vowels, diacritics, non_speech, exceptions)

    def __getitem__(self, label):
        return self.phone(label)

    def __contains__(self, label):
        try: self.phone(label)
        except ValueError: return False
        return True

    def __repr__(self):
        n = len(self.consonants) + len(self.vowels)
        return f'IPALibrary({n} base sounds, {len(self.diacritics)} '\
            'diacritics)'

    def bases(self):
        '''Return the base sounds (consonants, then vowels).'''
        return tuple(self.consonants) + tuple(self.vowels)

    def phone(self, label):
        '''Return the library Phone for an IPA label (any normalisation).
        Raises ValueError when the label does not follow from the parts.
        '''
        label = nfc(label)
        if label not in self._phones:
            self._phones[label] = self._build(label)
        return self._phones[label]

    def segments(self, label):
        '''Return [(base, marks)] for a label; marks in NFD order.'''
        text = unicodedata.normalize('NFD', label)
        text = ''.join(COMPOSED.get(c, c) for c in text)
        result, i = [], 0
        while i < len(text):
            base = text[i]
            i += 1
            if i < len(text) and text[i] == TIE_BAR:
                base += text[i:i + 2]
                i += 2
            marks = ''
            while i < len(text) and self._is_mark(text[i]):
                marks += text[i]
                i += 1
            # a base that is one precomposed letter (ç = c + U+0327 in
            # NFD) keeps its own mark
            for k in range(len(marks), 0, -1):
                if nfc(base + marks[:k]) in self.bases():
                    base, marks = base + marks[:k], marks[k:]
                    break
            result.append((nfc(base), marks))
        return result

    def _is_mark(self, char):
        return char in self.diacritics or unicodedata.combining(char)

    def _build(self, label):
        if label in self.non_speech:
            return Phone(label, 'non-speech')
        if label in self.exceptions:
            row = self.exceptions[label]
            category, descriptors = self._segment(label, nfc(row['base']), '')
            if row['descriptor'] not in ALLOWED or \
                    row['value'] not in ALLOWED[row['descriptor']]:
                raise ValueError(f'{label!r}: bad exception descriptor')
            descriptors[row['descriptor']] = row['value']
            return Phone(label, category, descriptors,
                derive_features(category, descriptors))
        segments = self.segments(label)
        parts = [self._segment(label, base, marks)
            for base, marks in segments]
        if len(parts) == 1:
            category, descriptors = parts[0]
            return Phone(label, category, descriptors,
                derive_features(category, descriptors))
        if any(category != 'vowel' for category, _ in parts):
            m = f'{label!r}: a sequence that is not a diphthong'
            raise ValueError(m)
        descriptors = dict(parts[0][1])
        descriptors['components'] = ' '.join(nfc(b + m)
            for b, m in segments)
        return Phone(label, 'diphthong', descriptors,
            derive_features('diphthong', descriptors))

    def _segment(self, label, base, marks):
        '''Return (category, descriptors) for one base plus its marks.'''
        if base in self.consonants:
            category, row = 'consonant', self.consonants[base]
        elif base in self.vowels:
            category, row = 'vowel', self.vowels[base]
        else:
            raise ValueError(f'{label!r}: no base sound {base!r}')
        descriptors = {k: v for k, v in row.items() if v}
        descriptors['base'] = base
        descriptors['length'] = 'short'
        if category == 'vowel': descriptors['nasality'] = 'oral'
        for mark in marks:
            if mark not in self.diacritics:
                m = f'{label!r}: unknown diacritic U+{ord(mark):04X}'
                raise ValueError(m)
            diacritic = self.diacritics[mark]
            if diacritic['applies_to'] not in ('any', category):
                m = f'{label!r}: {diacritic["name"]} does not go on a '
                raise ValueError(m + category)
            descriptors[diacritic['descriptor']] = diacritic['value']
        return category, descriptors

    def _check(self):
        for table, names in ((self.consonants, CONSONANT_DESCRIPTORS),
                (self.vowels, VOWEL_DESCRIPTORS)):
            for ipa, row in table.items():
                for name in names:
                    _check_value(ipa, name, row.get(name, ''))
        both = set(self.consonants) & set(self.vowels)
        if both: raise ValueError(f'both consonant and vowel: {both}')
        for mark, row in self.diacritics.items():
            if row['applies_to'] not in APPLIES_TO:
                m = f'diacritic {row["name"]}: applies_to '
                raise ValueError(m + repr(row['applies_to']))
            if row['descriptor'] not in ALLOWED:
                m = f'diacritic {row["name"]}: unknown descriptor '
                raise ValueError(m + repr(row['descriptor']))
            _check_value(mark, row['descriptor'], row['value'])


def _check_value(where, name, value):
    if not value:
        raise ValueError(f'{where!r}: {name} is empty')
    if name in ALLOWED and value not in ALLOWED[name]:
        raise ValueError(f'{where!r}: {name} {value!r} not in {ALLOWED[name]}')


def _rows_by(path, key, columns):
    '''Return {row[key]: {column: value}} from a TSV file.'''
    with Path(path).open(encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle, delimiter='\t'))
    result = {}
    for row in rows:
        name = row[key]
        if name in result: raise ValueError(f'{path.name}: duplicate {name!r}')
        if key == 'ipa' and nfc(name) != name:
            raise ValueError(f'{path.name}: {name!r} is not NFC')
        result[name] = {column: row.get(column) or '' for column in columns}
    return result


@lru_cache(maxsize=None)
def ipa_library():
    '''Return the package's IPALibrary (loaded once).'''
    return IPALibrary.load()
