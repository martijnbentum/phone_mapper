'''Review report for the 0.2 language data: signals, not structural errors.

Structural rules (duplicate labels, bad variants, foreign phones, non-NFC
IPA labels) are enforced when a Language is loaded. This report lists what
deserves a look, at three levels:

    phone       per language phone: no status, not used by any alphabet,
                no example word (core and marginal phones),
                an adaptation that changes nothing, contradictory values
                (warnings); with its adaptations the phone has the features
                of another IPA symbol (info)
    language    counts of adaptations, covers and overrides, phones per
                status (info); an override without a reason (warning)
    overview    one row per language; symbols adapted differently by
                different languages (info)

    from phone_mapper.report import report
    r = report()            # every language; report('nld') for one
    r.warnings              # findings to act on
    print(r)                # readable overview

No threshold for "many differences": counts are information only
(decided with Dutch and German in; working notes, parking item 13).
'''
from collections import Counter
from dataclasses import dataclass

from .language import DIRECTORY, language
from .library import ipa_library

# pairs of features that cannot both be +
EXCLUSIVE = (('front', 'back'), ('high', 'low'))
# features a language sets that the library leaves at 0
LANGUAGE_SET = ('tense',)


@dataclass(frozen=True)
class Finding:
    level: str      # phone, language, overview
    severity: str   # warning, info
    subject: str    # e.g. 'nld aː', 'nld', 'all'
    message: str

    def __str__(self):
        message = self.message.replace('\n', '\n' + ' ' * 10)
        return f'{self.severity:7} {self.subject}: {message}'


class Report:
    '''Findings from report(); warnings and infos, per level.'''

    def __init__(self, findings, rows):
        self.findings = tuple(findings)
        self.rows = rows

    @property
    def warnings(self):
        return tuple(f for f in self.findings if f.severity == 'warning')

    @property
    def infos(self):
        return tuple(f for f in self.findings if f.severity == 'info')

    def __str__(self):
        lines = []
        for level in ('phone', 'language', 'overview'):
            found = [f for f in self.findings if f.level == level]
            lines.append(f'== {level} ({len(found)})')
            lines += [f'  {f}' for f in found]
        lines.append('== languages')
        header = ('language', 'phones', 'alphabets', 'adaptations',
            'covers', 'overrides')
        lines.append('  ' + '  '.join(header))
        for row in self.rows:
            lines.append('  ' + '  '.join(f'{row[h]:<{len(h)}}'
                for h in header))
        return '\n'.join(lines)


def languages():
    '''Return the ids of the languages with a data directory.'''
    return sorted(p.name for p in DIRECTORY.iterdir()
        if (p / 'phones.tsv').exists())


def report(ids=None):
    '''Return the Report for one language id, a list of ids, or all.'''
    if ids is None: ids = languages()
    elif isinstance(ids, str): ids = [ids]
    findings, rows, adapted = [], [], {}
    for id in ids:
        lang = language(id)
        findings += phone_findings(lang)
        found, row = language_findings(lang)
        findings += found
        rows.append(row)
        for ipa, phone in lang.phones.items():
            for a in phone.refinements.get('adaptations', ()):
                adapted.setdefault((ipa, a.feature), {})[id] = a.value
    findings += overview_findings(adapted, ids)
    return Report(findings, rows)


def phone_findings(lang):
    findings = []
    used = {p.ipa for alphabet in lang.alphabets.values()
        for m in alphabet.mappings.values() for p in m.phones}
    candidates = _candidates()
    for ipa, phone in lang.phones.items():
        subject = f'{lang.id} {ipa}'
        def add(severity, message):
            findings.append(Finding('phone', severity, subject, message))
        if phone.category != 'non-speech' and not phone.status:
            add('warning', 'no status (not reviewed)')
        if ipa not in used:
            add('warning', 'no alphabet maps to this phone')
        if phone.status in ('core', 'marginal') and not lang.examples(ipa):
            add('warning', 'no example word')
        adaptations = phone.refinements.get('adaptations', ())
        for a in adaptations:
            if phone.base.features[a.feature] == a.value:
                add('warning', f'adaptation {a.feature} {a.value} equals '
                    'the library value')
        if phone.features is None: continue
        for one, other in EXCLUSIVE:
            if phone.features[one] == phone.features[other] == '+':
                add('warning', f'{one} + and {other} + together')
        if adaptations:
            changes = ', '.join(f'{a.feature} {a.value}' for a in adaptations)
            for symbol, features in candidates:
                if symbol == ipa: continue
                differ = set(phone.features.differs(features))
                if differ <= set(LANGUAGE_SET):
                    rest = ' (apart from ' + ', '.join(sorted(differ)) + \
                        ')' if differ else ''
                    other = ipa_library()[symbol]
                    add('info', f'after the adaptations ({changes}), phone '
                        f'1 has the features of phone 2{rest}\n' +
                        compare(phone.base, other, lang.id))
    return findings


