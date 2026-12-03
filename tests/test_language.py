'''Language, Alphabet and Mapping: the Dutch slice.'''
import pytest

from phone_mapper.celex_disc import (celex_to_ipa, disc_to_ipa, ipa_to_celex,
    ipa_to_disc)
from phone_mapper.inventory import ipa_inventory
from phone_mapper.language import Language, language
from phone_mapper.library import ipa_library
from phone_mapper.maus import maus_sampa_to_ipa, ipa_to_maus_sampa
from phone_mapper.mapping import Alphabet, Mapping
from phone_mapper.phone import Adaptation

NLD = language('nld')
# deliberate changes from the 0.1 Dutch tables: {0.1 label: 0.2 phone}
CHANGED = {'h': 'ɦ'}  # Dutch h is voiced (Booij, Gussenhoven)


# BAS vowel + glide labels: sequences, not Dutch phones
SEQUENCES = {'a:i': 'aː j', 'o:i': 'oː j', 'e:u': 'eː ʋ', 'iu': 'i ʋ',
    'yu': 'y ʋ'}
DROPPED = {'aːi', 'oːi', 'eːu', 'iu', 'yu',
    'æ̃', 'ɑ̃ː', 'ɒ̃ː'}  # CGN nasals: the rationale gives ɛ̃ ɑ̃ ɔ̃
# WebMAUS: the G2P writes 9: for the native eu
WEBMAUS_CHANGED = {'9:': 'øː'}


def changed(label):
    return CHANGED.get(label, label)


def test_dutch_celex_disc_tables_match_the_01_tables_apart_from_changes():
    expected = {disc: changed(ipa) for disc, ipa in disc_to_ipa['nld'].items()}
    assert NLD.celex_disc.table() == expected
    inverse = {changed(ipa): disc for ipa, disc in ipa_to_disc['nld'].items()}
    assert NLD.celex_disc.inverse() == inverse


def test_dutch_celex_clx_tables_match_the_01_tables_apart_from_changes():
    expected = {clx: changed(ipa) for clx, ipa in celex_to_ipa['nld'].items()}
    assert NLD.celex_clx.table() == expected
    inverse = {changed(ipa): clx for ipa, clx in ipa_to_celex['nld'].items()}
    assert NLD.celex_clx.inverse() == inverse
    assert NLD.celex_clx.to_ipa('O:') == 'ɔː'  # zone [zO:] (guide p. 3-27)


def test_dutch_cgn_and_diphone_match_01_apart_from_changes():
    from phone_mapper.cgn import cgn_to_ipa, ipa_to_cgn
    from phone_mapper import diphone
    # nasal vowels from the CGN rationale (p. 13; 0.1 borrowed CELEX's)
    nasal = {'E~': 'ɛ̃', 'A~': 'ɑ̃', 'O~': 'ɔ̃'}
    added = {'J': 'ɲ'}  # in the CGN protocol and data, missing from 0.1
    assert NLD.cgn_sampa.table() == {k: nasal.get(k) or changed(v)
        for k, v in cgn_to_ipa.items()} | added
    assert NLD.cgn_sampa.inverse() == {nasal.get(v) or changed(k): v
        for k, v in ipa_to_cgn.items()} | {v: k for k, v in added.items()}
    assert NLD.diphone_codes.table() == {k: changed(v) for k, v in
        diphone.to_ipa.items()}
    assert NLD.diphone_codes.from_ipa('d͡ʒ') == 'dj'


def test_dutch_baldey_matches_its_textgrids():
    from phone_mapper.baldey import baldey_to_ipa
    table = NLD.baldey_sampa.table()
    # 0.1 labels that never occur in the 5,541 BALDEY TextGrids
    assert set(baldey_to_ipa) - set(table) == {'Ei', 'Au', '2', 'S'}
    assert table['T'] == 'øː' and baldey_to_ipa['T'] == 'θ'  # eu (teubel)
    for label, ipa in table.items():
        if label != 'T': assert ipa == changed(baldey_to_ipa[label])
    assert NLD.baldey_sampa.from_ipa('ɛi') == 'E+'


