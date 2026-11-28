'''Cross-check the library against PanPhon (dev dependency, test only).

The check is on library phones (phone.base): what the IPA symbol says,
not how a language uses it. Language sources (Booij for Dutch) inform a
language's refinements, not these values.

1. Every part of every language phone is a segment PanPhon knows: this
   stands in for diacritic conditions (which bases a mark may attach to).
2. Features agree with PanPhon's vectors, apart from conventions and the
   known differences below. A new difference fails the test: decide it,
   then fix our descriptors or add it here with a reason.

Conventions: we write 0 where a feature does not apply, PanPhon writes -;
PanPhon's lab on vowels means labial articulation, not rounding (we set
labial + on rounded vowels). PanPhon has no tense values for our purpose
(tense is set by the language) and features we lack (velaric, tones).
'''
import unicodedata

import pytest

from phone_mapper.language import language

panphon = pytest.importorskip('panphon')

NAMES = {'syl': 'syllabic', 'son': 'sonorant', 'cons': 'consonantal',
    'cont': 'continuant', 'delrel': 'delayed_release', 'lat': 'lateral',
    'nas': 'nasal', 'strid': 'strident', 'voi': 'voice',
    'sg': 'spread_glottis', 'cg': 'constricted_glottis', 'ant': 'anterior',
    'cor': 'coronal', 'distr': 'distributed', 'lab': 'labial', 'hi': 'high',
    'lo': 'low', 'back': 'back', 'round': 'round', 'long': 'long'}
SIGN = {1: '+', -1: '-', 0: '0'}
LANGUAGES = ('nld', 'deu')

# {ipa: {feature: (ours, panphon)}}, reviewed (German additions
#)
KNOWN = {
    # IPA a is open front; PanPhon makes it back
    'a': {'back': ('-', '+')},
    'aː': {'back': ('-', '+')},
    'ã': {'back': ('-', '+')},
    'ãː': {'back': ('-', '+')},
    # schwa and ɜ are central (front -, back -); PanPhon:
    # back
    'ə': {'back': ('-', '+')},
    'ɜː': {'back': ('-', '+')},
    # labials: anterior applies to coronals only (Hayes); PanPhon follows
    # SPE (labials anterior +)
    'b': {'anterior': ('0', '+')}, 'f': {'anterior': ('0', '+')},
    'm': {'anterior': ('0', '+')}, 'p': {'anterior': ('0', '+')},
    'v': {'anterior': ('0', '+')},
    'ʋ': {'anterior': ('0', '+')},
    'p͡f': {'anterior': ('0', '+')},
    # laryngeals: our rules (ported from phraser) give h, ɦ, ʔ consonantal
    # -, sonorant -, place features 0, h ɦ spread glottis +; PanPhon
    # differs; library question, to review with general sources
    # (library_review.md)
    'h': {'sonorant': ('-', '+'), 'consonantal': ('-', '+'),
        'spread_glottis': ('+', '-'), 'back': ('0', '+')},
    'ɦ': {'sonorant': ('-', '+'), 'consonantal': ('-', '+'),
        'spread_glottis': ('+', '-'), 'back': ('0', '+')},
    'ʔ': {'sonorant': ('-', '+'), 'back': ('0', '+')},
    # uvular fricative: strident only for sibilants (Hayes, per secondary
    # sources); SPE and PanPhon count uvulars strident (library_review.md)
    'ʁ': {'strident': ('-', '+')},
    # near-open vowels are low + (height rule, as æ); PanPhon gives ɐ low
    # -; open, provisional (library_review.md)
    'ɐ': {'low': ('+', '-')},
    'ɐ̯': {'low': ('+', '-')},
    # palatal lateral: our palatals are dorsal only; PanPhon also coronal
    # (laminal); open (library_review.md)
    'ʎ': {'coronal': ('-', '+'), 'distributed': ('0', '+')},
}


@pytest.fixture(scope='module')
def table():
    return panphon.FeatureTable()


def speech_phones():
    '''Yield the library phones the languages use.'''
    for id in LANGUAGES:
        for phone in language(id).phones.values():
            if phone.category != 'non-speech': yield phone.base


def nfc(text):
    return unicodedata.normalize('NFC', text)


def test_every_part_is_a_panphon_segment(table):
    unknown = []
    for phone in speech_phones():
        parts = phone.descriptors.get('components', phone.ipa).split()
        for part in parts:
            if [nfc(s) for s in table.ipa_segs(part)] != [part]:
                unknown.append((phone.ipa, part))
    assert unknown == []


def differences(phone, table):
    vector = table.fts(unicodedata.normalize('NFD', phone.ipa))
    result = {}
    for short, name in NAMES.items():
        ours, theirs = phone.features[name], SIGN[vector[short]]
        if ours == theirs: continue
        if ours == '0' and theirs == '-': continue
        if name == 'labial' and phone.category == 'vowel': continue
        result[name] = (ours, theirs)
    return result


def test_features_agree_with_panphon_apart_from_known(table):
    found = {}
    for phone in speech_phones():
        if phone.category == 'diphthong': continue
        diff = differences(phone, table)
        if diff: found[phone.ipa] = diff
    assert found == KNOWN
