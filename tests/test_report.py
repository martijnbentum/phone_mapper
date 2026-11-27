'''The 0.2 review report (phone_mapper.report).'''
from phone_mapper.language import Language
from phone_mapper.library import ipa_library
from phone_mapper.mapping import Alphabet, Mapping
from phone_mapper.phone import Adaptation
from phone_mapper.report import (language_findings, overview_findings,
    phone_findings, report)


def test_dutch_has_no_warnings():
    r = report('nld')
    # open: the BAS long nasal vowels have no Dutch example
    assert {(f.subject, f.message) for f in r.warnings} == {
        (f'nld {v}', 'no example word') for v in ('ãː', 'õː', 'ɔ̃ː', 'ɛ̃ː')}
    assert r.rows[0]['language'] == 'nld' and r.rows[0]['alphabets'] == 7
    assert 'nld' in str(r)


def toy(adapt=(), status='core', reason='x', extra=()):
    library = ipa_library()
    h = library['h'].in_language('tst', adaptations=adapt, status=status)
    a = library['a'].in_language('tst', status='')
    phones = {'h': h, 'a': a}
    for ipa in extra: phones[ipa] = library[ipa].in_language('tst',
        status='core')
    rows = [Mapping('src_disc', 'h', h, source_ipa='x',
        reason=reason)]
    return Language('tst', phones, [Alphabet('src_disc', 'tst', rows)])


def messages(findings, severity):
    return {(f.subject, f.message) for f in findings if f.severity == severity}


def test_phone_checks():
    voice = Adaptation('voice', '+', 'test', 'voiced h')
    lang = toy(adapt=[voice])
    warnings = messages(phone_findings(lang), 'warning')
    assert ('tst a', 'no status (not reviewed)') in warnings
    assert ('tst a', 'no alphabet maps to this phone') in warnings
    infos = messages(phone_findings(lang), 'info')
    assert ('tst h', 'after the adaptations (voice +), phone 1 has the '
        'features of phone 2\n'
        '  phone 1  tst h  voiceless glottal fricative  Unicode U+0068\n'
        '  phone 2      ɦ  voiced glottal fricative     Unicode U+0266') \
        in infos
    same = Adaptation('voice', '-', 'test', 'already voiceless')
    assert ('tst h', 'adaptation voice - equals the library value') in \
        messages(phone_findings(toy(adapt=[same])), 'warning')
    both = Adaptation('low', '+', 'test', 'contradiction')
    lang = Language('tst', {'i': ipa_library()['i'].in_language('tst',
        adaptations=[both], status='core')}, [])
    assert ('tst i', 'high + and low + together') in messages(
        phone_findings(lang), 'warning')


def test_language_checks_and_overview():
    found, row = language_findings(toy(reason=''))
    assert ('tst', "src_disc 'h': override without a reason") in messages(
        found, 'warning')
    assert row['overrides'] == 1 and row['phones'] == 2
    adapted = {('aː', 'back'): {'nld': '+'}}
    [finding] = overview_findings(adapted, ['nld', 'deu'])
    assert finding.message == 'aː back: nld +; library value in deu'
    assert overview_findings(adapted, ['nld']) == []