def language_findings(lang):
    findings = []
    def add(severity, message):
        findings.append(Finding('language', severity, lang.id, message))
    adaptations = {ipa: p.refinements['adaptations']
        for ipa, p in lang.phones.items() if 'adaptations' in p.refinements}
    covers = {ipa: p.refinements['unspecified']
        for ipa, p in lang.phones.items() if 'unspecified' in p.refinements}
    statuses = Counter(p.status or '(none)' for p in lang.phones.values()
        if p.category != 'non-speech')
    n_adapt = sum(len(a) for a in adaptations.values())
    add('info', f'{n_adapt} feature adaptation(s): ' + ', '.join(
        f'{ipa} {a.feature} {a.value}' for ipa, rows in adaptations.items()
        for a in rows))
    add('info', f'{len(covers)} cover(s): ' + ', '.join(covers))
    add('info', 'phones per status: ' + ', '.join(
        f'{s} {n}' for s, n in sorted(statuses.items())))
    n_over = 0
    for name, alphabet in sorted(lang.alphabets.items()):
        overrides = alphabet.overrides()
        n_over += len(overrides)
        if overrides:
            add('info', f'{name}: {len(overrides)} override(s): ' + ', '.join(
                f'{m.label}->{m.ipa}' for m in overrides))
        for m in overrides:
            if not m.reason:
                add('warning', f'{name} {m.label!r}: override without a '
                    'reason')
    row = {'language': lang.id, 'phones': len(lang.phones),
        'alphabets': len(lang.alphabets), 'adaptations': n_adapt,
        'covers': len(covers), 'overrides': n_over}
    return findings, row


def overview_findings(adapted, ids):
    findings = []
    if len(ids) < 2: return findings
    for (ipa, feature), values in sorted(adapted.items()):
        others = [id for id in ids if id not in values]
        message = f'{ipa} {feature}: ' + ', '.join(
            f'{id} {v}' for id, v in sorted(values.items()))
        if others: message += '; library value in ' + ', '.join(others)
        findings.append(Finding('overview', 'info', 'all', message))
    return findings


def compare(phone1, phone2, language=''):
    '''Return two aligned lines, one per phone: label, phonetic
    description and code points, so look-alike symbols can be told
    apart (a U+0061 vs ɑ U+0251):

      phone 1  nld aː  open front unrounded long vowel  Unicode U+0061 U+02D0
      phone 2      ɑː  open back unrounded long vowel   Unicode U+0251 U+02D0
    '''
    labels = [f'{language} {phone1.ipa}'.strip(), phone2.ipa]
    texts = [description(phone1), description(phone2)]
    lw, tw = max(map(len, labels)), max(map(len, texts))
    lines = []
    for i, (phone, label, text) in enumerate(zip((phone1, phone2), labels,
            texts), 1):
        lines.append(f'  phone {i}  {label:>{lw}}  {text:<{tw}}  Unicode '
            + codepoints(phone.ipa))
    return '\n'.join(lines)


def codepoints(text):
    '''Return the code points of a label: "U+0251 U+02D0".'''
    return ' '.join(f'U+{ord(c):04X}' for c in text)


def description(phone):
    '''Return a phonetic description from the descriptors.'''
    d = phone.descriptors
    if phone.category == 'consonant':
        words = [d.get('voicing'), d.get('place'), d.get('manner')]
    elif phone.category == 'vowel':
        words = [d.get('height'), d.get('backness'), d.get('rounding'),
            'nasal' if d.get('nasality') == 'nasal' else '',
            'long' if d.get('length') == 'long' else '', 'vowel']
    else:
        return phone.category
    return ' '.join(w for w in words if w)


def _candidates():
    '''Library symbols to compare with: every base, and the base with
    the diacritics that apply to it (long; nasal vowels; both).'''
    library = ipa_library()
    labels = []
    for base in library.consonants:
        labels += [base, base + 'ː']
    for base in library.vowels:
        labels += [base, base + 'ː', base + '̃', base + '̃ː']
    result = []
    for label in labels:
        try: phone = library.phone(label)
        except ValueError: continue
        if phone.features is not None: result.append((phone.ipa,
            phone.features))
    return result
