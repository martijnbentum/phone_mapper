'''Spanish (spa) in 0.2: phones, alphabets, examples.'''
from phone_mapper.language import language
from phone_mapper.maus import maus_sampa_to_ipa

SPA = language('spa')


def test_spanish_tables():
    assert SPA.webmaus_sampa.table() == maus_sampa_to_ipa['spa']
    assert SPA.espada_ipa.to_ipa('tʃ') == 't͡ʃ'
    assert SPA.espada_ipa.to_ipa('g') == 'ɡ'
    base = SPA.espada_base
    assert base.to_ipa('T') == 'θ' and base.to_ipa('Y') == 'ʎ'
    assert base.to_ipa('B') == 'β' and base.to_ipa('r') == 'ɾ'
    assert base.to_ipa('R') == 'r' and base.to_ipa('A') == 'a'


def test_spanish_status():
    p = SPA.phones
    assert [ipa for ipa, x in p.items()
        if x.category != 'non-speech' and not x.status] == []
    assert p['θ'].status == 'core'
    assert p['ʎ'].status == p['h'].status == p['ʃ'].status == 'marginal'
    assert p['β'].status == p['ŋ'].status == p['z'].status == 'core'
    assert p['v'].status == p['ə'].status == 'undescribed'


def test_spanish_examples():
    missing = {ipa for ipa, x in SPA.phones.items()
        if x.status in ('core', 'marginal') and not SPA.examples(ipa)}
    assert missing == set()
    assert SPA.example('θ').word == 'zona'
    assert SPA.example('r').in_alphabet('webmaus_sampa') == 'p e rr o'


def test_spanish_approximants():
    for ipa in ('β', 'ð', 'ɣ'):
        f = dict(SPA.phones[ipa].features.items())
        assert f['sonorant'] == f['approximant'] == f['continuant'] == '+'
        assert f['consonantal'] == '+'


def test_spanish_tap_and_trill_differ():
    # pero - perro (Martínez-Celdrán et al. 2003: 258); Hayes's tap, trill
    tap, trill = SPA.phones['ɾ'].features, SPA.phones['r'].features
    assert tap.differs(trill) == ('tap', 'trill')
    assert (tap['tap'], tap['trill']) == ('+', '-')
    assert (trill['tap'], trill['trill']) == ('-', '+')