def test_dutch_webmaus_sampa_matches_01_apart_from_changes():
    expected = {}
    for label, ipa in maus_sampa_to_ipa['nld'].items():
        expected[label] = SEQUENCES.get(label) or WEBMAUS_CHANGED.get(label) \
            or changed(ipa)
    assert NLD.webmaus_sampa.table() == expected
    inverse = NLD.webmaus_sampa.inverse()
    # main labels: what the G2P writes (0.1 took BAS table order)
    assert inverse['œy'] == '9y' and ipa_to_maus_sampa['nld']['œy'] == 'ui'
    assert inverse['ɛi'] == 'Ei' and inverse['øː'] == '9:'
    assert 'œː' not in inverse and 'aː j' not in inverse


def test_webmaus_sequences_and_ipa_alphabet():
    assert NLD.webmaus_sampa.to_ipa('a:i') == 'aː j'
    assert [p.ipa for p in NLD.webmaus_sampa.phone('a:i')] == ['aː', 'j']
    ipa = NLD.webmaus_ipa
    assert ipa.to_ipa('w') == 'ʋ' and ipa.to_ipa('h') == 'ɦ'
    assert ipa.to_ipa('ui') == 'œy' and ipa.to_ipa('oːi') == 'oː j'
    assert ipa.to_ipa('œː') == 'øː'
    assert ipa.to_ipa('a\u0303ː') == 'ãː'  # NFD input, NFC label
    assert {m.label for m in ipa.overrides()} == {'oːi', 'eːu', 'aːi', 'yu',
        'iu', 'ui', 'ɛɪ', 'œː', 'w', 'h'}
    with pytest.raises(ValueError):  # several phones need kind sequence
        Mapping('x_ipa', 'aːi', tuple(dutch('aː', 'j').values()))


def test_public_api():
    import phone_mapper
    nld = phone_mapper.language('nld')
    assert nld is NLD and nld.celex_disc.to_ipa('K') == 'ɛi'
    assert phone_mapper.report('nld').warnings == ()
    with pytest.raises(ValueError, match='not a 0.2 language yet'):
        phone_mapper.language('eng')
    assert phone_mapper.disc_to_ipa  # 0.1 names stay


def test_dutch_examples():
    e = NLD.example('ɦ')
    assert (e.word, e.ipa) == ('had', 'ɦ ɑ t')
    assert repr(e) == "Example('had', '[ɦ] ɑ t')"
    assert NLD.example('ʏ').marked() == 'p [ʏ] t'  # put: target only
    lines = repr(NLD.example_table()).splitlines()
    assert lines[0].split() == ['phone', 'word', 'transcription']
    assert 'had' in dict(line.split()[:2] for line in lines[1:]).values()
    assert e.in_alphabet('webmaus_sampa') == 'h A t'
    assert e.in_alphabet('cgn_sampa') == 'h A t'
    assert [x.word for x in NLD.examples('ɦ')] == ['had', 'geheel']
    table = NLD.example_table()
    assert table['ʏ'] == 'put' and table['ɲ'] == 'oranje'
    assert table['ʔ'] == 'beamen' and table['iː'] == 'analyse'
    with pytest.raises(KeyError):
        NLD.example('θ')  # undescribed: no example needed
    with pytest.raises(KeyError):  # no CELEX label for ʔ
        NLD.example('ʔ').in_alphabet('celex_disc')


def test_example_guards():
    lang = Language('nld', dutch('ɛi', 'k'), [])
    with pytest.raises(ValueError):
        lang.add_example('wijk', 'ʋ ɛi k', 'ɛi', 'test')  # ʋ not a phone
    with pytest.raises(ValueError):
        lang.add_example('kei', 'k ɛi', 'k ɛi ɛi x', 'test')
    with pytest.raises(ValueError):
        lang.add_example('kei', 'k ɛi', 'ɛi', '')  # no source
    lang.add_example('kei', 'k ɛi', 'ɛi', 'test')
    assert lang.example_table() == {'ɛi': 'kei'}
    assert repr(lang.example_table()).splitlines()[1].split() == [
        'ɛi', 'kei', 'k', '[ɛi]']


