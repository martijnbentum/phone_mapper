'''Alphabet and Mapping: how one source spells a language's phones.

An Alphabet is one source's labelling for one language, named
<source>_<notation>: nld.celex_disc, nld.celex_clx, nld.webmaus_sampa,
nld.webmaus_ipa. The language makes the source specific (nld.webmaus is
Dutch WebMAUS). An alphabet whose notation is ipa holds a source's own
IPA output; mapping it to phones is normalisation.

A Mapping links one label to one phone of the language:

    exact       the label spells the phone (DISC K -> ɛi)
    variant     another label for a phone that has a main label in the
                same alphabet (variant_of); from_ipa gives the main label

source_ipa records what the source document says when it differs from
the phone chosen (an override, with its reason). In an ipa alphabet the
label itself is what the source says, so there a label that differs from
its phone is the override and source_ipa stays empty.
'''
from dataclasses import dataclass

KINDS = ('exact', 'variant')


@dataclass(frozen=True)
class Mapping:
    '''One label in an alphabet -> one language Phone.'''
    alphabet: str
    label: str
    phone: object
    kind: str = 'exact'
    variant_of: str = ''
    source_ipa: str = ''
    reason: str = ''

    def __post_init__(self):
        where = f'{self.alphabet} {self.label!r}'
        if self.kind not in KINDS:
            raise ValueError(f'{where}: unknown kind {self.kind!r}')
        if (self.kind == 'variant') != bool(self.variant_of):
            m = f'{where}: variant_of is set for, and only for, a variant'
            raise ValueError(m)
        if self.source_ipa == self.phone.ipa:
            m = f'{where}: source_ipa equals the phone; leave it empty'
            raise ValueError(m)


class Alphabet:
    '''One source's labels for one language, mapped to its phones.
    name            <source>_<notation>, e.g. 'celex_disc', 'webmaus_ipa'
    language        language id, e.g. 'nld'
    mappings        Mapping per label, every label of the source
    '''

    def __init__(self, name, language, mappings):
        self.name = name
        self.language = language
        self.notation = name.rpartition('_')[2]
        self.mappings = {}
        for m in mappings:
            self._add(m)
        self._check_variants()

    def __repr__(self):
        return f'Alphabet({self.language}.{self.name}, '\
            f'{len(self.mappings)} labels)'

    def __contains__(self, label):
        return label in self.mappings

    def labels(self):
        return tuple(self.mappings)

    def phone(self, label):
        '''Return the language Phone for a label of this alphabet.'''
        try: return self.mappings[label].phone
        except KeyError:
            m = f'{label!r} is not a label of {self.language}.{self.name}'
            raise KeyError(m) from None

    def to_ipa(self, label):
        '''Return the IPA label of the phone a label maps to.'''
        return self.phone(label).ipa

    def from_ipa(self, ipa):
        '''Return the main label for a phone's IPA label.'''
        try: return self.inverse()[ipa]
        except KeyError:
            m = f'{ipa!r} has no label in {self.language}.{self.name}'
            raise KeyError(m) from None

    def table(self):
        '''Return {label: ipa}.'''
        return {label: m.phone.ipa for label, m in self.mappings.items()}

    def inverse(self):
        '''Return {ipa: label}, main labels only.'''
        return {m.phone.ipa: label for label, m in self.mappings.items()
            if m.kind != 'variant'}

    def overrides(self):
        '''Return the mappings whose phone differs from what the source
        says (source_ipa; in an ipa alphabet the label itself).'''
        return tuple(m for m in self.mappings.values() if m.source_ipa
            or (self.notation == 'ipa' and m.label != m.phone.ipa))

    def _add(self, m):
        where = f'{self.language}.{self.name} {m.label!r}'
        if m.alphabet != self.name:
            raise ValueError(f'{where}: mapping of {m.alphabet}')
        if m.phone.language != self.language:
            raise ValueError(f'{where}: {m.phone!r} is not {self.language}')
        if m.label in self.mappings:
            raise ValueError(f'{where}: duplicate label')
        if self.notation == 'ipa' and m.source_ipa:
            raise ValueError(f'{where}: an ipa alphabet has no source_ipa')
        if m.kind != 'variant':
            for other in self.mappings.values():
                if other.kind != 'variant' and other.phone is m.phone:
                    e = f'{where}: {other.label!r} also maps to '
                    raise ValueError(e + f'{m.phone.ipa!r}; make one a '
                        'variant')
        self.mappings[m.label] = m

    def _check_variants(self):
        for m in self.mappings.values():
            if m.kind != 'variant': continue
            where = f'{self.language}.{self.name} {m.label!r}'
            target = self.mappings.get(m.variant_of)
            if target is None or target.kind == 'variant':
                e = f'{where}: variant of {m.variant_of!r}, not a main label'
                raise ValueError(e)
            if target.phone is not m.phone:
                e = f'{where}: maps to {m.phone.ipa!r}, its main label to '
                raise ValueError(e + repr(target.phone.ipa))
