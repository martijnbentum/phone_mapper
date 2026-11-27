'''Language: a language's phones, alphabets and mappings.

Loaded from phone_mapper/data/languages/<id>/:

    phones.tsv              ipa, attested, tense, unspecified, override,
                            note (tense: tense, lax or empty; unspecified: feature names, comma separated;
                            override: feature=value, comma separated)
    mappings/<alphabet>.tsv label, ipa, kind, variant_of, source_ipa,
                            reason; one file per alphabet, every label of
                            the source listed (identity rows too)

The language's phones are library phones (phone_mapper.library) with the
language's refinements. The dict tables callers use are generated from
the mappings: table() label -> IPA, inverse() IPA -> main label.
'''
import csv
import unicodedata
from functools import lru_cache
from pathlib import Path

from .library import ipa_library
from .mapping import Alphabet, Mapping

DIRECTORY = Path(__file__).parent / 'data' / 'languages'


class Language:
    '''One language (or variety): its phones, alphabets and mappings.
    id              e.g. 'nld', 'eng-GB'
    phones          {ipa: language Phone}
    mappings        {alphabet name: (Mapping, ...)}
    '''

    def __init__(self, id, phones, mappings):
        self.id = id
        self.phones = dict(phones)
        self.mappings = {name: tuple(rows) for name, rows in mappings.items()}
        for phone in self.phones.values():
            if phone.language != id:
                raise ValueError(f'{phone!r} is not a phone of {id}')
        for name, rows in self.mappings.items():
            self._check_alphabet(name, rows)

    @classmethod
    def load(cls, id, library=None, directory=DIRECTORY):
        '''Return the language read from its directory.'''
        library = library or ipa_library()
        directory = Path(directory) / id
        phones = {}
        for row in _read(directory / 'phones.tsv'):
            ipa = row['ipa']
            if ipa in phones: raise ValueError(f'{id}: duplicate {ipa!r}')
            phones[ipa] = library.phone(ipa).in_language(id,
                unspecified=_split(row.get('unspecified')),
                override=_pairs(row.get('override')),
                note=row.get('note') or '',
                tense=row.get('tense') or '',
                attested=_yes_no(row.get('attested') or 'yes'))
        mappings = {}
        for path in sorted((directory / 'mappings').glob('*.tsv')):
            alphabet = Alphabet(path.stem, id)
            mappings[alphabet.name] = [_mapping(alphabet, row, phones)
                for row in _read(path)]
        return cls(id, phones, mappings)

    def __repr__(self):
        return f'Language({self.id!r}, {len(self.phones)} phones, '\
            f'alphabets {sorted(self.mappings)})'

    def alphabets(self):
        return tuple(self.mappings)

    def table(self, alphabet):
        '''Return {label: ipa} for one alphabet.'''
        return {m.label: m.phone.ipa for m in self.mappings[alphabet]}

    def inverse(self, alphabet):
        '''Return {ipa: label} for one alphabet, main labels only.'''
        return {m.phone.ipa: m.label for m in self.mappings[alphabet]
            if m.kind != 'variant'}

    def overrides(self, alphabet):
        '''Return the mappings whose phone differs from the source.'''
        return tuple(m for m in self.mappings[alphabet] if m.is_override)

    def _check_alphabet(self, name, rows):
        labels, main = {}, {}
        for m in rows:
            if m.label in labels:
                raise ValueError(f'{self.id} {name}: duplicate {m.label!r}')
            labels[m.label] = m
            if m.kind == 'variant': continue
            if m.phone.ipa in main:
                m_ = f'{self.id} {name}: {m.label!r} and '
                m_ += f'{main[m.phone.ipa]!r} both map to {m.phone.ipa!r}; '
                raise ValueError(m_ + 'make one a variant')
            main[m.phone.ipa] = m.label
        for m in rows:
            if m.kind != 'variant': continue
            target = labels.get(m.variant_of)
            if target is None or target.kind == 'variant':
                m_ = f'{self.id} {name}: {m.label!r} variant of '
                raise ValueError(m_ + f'{m.variant_of!r}, not a main label')
            if target.phone is not m.phone:
                m_ = f'{self.id} {name}: variant {m.label!r} maps to '
                m_ += f'{m.phone.ipa!r}, its main label to '
                raise ValueError(m_ + repr(target.phone.ipa))


def _mapping(alphabet, row, phones):
    ipa = unicodedata.normalize('NFC', row['ipa'])
    if ipa not in phones:
        m = f'{alphabet.language} {alphabet.name} {row["label"]!r}: '
        raise ValueError(m + f'{ipa!r} is not a phone of the language')
    return Mapping(alphabet, row['label'], phones[ipa],
        kind=row.get('kind') or 'exact',
        variant_of=row.get('variant_of') or '',
        source_ipa=row.get('source_ipa') or '',
        reason=row.get('reason') or '')


def _read(path):
    with Path(path).open(encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def _split(text):
    return tuple(part.strip() for part in (text or '').split(',')
        if part.strip())


def _pairs(text):
    pairs = {}
    for part in _split(text):
        name, _, value = part.partition('=')
        pairs[name.strip()] = value.strip()
    return pairs or None


def _yes_no(text):
    if text not in ('yes', 'no'): raise ValueError(f'not yes/no: {text!r}')
    return text == 'yes'


@lru_cache(maxsize=None)
def language(id):
    '''Return the package's Language for an id (loaded once).'''
    return Language.load(id)
