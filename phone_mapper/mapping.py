'''Alphabet and Mapping: how one alphabet spells a language's phones.

An Alphabet is a transcription system or a source's labelling, for one
language (CELEX DISC for nld). Every source is its own alphabet, also a
source that writes IPA. A Mapping links one label in an alphabet to one
phone of the language:

    exact       the label spells the phone (DISC K -> ɛi)
    variant     another label for a phone that has a main label in the
                same alphabet (variant_of); the inverse table uses the
                main label

source_ipa records what the source document says when it differs from
the phone chosen; such a row is an override, with its reason.
'''
from dataclasses import dataclass

KINDS = ('exact', 'variant')


@dataclass(frozen=True)
class Alphabet:
    '''A transcription system or a source's labelling, per language.'''
    name: str
    language: str


@dataclass(frozen=True)
class Mapping:
    '''One label in an alphabet -> one language Phone.'''
    alphabet: Alphabet
    label: str
    phone: object
    kind: str = 'exact'
    variant_of: str = ''
    source_ipa: str = ''
    reason: str = ''

    def __post_init__(self):
        where = f'{self.alphabet.name} {self.label!r}'
        if self.kind not in KINDS:
            raise ValueError(f'{where}: unknown kind {self.kind!r}')
        if (self.kind == 'variant') != bool(self.variant_of):
            m = f'{where}: variant_of is set for, and only for, a variant'
            raise ValueError(m)
        if self.phone.language != self.alphabet.language:
            m = f'{where}: phone {self.phone!r} is not '
            raise ValueError(m + self.alphabet.language)
        if self.source_ipa == self.phone.ipa:
            m = f'{where}: source_ipa equals the phone; leave it empty'
            raise ValueError(m)

    @property
    def is_override(self):
        '''True when the phone differs from what the source says.'''
        return bool(self.source_ipa)
