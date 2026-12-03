'''German in 0.2: phones and alphabets against the 0.1 tables.'''
from phone_mapper.celex_disc import (celex_to_ipa, disc_to_ipa, ipa_to_celex,
    ipa_to_disc)
from phone_mapper.inventory import ipa_inventory
from phone_mapper.language import language
from phone_mapper.maus import (bas_maus_sampa_to_ipa, ipa_to_maus_sampa,
    maus_sampa_to_ipa)

DEU = language('deu')


def test_german_phones_are_the_01_inventory():
    assert set(DEU.phones) == set(ipa_inventory['deu'])


def changed(ipa):
    '''0.2 change: CELEX x is the phoneme /ç/ (Wiese 2010: 63).'''
    return 'ç' if ipa == 'x' else ipa


def test_german_celex_tables_match_01_apart_from_x():
    for alphabet, table, inverse in (
            (DEU.celex_disc, disc_to_ipa['deu'], ipa_to_disc['deu']),
            (DEU.celex_clx, celex_to_ipa['deu'], ipa_to_celex['deu'])):
        assert alphabet.table() == {k: changed(v) for k, v in table.items()}
        assert alphabet.inverse() == {changed(k): v
            for k, v in inverse.items()}
    # loan diphthongs are variants; the inverse gives the native label
    assert DEU.celex_disc.to_ipa('2') == 'aɪ'
    assert DEU.celex_disc.from_ipa('aɪ') == 'W'


def test_german_webmaus_sampa_matches_01():
    assert DEU.webmaus_sampa.table() == maus_sampa_to_ipa['deu']
    assert DEU.webmaus_sampa.inverse() == ipa_to_maus_sampa['deu']
    # added by the Common Voice fix, not a BAS label
    assert '6_^' not in bas_maus_sampa_to_ipa['deu']
    assert DEU.webmaus_sampa.to_ipa('6_^') == 'ɐ̯'
    assert DEU.webmaus_sampa.to_ipa('6') == 'ɐ'


def test_german_webmaus_ipa_reads_bas_ipa_output():
    ipa = DEU.webmaus_ipa
    assert ipa.to_ipa('r') == 'ʁ'  # BAS alveolar trill for German /r/
    assert ipa.to_ipa('tʃ') == 't͡ʃ'
    assert ipa.to_ipa('ɐ') == 'ɐ'
    assert 'ɐ̯' not in ipa.inverse()  # BAS output has no non-syllabic r


def test_german_r_is_a_cover_and_celex_x_is_c():
    r, x, c = DEU.phones['r'], DEU.phones['x'], DEU.phones['ç']
    for name in ('coronal', 'dorsal', 'back'):
        assert r.features[name] == '0'
    assert r.features.matches(DEU.phones['ʀ'].features)
    assert (x.features['back'], c.features['front']) == ('+', '+')
    assert not x.features.matches(c.features)
    assert DEU.celex_disc.to_ipa('x') == 'ç'
    assert DEU.celex_disc.from_ipa('ç') == 'x'
    assert DEU.webmaus_sampa.to_ipa('C') == 'ç'


def test_german_status_and_tense():
    phones = DEU.phones
    assert phones['ʔ'].status == 'core' and phones['ç'].status == 'core'
    assert phones['eɪ'].status == 'marginal'
    assert phones['æ'].status == 'undescribed'
    assert phones['ɑ̃ː'].status == 'marginal'  # CELEX nasal set kept
    assert phones['ãː'].status == 'marginal'  # MAUS nasal set kept
    assert phones['õː'].status == 'undescribed'  # no German description
    tense = {ipa: p.refinements.get('tense', '') for ipa, p in
        phones.items()}
    assert tense['iː'] == 'tense' and tense['ɪ'] == 'lax'
    assert tense['e'] == 'tense'  # short unstressed (MAUS)
    assert tense['aː'] == tense['a'] == tense['ɛː'] == ''


def test_german_examples():
    e = DEU.example('p͡f')
    assert repr(e) == "Example('Pferd', '[p͡f] eː ɐ̯ t')"
    assert DEU.example('ɐ̯').in_alphabet('webmaus_sampa') == 't i: 6_^'
    assert [x.word for x in DEU.examples('ʔ')] == ['aus', 'Theater']
    assert DEU.example('r').word == 'Ratte'  # the cover, as CELEX writes it
    assert DEU.example('ʁ').in_alphabet('webmaus_sampa') == 'v a: r @'
    # every core and marginal phone has an example
    missing = {ipa for ipa, p in DEU.phones.items()
        if p.status in ('core', 'marginal') and not DEU.examples(ipa)}
    assert missing == set()
    assert repr(DEU.example('ʀ')) == "Example('Ratte', '[ʀ] a t ə')"


def test_german_r_adaptation():
    # ʁ sonorant + (Wiese 2010: 72): free variants of /r/; differs from
    # the uvular trill ʀ in trill only
    assert DEU.phones['ʁ'].features['sonorant'] == '+'
    assert DEU.phones['ʁ'].features.differs(DEU.phones['ʀ'].features) == (
        'trill',)
