'''French (fra) in 0.2: phones and alphabets against the 0.1 tables.'''
from phone_mapper.language import language
from phone_mapper.lexique import ipa_to_lexique, lexique_to_ipa
from phone_mapper.maus import ipa_to_maus_sampa, maus_sampa_to_ipa

FRA = language('fra')


def test_french_tables_match_01():
    assert FRA.lexique.table() == lexique_to_ipa['fra']
    assert FRA.lexique.inverse() == ipa_to_lexique['fra']
    assert FRA.webmaus_sampa.table() == maus_sampa_to_ipa['fra']
    assert FRA.webmaus_sampa.inverse() == ipa_to_maus_sampa['fra']
    assert FRA.webmaus_ipa.to_ipa('ʀ') == 'ʁ'  # BAS uvular trill for /r/


def test_french_status_and_tense():
    p = FRA.phones
    assert [ipa for ipa, x in p.items()
        if x.category != 'non-speech' and not x.status] == []
    assert p['œ̃'].status == p['ɑ'].status == 'marginal'
    assert p['ŋ'].status == 'marginal' and p['ʔ'].status == 'marginal'
    assert p['x'].status == 'undescribed'
    tense = {ipa: x.refinements.get('tense', '') for ipa, x in p.items()}
    assert tense['e'] == 'tense' and tense['ɛ'] == 'lax'
    assert tense['i'] == tense['a'] == tense['ɛ̃'] == ''


def test_french_examples():
    missing = {ipa for ipa, p in FRA.phones.items()
        if p.status in ('core', 'marginal') and not FRA.examples(ipa)}
    assert missing == set()
    assert FRA.example('œ̃').word == 'brun'
    assert FRA.example('ɑ').in_alphabet('webmaus_sampa') == 'p A t'