def test_alphabet_calls():
    assert NLD.celex_disc.to_ipa('K') == 'ɛi'
    assert NLD.celex_disc.from_ipa('ɛi') == 'K'
    assert NLD.celex_disc.phone('K') is NLD.phones['ɛi']
    with pytest.raises(KeyError):
        NLD.celex_disc.to_ipa('ɛi')
    with pytest.raises(AttributeError):
        NLD.webmaus_klingon


def test_dutch_phones_are_the_inventory():
    expected = {changed(ipa) for ipa in ipa_inventory['nld']} - DROPPED
    assert set(NLD.phones) == expected
    for phone in NLD.phones.values():
        assert phone.language == 'nld' and phone.base.is_library_phone


def test_overrides_carry_source_and_reason():
    overrides = {m.label: m for m in NLD.celex_disc.overrides()}
    assert overrides['<'].source_ipa == 'ɒː'
    assert overrides['<'].phone.ipa == 'ɔː'
    assert all(m.reason for m in overrides.values())


def test_dutch_r_is_a_cover():
    r = NLD.phones['r']
    place = ('coronal', 'anterior', 'distributed', 'dorsal', 'high', 'low',
        'back')
    assert all(r.features[name] == '0' for name in place)
    assert r.base.features['coronal'] == '+'  # the library r is alveolar
    assert NLD.celex_disc.to_ipa('r') == 'r'
    assert {m.label for m in NLD.celex_disc.overrides()} >= {'r'}


def test_dutch_dorsal_fricatives_are_covers():
    for ipa in ('x', 'ɣ'):
        phone = NLD.phones[ipa]
        assert phone.features['dorsal'] == '+'
        assert all(phone.features[n] == '0' for n in ('high', 'front', 'back'))
        assert phone.base.features['high'] == '+'  # the library x ɣ are velar
        # the cover leaves the place descriptor open too
        assert phone.descriptors['place'] is None
        assert phone.base.descriptors['place'] == 'velar'
        assert phone.scales['place'] is None
    assert NLD.celex_disc.to_ipa('x') == 'x'


def test_dutch_native_vowels_tense_and_status():
    lax, tense = set('ɪ ɛ ɑ ɔ ʏ'.split()), set('i y u eː øː aː oː'.split())
    diphthongs = set('ɛi œy ɑu'.split())
    for ipa in lax | tense | diphthongs | {'ə'}:
        assert NLD.phones[ipa].status == 'core'
    assert {i for i in lax if NLD.phones[i].features['tense'] == '-'} == lax
    assert {i for i in tense if NLD.phones[i].features['tense'] == '+'} == tense
    # no source classifies these as tense or lax: left unspecified
    assert NLD.phones['ə'].features['tense'] == '0'  # reduced: neither set
    for ipa in diphthongs:
        assert NLD.phones[ipa].features['tense'] == '0'
    for ipa in 'iː yː ɛː œː ɔː'.split():  # loans, a separate set
        assert NLD.phones[ipa].status == 'marginal'
        assert NLD.phones[ipa].features['tense'] == '0'


def test_every_dutch_speech_phone_has_a_status():
    missing = [ipa for ipa, p in NLD.phones.items()
        if p.category != 'non-speech' and not p.status]
    assert missing == []
    assert NLD.phones['ʔ'].status == 'marginal'
    assert NLD.phones['θ'].status == 'undescribed'


def test_dutch_aa_is_not_adapted():
    # Booij's back /a/ was adapted, then dropped: Dutch aː
    # keeps the library features of a U+0061 (open front)
    a = NLD.phones['aː']
    assert a.features['back'] == '-' and a.features['front'] == '+'
    assert 'adaptations' not in a.refinements
    assert 'Booij' in a.refinements['note']


