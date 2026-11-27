'''IPALibrary, Phone, Feature and Features.'''
import pytest

from phone_mapper.features import (FEATURE_ORDER, FEATURES, Features,
    consonant_features, vowel_features)
from phone_mapper.library import IPALibrary, ipa_library
from phone_mapper.phone import Phone

LIBRARY = ipa_library()


def test_feature_set_is_phrasers_order():
    assert FEATURE_ORDER[:3] == ('syllabic', 'long', 'consonantal')
    assert len(FEATURE_ORDER) == 25
    assert FEATURES['voice'].group == 'laryngeal'


def test_features_rejects_bad_values():
    values = {name: '-' for name in FEATURE_ORDER}
    with pytest.raises(ValueError):
        Features({**values, 'voice': 'x'})
    with pytest.raises(ValueError):
        Features({k: v for k, v in values.items() if k != 'voice'})


def test_features_compare_and_copy():
    t = consonant_features('alveolar', 'plosive', False)
    d = consonant_features('alveolar', 'plosive', True)
    assert t.differs(d) == ('voice',)
    assert t.distance(d) == 1.0
    assert not t.matches(d)
    assert t.matches(d, ignore=('voice',))
    open_voice = d.unspecify(['voice'])
    assert open_voice['voice'] == '0' and d['voice'] == '+'
    assert open_voice.matches(t) and open_voice.distance(t) == 0.5
    assert len(t.vector()) == 25
    assert t.vector()[FEATURE_ORDER.index('voice')] == -1


def test_vowel_features():
    i = vowel_features('close', 'front', False, False, True, False)
    assert i['syllabic'] == '+' and i['high'] == '+' and i['front'] == '+'


def test_library_loads_with_categories():
    assert len(LIBRARY) >= 140
    assert LIBRARY['ɡ'].category == 'consonant'
    assert LIBRARY['aɪ'].category == 'diphthong'
    assert LIBRARY['(..)'].category == 'non-speech'
    assert LIBRARY['(..)'].features is None
    assert 'g' not in LIBRARY  # keyboard g U+0067 is not an IPA phone


def test_library_phones_are_language_neutral():
    for phone in LIBRARY:
        assert phone.is_library_phone and not phone.refinements


@pytest.mark.parametrize('ipa,syllabic', [
    ('ɐ̯', False), ('ɐ', True), ('aɪ', True), ('j', False), ('n̩', True)])
def test_syllabic_comes_from_features(ipa, syllabic):
    assert LIBRARY[ipa].syllabic is syllabic


def test_ipa_fricatives_not_spanish_approximants():
    for ipa in ('β', 'ð', 'ɣ'):
        assert LIBRARY[ipa].descriptors['manner'] == 'fricative'


def test_r_and_uvular_trill_differ_only_in_place():
    r, uvular = LIBRARY['r'].features, LIBRARY['ʀ'].features
    place = {'coronal', 'anterior', 'distributed', 'dorsal', 'high', 'low',
        'front', 'back'}
    assert set(r.differs(uvular)) <= place
    covering = LIBRARY['r'].in_language('deu', unspecified=sorted(place))
    assert covering.features.matches(uvular)
    assert covering.features.matches(r)


def test_in_language_keeps_the_library_phone():
    r = LIBRARY['r']
    german = r.in_language('deu', unspecified=['coronal'], note='cover')
    assert german.language == 'deu' and german.base is r
    assert german.features['coronal'] == '0'
    assert r.features['coronal'] == '+'
    assert german.refinements['note'] == 'cover'
    with pytest.raises(ValueError):
        german.in_language('nld')


def test_phone_guards():
    with pytest.raises(ValueError):
        Phone('x', 'sound')
    with pytest.raises(ValueError):
        Phone('x', 'consonant', refinements={'note': 'n'})
    with pytest.raises(ValueError):
        Phone('x', 'consonant', language='nld')


def test_library_rejects_duplicates_and_missing_components():
    p = LIBRARY['p']
    with pytest.raises(ValueError):
        IPALibrary([p, p])
    diphthong = Phone('ax', 'diphthong', {'components': 'a x'})
    with pytest.raises(ValueError):
        IPALibrary([diphthong])


def test_tense_is_left_to_the_language_where_languages_differ():
    assert LIBRARY['ɔː'].features['tense'] == '0'
    assert LIBRARY['ɨ'].features['tense'] == '0'
    assert LIBRARY['i'].features['tense'] == '+'
    dutch = LIBRARY['ɔː'].in_language('nld', override={'tense': '-'})
    assert dutch.features['tense'] == '-'
