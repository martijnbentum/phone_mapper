'''Language: a language's phones and alphabets.

Loaded from phone_mapper/data/languages/<id>/:

    phones.tsv              ipa, status, tense, unspecified, note
                            (status: core, marginal, undescribed or empty
                            = not yet reviewed; tense: tense, lax or
                            empty; unspecified: feature names, comma
                            separated)
    feature_adaptations.tsv ipa, feature, value, source, reason; one row
                            per feature the language uses differently
                            from the library symbol (optional file)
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
from .phone import Adaptation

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
        if not (Path(directory) / id / 'phones.tsv').exists():
            known = sorted(p.name for p in Path(directory).iterdir()
                if (p / 'phones.tsv').exists())
            raise ValueError(f'{id!r} is not a 0.2 language yet (0.2 has '
                f'{", ".join(known)}); use the 0.1 tables for it')
        directory = Path(directory) / id
        adaptations = {}
        path = directory / 'feature_adaptations.tsv'
        for row in _read(path) if path.exists() else []:
            ipa = unicodedata.normalize('NFC', row['ipa'])
            adaptations.setdefault(ipa, []).append(Adaptation(row['feature'],
                row['value'], row['source'], row['reason']))
        phones = {}
        for row in _read(directory / 'phones.tsv'):
            ipa = row['ipa']
            if ipa in phones: raise ValueError(f'{id}: duplicate {ipa!r}')
            phones[ipa] = library.phone(ipa).in_language(id,
                unspecified=_split(row.get('unspecified')),
                adaptations=adaptations.pop(ipa, ()),
                note=row.get('note') or '',
                tense=row.get('tense') or '',
                status=row.get('status') or '')
        if adaptations:
            raise ValueError(f'{id}: adaptations for unknown phones '
                f'{sorted(adaptations)}')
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
            for phone in m.phones:
                if self.phones.get(phone.ipa) is not phone:
                    e = f'{alphabet!r} {m.label!r}: {phone!r} is not a '
                    raise ValueError(e + f'phone of {self.id}')
        self.alphabets[alphabet.name] = alphabet


def _mapping(id, alphabet, row, phones):
    ipas = unicodedata.normalize('NFC', row['ipa']).split()
    for ipa in ipas:
        if ipa not in phones:
            m = f'{id}.{alphabet} {row["label"]!r}: '
            raise ValueError(m + f'{ipa!r} is not a phone of the language')
    phone = tuple(phones[ipa] for ipa in ipas)
    if len(phone) == 1: phone = phone[0]
    return Mapping(alphabet, row['label'], phone,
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


@lru_cache(maxsize=None)
def language(id):
    '''Return the package's Language for an id (loaded once).'''
    return Language.load(id)