def test_adaptation_and_status_guards():
    library = ipa_library()
    with pytest.raises(ValueError):
        Adaptation('back', '+', '', 'no source')
    with pytest.raises(ValueError):
        Adaptation('back', 'yes', 'Booij', 'bad value')
    back = Adaptation('back', '+', 'Booij', 'patterns as back')
    with pytest.raises(ValueError):
        library['aː'].in_language('nld', adaptations=[back, back])
    with pytest.raises(ValueError):
        library['aː'].in_language('nld', status='common')


def dutch(*ipas):
    library = ipa_library()
    return {ipa: library[ipa].in_language('nld') for ipa in ipas}


def test_ipa_alphabet_override_is_the_label():
    phones = dutch('ʋ', 'n')
    webmaus = Alphabet('webmaus_ipa', 'nld', [
        Mapping('webmaus_ipa', 'w', phones['ʋ'], reason='labiodental'),
        Mapping('webmaus_ipa', 'n', phones['n'])])
    assert webmaus.to_ipa('w') == 'ʋ'
    assert [m.label for m in webmaus.overrides()] == ['w']
    with pytest.raises(ValueError):
        Alphabet('webmaus_ipa', 'nld', [Mapping('webmaus_ipa', 'w',
            phones['ʋ'], source_ipa='w')])


def test_alphabet_rejects_two_main_labels_for_one_phone():
    phones = dutch('ɛi')
    rows = [Mapping('test_disc', 'K', phones['ɛi']),
        Mapping('test_disc', 'EI', phones['ɛi'])]
    with pytest.raises(ValueError):
        Alphabet('test_disc', 'nld', rows)
    rows[1] = Mapping('test_disc', 'EI', phones['ɛi'], 'variant', 'K')
    alphabet = Alphabet('test_disc', 'nld', rows)
    assert alphabet.table() == {'K': 'ɛi', 'EI': 'ɛi'}
    assert alphabet.inverse() == {'ɛi': 'K'}
    nld = Language('nld', phones, [alphabet])
    assert nld.test_disc.from_ipa('ɛi') == 'K'


def test_alphabet_rejects_bad_variants_and_duplicates():
    phones = dutch('ɛi', 'œy')
    k = Mapping('test_disc', 'K', phones['ɛi'])
    with pytest.raises(ValueError):
        Alphabet('test_disc', 'nld', [k, k])
    wrong = Mapping('test_disc', 'L', phones['œy'], 'variant', 'K')
    with pytest.raises(ValueError):
        Alphabet('test_disc', 'nld', [k, wrong])


def test_language_rejects_foreign_phones_and_bad_names():
    phones = dutch('ɛi')
    other = dutch('ɛi')  # equal label, but not this language's Phone
    alphabet = Alphabet('test_disc', 'nld',
        [Mapping('test_disc', 'K', other['ɛi'])])
    with pytest.raises(ValueError):
        Language('nld', phones, [alphabet])
    clash = Alphabet('load', 'nld', [Mapping('load', 'K', phones['ɛi'])])
    with pytest.raises(ValueError):
        Language('nld', phones, [clash])


def test_mapping_guards():
    phones = dutch('ɔː')
    with pytest.raises(ValueError):
        Mapping('test_disc', '<', phones['ɔː'], kind='alias')
    with pytest.raises(ValueError):
        Mapping('test_disc', '<', phones['ɔː'], variant_of='O')
    with pytest.raises(ValueError):
        Mapping('test_disc', '<', phones['ɔː'], source_ipa='ɔː')
    with pytest.raises(ValueError):
        Alphabet('test_disc', 'deu', [Mapping('test_disc', '<',
            phones['ɔː'])])


def test_dutch_cover_r_leaves_tap_and_trill_open():
    f = NLD.phones['r'].features
    assert f['tap'] == f['trill'] == '0'
