'''Language: a language's phones and alphabets.

Loaded from phone_mapper/data/languages/<id>/:

    phones.tsv              ipa, attested, tense, unspecified, override,
                            note (tense: tense, lax or empty; unspecified:
                            feature names, comma separated; override:
                            feature=value, comma separated)
    mappings/<alphabet>.tsv label, ipa, kind, variant_of, source_ipa,
                            reason; one file per alphabet, named
                            <source>_<notation>; every label of the
                            source listed (identity rows too)

The language's phones are library phones (phone_mapper.library) with the
language's refinements. Each alphabet is an attribute of the language:

    nld = language('nld')
    nld.celex_disc.to_ipa('K')      -> 'ɛi'
    nld.celex_disc.from_ipa('ɛi')   -> 'K'
    nld.celex_disc.table()          -> {label: ipa}
'''
import csv
import unicodedata
from functools import lru_cache
from pathlib import Path

from .library import ipa_library
from .mapping import Alphabet, Mapping

DIRECTORY = Path(__file__).parent / 'data' / 'languages'


class Language:
    '''One language (or variety): its phones and alphabets.
    id              e.g. 'nld', 'eng-GB'
    phones          {ipa: language Phone}
    alphabets       {name: Alphabet}; each also an attribute (nld.celex_disc)
    '''

    def __init__(self, id, phones, alphabets=()):
        self.id = id
        self.phones = dict(phones)
        self.alphabets = {}
        for phone in self.phones.values():
            if phone.language != id:
                raise ValueError(f'{phone!r} is not a phone of {id}')
        for alphabet in alphabets:
            self._add(alphabet)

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
        alphabets = []
        for path in sorted((directory / 'mappings').glob('*.tsv')):
            mappings = [_mapping(id, path.stem, row, phones)
                for row in _read(path)]
            alphabets.append(Alphabet(path.stem, id, mappings))
        return cls(id, phones, alphabets)

    def __getattr__(self, name):
        alphabets = self.__dict__.get('alphabets', {})
        if name in alphabets: return alphabets[name]
        raise AttributeError(f'{self.__dict__.get("id")!r} has no '
            f'alphabet or attribute {name!r}')

    def __repr__(self):
        return f'Language({self.id!r}, {len(self.phones)} phones, '\
            f'alphabets {sorted(self.alphabets)})'

    def _add(self, alphabet):
        if alphabet.language != self.id:
            raise ValueError(f'{alphabet!r} is not an alphabet of {self.id}')
        if not alphabet.name.isidentifier() or hasattr(Language,
                alphabet.name):
            raise ValueError(f'{alphabet.name!r} cannot be an attribute')
        for m in alphabet.mappings.values():
            if self.phones.get(m.phone.ipa) is not m.phone:
                e = f'{alphabet!r} {m.label!r}: {m.phone!r} is not a phone'
                raise ValueError(e + f' of {self.id}')
        self.alphabets[alphabet.name] = alphabet


def _mapping(id, alphabet, row, phones):
    ipa = unicodedata.normalize('NFC', row['ipa'])
    if ipa not in phones:
        m = f'{id}.{alphabet} {row["label"]!r}: '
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
