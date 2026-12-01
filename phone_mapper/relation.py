'''Relations between the phones of two sources (stage 1 of the relations
design, docs/design.md, Relations).

A relation links phones of one source (celex, webmaus, arpabet, cgn, ...;
a source's alphabets share its phones) to phones of another, where the
one-label-one-phone tables cannot. Files, one per direction:

    languages/<id>/relations/<from>__<to>.tsv          within a language
    languages/<id>/relations/<from>__<variety>.<to>.tsv  across varieties

Columns: from, to (phones, space separated; to may be empty: the phones
are dropped), kind, condition, exceptions, source, reason.

    kind        symbol    same sound, different symbol
                merge     several phones -> one (the target does not
                          distinguish them)
                split     one phone -> several, by context
                sequence  phones cut differently
                nearest   no equivalent; the closest phone (approximate)
    condition   empty: the relation always applies (the default); text:
                applies only in that context (stored, not executed in
                stage 1; docs/design.md, Stages)

normalise() applies the relations without a condition. Direction is
never derived: the reverse of a merge is a split, in its own file.
'''
import csv
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

KINDS = ('symbol', 'merge', 'split', 'sequence', 'nearest')


def nfc(text):
    return unicodedata.normalize('NFC', text)


@dataclass(frozen=True)
class Relation:
    source: str         # from source, e.g. 'webmaus'
    target: str         # to source, e.g. 'celex' or 'eng-GB.celex'
    from_phones: tuple
    to_phones: tuple
    kind: str
    condition: str = ''
    exceptions: str = ''
    reference: str = ''  # the 'source' column: where the evidence is
    reason: str = ''

    @property
    def conditional(self):
        return bool(self.condition)

    def __str__(self):
        to = ' '.join(self.to_phones) or '(nothing)'
        where = f' / {self.condition}' if self.condition else ''
        return f'{" ".join(self.from_phones)} -> {to} ({self.kind}){where}'


@dataclass
class Normalised:
    '''Result of normalise(): the phones in the target's phone set, and
    the input phones that could not be mapped (kept as they were).'''
    phones: list
    unmapped: list = field(default_factory=list)
    applied: list = field(default_factory=list)

    def __str__(self):
        return ' '.join(self.phones)


def read_relations(directory, check):
    '''Return {(from, to): [Relation]} from a language's relations folder.
    check(target, phones, where) validates phones against a phone set.'''
    result = {}
    folder = Path(directory) / 'relations'
    if not folder.exists(): return result
    for path in sorted(folder.glob('*.tsv')):
        if '__' not in path.stem:
            raise ValueError(f'{path.name}: name must be <from>__<to>.tsv')
        source, target = path.stem.split('__', 1)
        rows = []
        with path.open(encoding='utf-8') as handle:
            for i, row in enumerate(csv.DictReader(handle, delimiter='\t'), 2):
                where = f'{path.name}:{i}'
                kind = row['kind']
                if kind not in KINDS:
                    raise ValueError(f'{where}: unknown kind {kind!r}')
                frm = tuple(nfc(row['from']).split())
                to = tuple(nfc(row.get('to') or '').split())
                if not frm: raise ValueError(f'{where}: empty from')
                if not row.get('reason'):
                    raise ValueError(f'{where}: a relation needs a reason')
                check(source, frm, where)
                check(target, to, where)
                rows.append(Relation(source, target, frm, to, kind,
                    row.get('condition') or '', row.get('exceptions') or '',
                    row.get('source') or '', row['reason']))
        result[(source, target)] = rows
    return result


def normalise(phones, relations, target_phones, non_speech=()):
    '''Rewrite a sequence of phones (IPA labels) with the unconditional
    relations; phones already in target_phones and non-speech labels are
    kept; anything else is kept and reported as unmapped.'''
    phones = [nfc(p) for p in phones]
    rules = sorted((r for r in relations if not r.conditional),
        key=lambda r: -len(r.from_phones))
    out, unmapped, applied = [], [], []
    i = 0
    while i < len(phones):
        for rule in rules:
            n = len(rule.from_phones)
            if tuple(phones[i:i + n]) == rule.from_phones:
                out.extend(rule.to_phones)
                applied.append(rule)
                i += n
                break
        else:
            phone = phones[i]
            if phone not in target_phones and phone not in non_speech:
                unmapped.append(phone)
            out.append(phone)
            i += 1
    return Normalised(out, unmapped, applied)
