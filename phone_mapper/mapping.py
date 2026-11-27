'''Alphabet and Mapping: how one source spells a language's phones.

An Alphabet is one source's labelling for one language, named
<source>_<notation>: nld.celex_disc, nld.celex_clx, nld.webmaus_sampa,
nld.webmaus_ipa. The language makes the source specific (nld.webmaus is
Dutch WebMAUS). An alphabet whose notation is ipa holds a source's own
IPA output; mapping it to phones is normalisation.

A Mapping links one label to a phone of the language, or to a sequence:

    exact       the label spells the phone (DISC K -> ɛi)
    variant     another label for a phone that has a main label in the
                same alphabet (variant_of); from_ipa gives the main label
    sequence    the label stands for several phones (BAS Dutch a:i ->
                aː j); its IPA is space separated, and it is not in the
                inverse (from_ipa('aː j') is not a single label)

source_ipa records what the source document says when it differs from
the phone chosen (an override, with its reason). In an ipa alphabet the
label itself is what the source says, so there a label that differs from
its phone is the override and source_ipa stays empty. Labels of an ipa
alphabet are NFC; lookups normalise to NFC (the only normalisation).
'''
import unicodedata
from dataclasses import dataclass

KINDS = ('exact', 'variant', 'sequence')


@dataclass(frozen=True)
class Mapping:
    '''One label in an alphabet -> one language Phone, or a tuple of
    Phones for a sequence.'''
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
        if (self.kind == 'sequence') != (len(self.phones) > 1):
            m = f'{where}: kind sequence is for, and only for, several phones'
            raise ValueError(m)
        if self.source_ipa == self.ipa:
            m = f'{where}: source_ipa equals the phone; leave it empty'
            raise ValueError(m)


    @property
    def phones(self):
        '''The phones as a tuple (one phone unless a sequence).'''
        return self.phone if isinstance(self.phone, tuple) else (self.phone,)

    @property
    def ipa(self):
        '''IPA of the phone, or of the phones separated by spaces.'''
        return ' '.join(p.ipa for p in self.phones)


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
        '''Return the language Phone for a label of this alphabet (a tuple
        of Phones for a sequence label).'''
        if self.notation == 'ipa': label = unicodedata.normalize('NFC', label)
        try: return self.mappings[label].phone
        except KeyError:
            m = f'{label!r} is not a label of {self.language}.{self.name}'
            raise KeyError(m) from None

    def to_ipa(self, label):
        '''Return the IPA label of the phone a label maps to.'''
        if self.notation == 'ipa': label = unicodedata.normalize('NFC', label)
        self.phone(label)
        return self.mappings[label].ipa

    def from_ipa(self, ipa):
        '''Return the main label for a phone's IPA label.'''
        try: return self.inverse()[ipa]
        except KeyError:
            m = f'{ipa!r} has no label in {self.language}.{self.name}'
            raise KeyError(m) from None

    def table(self):
        '''Return {label: ipa}.'''
        return {label: m.ipa for label, m in self.mappings.items()}

    def inverse(self):
        '''Return {ipa: label}, main labels only (no variants, no
        sequences).'''
        return {m.ipa: label for label, m in self.mappings.items()
            if m.kind == 'exact'}

    def overrides(self):
        '''Return the mappings whose phone differs from what the source
        says (source_ipa; in an ipa alphabet the label itself).'''
        return tuple(m for m in self.mappings.values() if m.source_ipa
            or (self.notation == 'ipa' and m.label != m.ipa))

    def _add(self, m):
        where = f'{self.language}.{self.name} {m.label!r}'
        if m.alphabet != self.name:
            raise ValueError(f'{where}: mapping of {m.alphabet}')
        for phone in m.phones:
            if phone.language != self.language:
                raise ValueError(f'{where}: {phone!r} is not '
                    f'{self.language}')
        if m.label in self.mappings:
            raise ValueError(f'{where}: duplicate label')
        if self.notation == 'ipa' and m.label != unicodedata.normalize(
                'NFC', m.label):
            raise ValueError(f'{where}: an ipa label must be NFC')
        if self.notation == 'ipa' and m.source_ipa:
            raise ValueError(f'{where}: an ipa alphabet has no source_ipa')
        if m.kind == 'exact':
            for other in self.mappings.values():
                if other.kind == 'exact' and other.phone is m.phone:
                    e = f'{where}: {other.label!r} also maps to '
                    raise ValueError(e + f'{m.phone.ipa!r}; make one a '
                        'variant')
        self.mappings[m.label] = m

    def _check_variants(self):
        for m in self.mappings.values():
            if m.kind != 'variant': continue
            where = f'{self.language}.{self.name} {m.label!r}'
            target = self.mappings.get(m.variant_of)
            if target is None or target.kind != 'exact':
                e = f'{where}: variant of {m.variant_of!r}, not a main label'
                raise ValueError(e)
            if target.phone is not m.phone:
                e = f'{where}: maps to {m.phone.ipa!r}, its main label to '
                raise ValueError(e + repr(target.phone.ipa))
