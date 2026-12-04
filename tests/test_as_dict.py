'''Phone.as_dict: plain data for every phone, JSON-serialisable.'''
import json

from phone_mapper.features import FEATURE_ORDER
from phone_mapper.language import language
from phone_mapper.library import ipa_library

LANGUAGES = ('nld', 'deu', 'eng-GB', 'eng-US', 'eng-AU', 'eng-NZ', 'eng-SC',
    'fra', 'ita', 'spa')
KEYS = ['ipa', 'language', 'category', 'status', 'descriptors', 'features',
    'scales', 'parts', 'refinements']
REFINEMENT_KEYS = ['tense', 'unspecified', 'adaptations', 'note']


def test_every_phone_round_trips_through_json():
    for id in LANGUAGES:
        for phone in language(id).phones.values():
            d = phone.as_dict()
            assert list(d) == KEYS, phone
            assert list(d['refinements']) == REFINEMENT_KEYS, phone
            assert json.loads(json.dumps(d, ensure_ascii=False)) == d, phone


def test_features_follow_feature_order():
    d = language('nld').phones['p'].as_dict()
    assert list(d['features']) == list(FEATURE_ORDER)
    assert d['features']['voice'] == '-'


def test_diphthong_has_parts_and_part_scales():
    d = language('nld').phones['ɛi'].as_dict()
    assert d['parts'] == ['ɛ', 'i']
    assert [p['height'] for p in d['scales']['parts']] == [5, 1]


def test_cover_lists_unspecified_and_keeps_open_descriptors():
    d = language('nld').phones['r'].as_dict()
    assert d['descriptors']['place'] is None
    assert 'trill' in d['refinements']['unspecified']
    assert d['features']['trill'] == '0'


def test_adaptation_keeps_source_and_reason():
    d = language('spa').phones['β'].as_dict()
    adaptation, = d['refinements']['adaptations']
    assert adaptation['feature'] == 'manner'
    assert adaptation['value'] == 'approximant'
    assert adaptation['source'] and adaptation['reason']


def test_non_speech_has_no_views():
    d = language('nld').phones['(..)'].as_dict()
    assert d['features'] is None and d['scales'] is None


def test_library_phone_has_no_language_or_refinements():
    d = ipa_library()['a'].as_dict()
    assert d['language'] is None and d['status'] == ''
    assert d['refinements'] == {'tense': '', 'unspecified': [],
        'adaptations': [], 'note': ''}
