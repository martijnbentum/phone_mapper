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
    examples.tsv            word, ipa, phones, source, note; ipa is the
                            word's transcription (phones separated by
                            spaces), phones the phone(s) it illustrates;
                            the first word for a phone is its main example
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
    nld.example('ɦ')                -> Example('had', '[ɦ] ɑ t')
    nld.example('ɦ').in_alphabet('webmaus_sampa')  -> 'h A t'
    nld.example_table()             -> {ipa: word}, one main word per phone
'''
import csv
import unicodedata
from functools import lru_cache
from pathlib import Path

from .library import ipa_library
from .mapping import Alphabet, Mapping
from .phone import Adaptation
from .relation import normalise as _normalise, read_relations

DIRECTORY = Path(__file__).parent / 'data' / 'languages'


class Example:
    '''An example word: its transcription in the language's phones, the
    phones it illustrates, and where it comes from.'''

    def __init__(self, language, word, phones, illustrates, source,
            note='', target=None):
        self.language = language
        self.word = word
        self.phones = tuple(phones)
        self.illustrates = tuple(illustrates)
        self.source = source
        self.note = note
        self.target = target  # the phone it was looked up for, if any

    def for_phone(self, ipa):
        '''Return this example with ipa as its target (shown in [ ]).'''
        return Example(self.language, self.word, self.phones,
            self.illustrates, self.source, self.note, ipa)

    def marked(self, target=None):
        '''Return the transcription with the target phone in [ ] (default:
        the target it was looked up for, else the phones it illustrates):
        'had' -> '[ɦ] ɑ t'.'''
        if target is None: target = self.target
        shown = (target,) if target else self.illustrates
        return ' '.join(f'[{p.ipa}]' if p.ipa in shown else p.ipa
            for p in self.phones)

    @property
    def ipa(self):
        return ' '.join(p.ipa for p in self.phones)

    def in_alphabet(self, name):
        '''Return the transcription in one alphabet (main labels, spaces
        between phones); KeyError if a phone has no label there.'''
        alphabet = self.language.alphabets[name]
        return ' '.join(alphabet.from_ipa(p.ipa) for p in self.phones)

    def __repr__(self):
        return f'Example({self.word!r}, {self.marked()!r})'


class ExampleTable(dict):
    '''{ipa: word}, the main example word per phone, that prints as a
    table: phone, word, transcription with the phone in [ ].'''

    def __init__(self, examples):
        super().__init__((ipa, e.word) for ipa, e in examples.items())
        self.examples = examples

    def __repr__(self):
        if not self: return 'ExampleTable({})'
        width = max(map(_width, list(self) + ['phone'])) + 2
        wordw = max(_width(e.word) for e in self.examples.values()) + 2
        lines = [_pad('phone', width) + _pad('word', wordw) + 'transcription']
        for ipa, e in self.examples.items():
            lines.append(_pad(ipa, width) + _pad(e.word, wordw) + e.marked())
        return '\n'.join(lines)

    __str__ = __repr__


def _width(text):
    '''Screen width: combining marks (tie bar, tilde) take no space.'''
    return sum(1 for c in text if not unicodedata.combining(c))


def _pad(text, width):
    return text + ' ' * (width - _width(text))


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
        self.relations = {}
        self._examples = []
        for phone in self.phones.values():
            if phone.language != id:
                raise ValueError(f'{phone!r} is not a phone of {id}')
        for alphabet in alphabets:
            self._add(alphabet)

    @classmethod
    def load(cls, id, library=None, directory=DIRECTORY, relations=True):
        '''Return the language read from its directory (relations=False
        skips the relation files: used to check cross-variety targets).'''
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
        language = cls(id, phones, alphabets)
        if relations:
            language.relations = read_relations(directory,
                language._check_phones)
        path = directory / 'examples.tsv'
        for row in _read(path) if path.exists() else []:
            language.add_example(row['word'], row['ipa'], row['phones'],
                row['source'], row.get('note') or '')
        return language

    # sources and relations (docs/design.md, Relations)

    def source_phones(self, source):
        '''Return the set of phones the alphabets of one source use
        (celex: celex_disc and celex_clx); 'eng-GB.celex' names a source
        of another variety.'''
        if '.' in source:
            other, name = source.split('.', 1)
            return _plain(other).source_phones(name)
        found = set()
        for name, alphabet in self.alphabets.items():
            if name.split('_')[0] != source: continue
            for m in alphabet.mappings.values():
                found |= {p.ipa for p in m.phones}
        if not found: raise ValueError(f'{self.id} has no source {source!r}')
        return found

    def _check_phones(self, source, phones, where):
        known = self.source_phones(source)
        for ipa in phones:
            if ipa not in known:
                raise ValueError(f'{where}: {ipa!r} is not a phone of '
                    f'{self.id} {source}')

    def normalise(self, phones, source, target):
        '''Rewrite phones of one source into the phone set of another with
        the unconditional relations (stage 1); returns a Normalised with
        .phones, .unmapped and .applied.'''
        rows = self.relations.get((source, target), [])
        non_speech = {ipa for ipa, p in self.phones.items()
            if p.category == 'non-speech'}
        return _normalise(phones, rows, self.source_phones(target), non_speech)

    def role(self, ipa):
        '''Derived role of a phone: cover (features left unspecified),
        marker (library exception with optional yes), allophone (output of
        a split relation), phoneme otherwise (docs/design.md, Roles; may need
        revision).'''
        phone = self.phones[unicodedata.normalize('NFC', ipa)]
        if phone.category == 'non-speech': return 'non-speech'
        if phone.refinements.get('unspecified'): return 'cover'
        if phone.base.descriptors.get('optional') == 'yes': return 'marker'
        for rows in self.relations.values():
            for r in rows:
                if r.kind == 'split' and phone.ipa in r.to_phones:
                    return 'allophone'
        return 'phoneme'

    def add_example(self, word, ipa, illustrates, source, note=''):
        '''Add an example word; ipa and illustrates are IPA labels
        separated by spaces, all phones of this language.'''
        where = f'{self.id} example {word!r}'
        labels = unicodedata.normalize('NFC', ipa).split()
        shown = unicodedata.normalize('NFC', illustrates).split()
        for label in labels:
            if label not in self.phones:
                raise ValueError(f'{where}: {label!r} is not a phone')
        if not shown or not set(shown) <= set(labels):
            raise ValueError(f'{where}: illustrates {shown}, not all in '
                f'{labels}')
        if not source: raise ValueError(f'{where}: no source')
        self._examples.append(Example(self, word,
            [self.phones[label] for label in labels], shown, source, note))

    def examples(self, ipa=None):
        '''Return the example words, or those that illustrate one phone.'''
        if ipa is None: return tuple(self._examples)
        ipa = unicodedata.normalize('NFC', ipa)
        return tuple(e.for_phone(ipa) for e in self._examples
            if ipa in e.illustrates)

    def example(self, ipa):
        '''Return the main (first) example word for a phone.'''
        found = self.examples(ipa)
        if not found: raise KeyError(f'{self.id} has no example for {ipa!r}')
        return found[0]

    def example_table(self):
        '''Return {ipa: word}, the main example word per phone, in the
        order of the examples file; prints as a table.'''
        main = {}
        for e in self._examples:
            for ipa in e.illustrates: main.setdefault(ipa, e.for_phone(ipa))
        return ExampleTable(main)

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
def _plain(id):
    '''A language without its relations (phone sets of another variety).'''
    return Language.load(id, relations=False)


@lru_cache(maxsize=None)
def language(id):
    '''Return the package's Language for an id (loaded once).'''
    return Language.load(id)
