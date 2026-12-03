'''IPALibrary, Phone, Feature and Features.'''
import pytest

from phone_mapper.features import (FEATURE_ORDER, FEATURES, Features,
    consonant_features, vowel_features)
from phone_mapper.inventory import ipa_inventory
from phone_mapper.library import IPALibrary, ipa_library
from phone_mapper.phone import Phone

LIBRARY = ipa_library()


def small_library(**extra_diacritics):
    '''Return a library with a few bases and the test diacritics.'''
    consonants = {
        'n': {'place': 'alveolar', 'manner': 'nasal', 'voicing': 'voiced'},
        'r': {'place': 'alveolar', 'manner': 'trill', 'voicing': 'voiced'},
        'ʀ': {'place': 'uvular', 'manner': 'trill', 'voicing': 'voiced'},
        't͡s': {'place': 'alveolar', 'manner': 'affricate',
            'voicing': 'voiceless'}}
    vowels = {
        'a': {'height': 'open', 'backness': 'front', 'rounding': 'unrounded'},
        'ɐ': {'height': 'near-open', 'backness': 'central',
            'rounding': 'unrounded'},
        'ɪ': {'height': 'near-close', 'backness': 'front',
            'rounding': 'unrounded'}}
    diacritics = {
        'ː': {'name': 'long', 'applies_to': 'any', 'descriptor': 'length',
            'value': 'long'},
        '̩': {'name': 'syllabic', 'applies_to': 'consonant',
            'descriptor': 'syllabic', 'value': 'yes'},
        '̯': {'name': 'non-syllabic', 'applies_to': 'vowel',
            'descriptor': 'syllabic', 'value': 'no'}}
    diacritics.update(extra_diacritics)
    return IPALibrary(consonants, vowels, diacritics, ['(.)'])


def test_feature_set_is_phrasers_order():
    assert FEATURE_ORDER[:3] == ('syllabic', 'long', 'consonantal')
    assert len(FEATURE_ORDER) == 27
    assert FEATURE_ORDER[-2:] == ('tap', 'trill')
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
    assert len(t.vector()) == 27
    assert t.vector()[FEATURE_ORDER.index('voice')] == -1


def test_vowel_features():
    i = vowel_features('close', 'front', False, False, True, False)
    assert i['syllabic'] == '+' and i['high'] == '+' and i['front'] == '+'


def test_every_dutch_inventory_label_follows_from_the_parts():
    for label, category in ipa_inventory['nld'].items():
        assert LIBRARY[label].category == category, label


def test_modified_phones_follow_from_base_and_diacritics():
    long_a, a = LIBRARY['aː'], LIBRARY['a']
    assert long_a.descriptors['base'] == 'a'
    assert long_a.features.differs(a.features) == ('long',)
    nasal = LIBRARY['ɛ̃ː']
    assert nasal.descriptors['nasality'] == 'nasal'
    assert nasal.features['nasal'] == '+' and nasal.features['long'] == '+'
    assert LIBRARY['d͡ʒ'].descriptors['manner'] == 'affricate'


def test_diphthongs_split_into_vowel_parts():
    ei = LIBRARY['ɛi']
    assert ei.category == 'diphthong'
    assert ei.descriptors['components'] == 'ɛ i'
    assert ei.features == LIBRARY['ɛ'].features
    assert LIBRARY['aːi'].descriptors['components'] == 'aː i'


def test_labels_any_normalisation():
    decomposed = 'ẽ'  # e + combining tilde, not NFC
    lib = small_library(**{'̃': {'name': 'nasalized',
        'applies_to': 'vowel', 'descriptor': 'nasality', 'value': 'nasal'}})
    assert lib['ã'] is lib['ã']
    assert decomposed not in lib  # no base e


def test_precomposed_base_keeps_its_mark():
    # ç is c + combining cedilla in NFD; the cedilla is not a diacritic
    for label in ('ç', 'ç'):
        assert LIBRARY[label].descriptors['base'] == 'ç'
    assert LIBRARY['ç'].features['front'] == '+'


def test_labels_that_do_not_follow_are_rejected():
    assert 'g' not in LIBRARY  # keyboard g U+0067 is not a base sound
    assert 'a\u0329' not in LIBRARY  # syllabic mark goes on consonants only
    assert 'ɾ̃' in LIBRARY  # nasal mark on any segment
    assert 'nt' not in LIBRARY  # consonant sequence
    assert 'aʲ' not in LIBRARY  # unknown diacritic
    with pytest.raises(ValueError):
        LIBRARY.phone('nt')


def test_non_speech_labels():
    assert LIBRARY['(..)'].category == 'non-speech'
    assert LIBRARY['(..)'].features is None


def test_library_phones_are_language_neutral():
    for label in ipa_inventory['nld']:
        phone = LIBRARY[label]
        assert phone.is_library_phone and not phone.refinements


@pytest.mark.parametrize('ipa,syllabic', [
    ('ɐ̯', False), ('ɐ', True), ('aɪ', True), ('n', False), ('n̩', True)])
def test_syllabic_comes_from_features(ipa, syllabic):
    assert small_library()[ipa].syllabic is syllabic


def test_r_and_uvular_trill_differ_only_in_place():
    lib = small_library()
    r, uvular = lib['r'].features, lib['ʀ'].features
    place = {'coronal', 'anterior', 'distributed', 'dorsal', 'high', 'low',
        'front', 'back'}
    assert set(r.differs(uvular)) <= place
    covering = lib['r'].in_language('deu', unspecified=sorted(place))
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


def test_library_checks_its_tables():
    lib = small_library()
    with pytest.raises(ValueError):
        IPALibrary({'a': lib.consonants['n']}, lib.vowels, {})
    with pytest.raises(ValueError):
        IPALibrary(lib.consonants, {'e': {'height': 'high',
            'backness': 'front', 'rounding': 'unrounded'}}, {})
    with pytest.raises(ValueError):
        IPALibrary(lib.consonants, lib.vowels, {'ː': {'name': 'long',
            'applies_to': 'both', 'descriptor': 'length', 'value': 'long'}})


def test_tense_is_set_by_the_language():
    for label in ('a', 'aː', 'i', 'ɛi', 'ɔː'):
        assert LIBRARY[label].features['tense'] == '0'
    free = LIBRARY['aː'].in_language('nld', tense='tense')
    assert free.features['tense'] == '+'
    assert free.refinements['tense'] == 'tense'
    assert LIBRARY['ɛi'].in_language('nld', tense='lax').features['tense'] \
        == '-'
    with pytest.raises(ValueError):
        LIBRARY['p'].in_language('nld', tense='lax')
    with pytest.raises(ValueError):
        LIBRARY['a'].in_language('nld', tense='free')


def test_exception_linking_r():
    # ʳ does not follow from parts: ɹ with optional yes
    library = ipa_library()
    r = library.phone('ʳ')
    assert r.category == 'consonant'
    assert r.descriptors['optional'] == 'yes'
    assert r.descriptors['base'] == 'ɹ'
    assert r.features == library.phone('ɹ').features


def test_rhotic_vowels_read_as_base_plus_hook():
    # ɚ ɝ have no Unicode decomposition; read as ə˞ ɜ˞
    for letter, base in (('ɚ', 'ə'), ('ɝ', 'ɜ')):
        phone = LIBRARY.phone(letter)
        assert phone.ipa == letter
        assert phone.descriptors['base'] == base
        assert phone.descriptors['rhotic'] == 'yes'
        assert phone.features == LIBRARY.phone(base).features
