'''Language, Alphabet and Mapping: the Dutch slice.'''
import pytest

from phone_mapper.celex_disc import disc_to_ipa, ipa_to_disc
from phone_mapper.inventory import ipa_inventory
from phone_mapper.language import Language, language
from phone_mapper.library import ipa_library
from phone_mapper.mapping import Alphabet, Mapping

NLD = language('nld')
UNATTESTED = set('aːi eːu iu oːi yu ãː õː ɔ̃ː ɛ̃ː'.split())


def test_dutch_celex_disc_tables_match_the_01_tables():
    assert NLD.table('celex_disc') == disc_to_ipa['nld']
    assert NLD.inverse('celex_disc') == ipa_to_disc['nld']


def test_dutch_phones_are_the_inventory():
    assert set(NLD.phones) == set(ipa_inventory['nld'])
    for phone in NLD.phones.values():
        assert phone.language == 'nld' and phone.base.is_library_phone


def test_bas_symbols_are_kept_but_not_attested():
    unattested = {ipa for ipa, p in NLD.phones.items() if not p.attested}
    assert unattested == UNATTESTED


def test_overrides_carry_source_and_reason():
    overrides = {m.label: m for m in NLD.overrides('celex_disc')}
    assert overrides['<'].source_ipa == 'ɒː'
    assert overrides['<'].phone.ipa == 'ɔː'
    assert all(m.reason for m in overrides.values())


def dutch(*ipas):
    library = ipa_library()
    return {ipa: library[ipa].in_language('nld') for ipa in ipas}


def test_language_rejects_two_main_labels_for_one_phone():
    phones = dutch('ɛi')
    alphabet = Alphabet('test', 'nld')
    rows = [Mapping(alphabet, 'K', phones['ɛi']),
        Mapping(alphabet, 'EI', phones['ɛi'])]
    with pytest.raises(ValueError):
        Language('nld', phones, {'test': rows})
    rows[1] = Mapping(alphabet, 'EI', phones['ɛi'], 'variant', 'K')
    nld = Language('nld', phones, {'test': rows})
    assert nld.table('test') == {'K': 'ɛi', 'EI': 'ɛi'}
    assert nld.inverse('test') == {'ɛi': 'K'}


def test_language_rejects_bad_variants_and_duplicates():
    phones = dutch('ɛi', 'œy')
    alphabet = Alphabet('test', 'nld')
    k = Mapping(alphabet, 'K', phones['ɛi'])
    with pytest.raises(ValueError):
        Language('nld', phones, {'test': [k, k]})
    wrong = Mapping(alphabet, 'L', phones['œy'], 'variant', 'K')
    with pytest.raises(ValueError):
        Language('nld', phones, {'test': [k, wrong]})


def test_mapping_guards():
    phones = dutch('ɔː')
    alphabet = Alphabet('test', 'nld')
    with pytest.raises(ValueError):
        Mapping(alphabet, '<', phones['ɔː'], kind='alias')
    with pytest.raises(ValueError):
        Mapping(alphabet, '<', phones['ɔː'], variant_of='O')
    with pytest.raises(ValueError):
        Mapping(alphabet, '<', phones['ɔː'], source_ipa='ɔː')
    with pytest.raises(ValueError):
        Mapping(Alphabet('test', 'deu'), '<', phones['ɔː'])
