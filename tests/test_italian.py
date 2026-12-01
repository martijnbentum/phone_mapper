'''Italian (ita) in 0.2: phones, alphabets, relations, examples.'''
from phone_mapper.language import language
from phone_mapper.maus import maus_sampa_to_ipa

ITA = language('ita')
GLIDE_VOWEL = ('ja', 'jo', 'ju', 'wa', 'we', 'wi', 'wO')
LONG = ('pː', 'bː', 'tː', 'dː', 'kː', 'ɡː', 'mː', 'nː', 'rː', 't͡sː', 'd͡zː',
    't͡ʃː', 'd͡ʒː', 'fː', 'vː', 'sː', 'ʃː', 'lː', 'ɲː', 'ʎː')


def test_italian_tables():
    table = ITA.webmaus_sampa.table()
    old = maus_sampa_to_ipa['ita']
    same = {label for label in old if not label.endswith(('_cl', '_rl'))
        and label not in GLIDE_VOWEL}
    assert {label: table[label] for label in same} == {
        label: old[label] for label in same}
    assert table['tt_cl'] == table['tt_rl'] == 'tː'
    assert table['ttS'] == 't͡ʃː' and table['ddz'] == 'd͡zː'
    assert ITA.phonitalia.to_ipa('c') == 't͡ʃ'
    assert ITA.phonitalia.to_ipa('s') == 's'


def test_italian_glide_vowel_provisional():
    # decision 1: variants of their vowel until decided
    for label in GLIDE_VOWEL:
        assert ITA.webmaus_sampa.mappings[label].kind == 'variant'
    assert ITA.webmaus_sampa.to_ipa('wO') == 'ɔ'


def test_italian_status():
    p = ITA.phones
    assert {ipa for ipa in LONG if p[ipa].status != 'core'} == set()
    assert p['ŋ'].status == p['z'].status == p['d͡z'].status == 'core'
    assert {p[x].status for x in ('ʒ', 'ʔ', 'ə', 'ð')} == {'marginal'}
    assert {p[x].status for x in ('θ', 'øː', 'yː')} == {'undescribed'}
    unreviewed = {ipa for ipa, x in p.items()
        if x.category != 'non-speech' and not x.status}
    assert unreviewed == {'ai', 'ei', 'ɛi', 'oi', 'ɔi', 'io', 'ue', 'oɛ'}


def test_italian_relations():
    def run(phones, source, target):
        return ITA.normalise(phones.split(), source, target)
    r = run('f a t t o', 'phonitalia', 'webmaus')
    assert r.phones == ['f', 'a', 'tː', 'o'] and not r.unmapped
    assert run('p a t͡s t͡s a', 'phonitalia', 'webmaus').phones == [
        'p', 'a', 't͡sː', 'a']
    r = run('f a tː o', 'webmaus', 'phonitalia')
    assert r.phones == ['f', 'a', 't', 't', 'o'] and not r.unmapped
    assert run('b a ŋ k a', 'webmaus', 'phonitalia').phones == [
        'b', 'a', 'n', 'k', 'a']
    assert run('k a z o', 'webmaus', 'phonitalia').phones == [
        'k', 'a', 's', 'o']
    assert run('ʔ ɛ', 'webmaus', 'phonitalia').phones == ['ɛ']


def test_italian_examples():
    missing = {ipa for ipa, x in ITA.phones.items()
        if x.status in ('core', 'marginal') and not ITA.examples(ipa)}
    assert missing == set()
    assert ITA.example('tː').word == 'fatto'
    assert ITA.example('tː').in_alphabet('webmaus_sampa') == 'f a tt o'
    assert ITA.example('ʎ').in_alphabet('webmaus_sampa') == 'L e n e'
    assert ITA.example('ʔ').word == 'paltò amaranto'
