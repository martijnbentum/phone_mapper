'''The scalar view (Phone.scales) beside the binary features.'''
import pytest

from phone_mapper.language import language
from phone_mapper.library import ipa_library
from phone_mapper.phone import Adaptation
from phone_mapper.scales import Scales

LANGUAGES = ('nld', 'deu', 'eng-GB', 'eng-US', 'eng-AU', 'eng-NZ', 'eng-SC',
    'fra', 'ita', 'spa')
LIBRARY = ipa_library()


def test_vowel_height_and_backness_are_ordinal():
    assert LIBRARY['i'].scales['height'] == 1
    assert LIBRARY['e'].scales['height'] == 3
    assert LIBRARY['ə'].scales['height'] == 4
    assert LIBRARY['ɛ'].scales['height'] == 5
    assert LIBRARY['ɐ'].scales['height'] == 6
    assert LIBRARY['a'].scales['height'] == 7
    assert [LIBRARY[v].scales['backness'] for v in 'iəu'] == [1, 2, 3]
    assert LIBRARY['aː'].scales['long'] is True
    assert LIBRARY['ɑ̃'].scales['nasal'] is True
    assert LIBRARY['ɐ̯'].scales['syllabic'] is False


def test_every_vowel_has_height_and_backness():
    for id in LANGUAGES:
        for phone in language(id).phones.values():
            if phone.category not in ('vowel', 'diphthong'): continue
            parts = phone.scales.parts or (phone.scales,)
            for part in parts:
                assert part['height'] in range(1, 8), (id, phone.ipa)
                assert part['backness'] in range(1, 4), (id, phone.ipa)


def test_four_heights_differ_where_the_binary_features_do_not():
    ita = language('ita')
    for close, open_ in (('e', 'ɛ'), ('o', 'ɔ')):
        a, b = ita.phones[close], ita.phones[open_]
        assert a.features == b.features
        assert a.scales.differs(b.scales) == ('height',)
        assert (a.scales['height'], b.scales['height']) == (3, 5)


def test_diphthongs_have_their_parts():
    deu = language('deu')
    ai, au = deu.phones['aɪ'], deu.phones['aʊ']
    assert [p.ipa for p in ai.parts] == ['a', 'ɪ']
    assert ai.features == au.features  # binary: first part only
    assert ai.scales.differs(au.scales) == ('part 2: backness',
        'part 2: round')
    assert deu.phones['ɔʏ'].scales.differs(deu.phones['o'].scales) == (
        'category',)
    assert len(LIBRARY['aːi'].scales.parts) == 2
    assert LIBRARY['aːi'].scales.parts[0]['long'] is True


def test_rhotic_vowels_differ_from_plain():
    eng = language('eng-US')
    assert eng.phones['ɚ'].features == eng.phones['ə'].features
    assert eng.phones['ɚ'].scales.differs(eng.phones['ə'].scales) == (
        'rhotic',)


def test_covers_leave_descriptors_open():
    nld = language('nld')
    r = nld.phones['r'].scales
    assert (r['place'], r['manner'], r['voicing']) == (None, None, 'voiced')
    assert nld.phones['r'].base.scales['place'] == 'alveolar'
    assert nld.phones['x'].scales['place'] is None


def test_descriptor_adaptation_derives_the_features_again():
    spa = language('spa')
    beta = spa.phones['β']
    assert beta.base.descriptors['manner'] == 'fricative'
    assert beta.descriptors['manner'] == 'approximant'
    assert beta.scales['manner'] == 'approximant'
    f = beta.features
    assert (f['sonorant'], f['approximant'], f['consonantal']) == ('+', '+',
        '+')


def test_adaptation_values_are_checked():
    with pytest.raises(ValueError):
        Adaptation('manner', 'glide', 'source', 'reason')
    with pytest.raises(ValueError):
        Adaptation('colour', '+', 'source', 'reason')
    vowel_manner = Adaptation('manner', 'approximant', 'source', 'reason')
    with pytest.raises(ValueError):
        LIBRARY['a'].in_language('xxx', adaptations=[vowel_manner])


def test_no_two_phones_share_scales():
    # markers (ʳ) have the values of their base by design
    for id in LANGUAGES:
        seen = {}
        for ipa, phone in language(id).phones.items():
            if phone.category == 'non-speech' or phone.optional: continue
            if phone.status not in ('core', 'marginal'): continue
            assert phone.scales not in seen, (id, ipa, seen.get(phone.scales))
            seen[phone.scales] = ipa


def test_non_speech_has_no_scales():
    assert LIBRARY['(...)'].scales is None
    assert isinstance(LIBRARY['p'].scales, Scales)
