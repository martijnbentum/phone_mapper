'''Relations, stage 1 (docs/design.md, Relations): files load, phones are
checked, unconditional relations are applied, conditional ones are not.'''
import pytest

from phone_mapper.language import language
from phone_mapper.relation import Relation, normalise

DEU = language('deu')
GB = language('eng-GB')
US = language('eng-US')


def test_files_load_per_direction():
    assert ('webmaus', 'celex') in DEU.relations
    assert ('celex', 'webmaus') in DEU.relations
    assert ('arpabet', 'eng-GB.celex') in US.relations
    assert ('celex', 'eng-US.arpabet') in GB.relations


def test_german_maus_to_celex():
    r = DEU.normalise('t e ʔ aː t ɐ'.split(), 'webmaus', 'celex')
    assert r.phones == 't eː aː t ə r'.split() and r.unmapped == []
    assert DEU.normalise(['ʔ', 'ɪ', 'ç'], 'webmaus', 'celex').phones == \
        ['ɪ', 'ç']
    assert DEU.normalise(['b', 'aː', 'x'], 'webmaus', 'celex').phones == \
        ['b', 'aː', 'ç']
    # affricate joins need a syllable: conditional, not applied in stage 1
    assert DEU.normalise(['p', 'f'], 'webmaus', 'celex').phones == ['p', 'f']


def test_conditional_relations_are_stored_not_applied():
    splits = [r for r in DEU.relations[('celex', 'webmaus')]
        if r.kind == 'split']
    assert all(r.conditional for r in splits)
    assert any('Kuhchen' in r.exceptions for r in splits)
    assert DEU.normalise(['ç'], 'celex', 'webmaus').phones == ['ç']


def test_english_linking_r_default_and_symbols():
    assert GB.normalise('f ɑː ð ə ʳ'.split(), 'celex', 'webmaus').phones \
        == 'f ɑː ð ə'.split()
    assert GB.normalise('p e t'.split(), 'webmaus', 'celex').phones == \
        'p ɛ t'.split()
    assert GB.normalise(['p', 'ɪə'], 'celex', 'eng-US.arpabet').phones == \
        ['p', 'ɪ', 'ɹ']
    r = US.normalise('b ʌ ɾ ə'.split(), 'arpabet', 'eng-GB.celex')
    assert r.phones == 'b ʌ t ə'.split() and r.unmapped == []


def test_unmapped_is_reported():
    r = DEU.normalise(['θ'], 'webmaus', 'celex')  # BAS English loan label
    assert r.unmapped == ['θ'] and r.phones == ['θ']


def test_roles_are_derived():
    assert DEU.role('r') == 'cover'
    assert DEU.role('ç') == 'allophone' and DEU.role('ʁ') == 'allophone'
    assert DEU.role('p') == 'phoneme'
    assert GB.role('ʳ') == 'marker'


def test_longest_match_first():
    rows = [Relation('a', 'b', ('p',), ('x',), 'symbol', reason='r'),
        Relation('a', 'b', ('p', 'f'), ('y',), 'sequence', reason='r')]
    assert normalise(['p', 'f', 'p'], rows, {'x', 'y'}).phones == ['y', 'x']


def test_a_relation_needs_known_phones(tmp_path):
    from phone_mapper.relation import read_relations
    folder = tmp_path / 'relations'
    folder.mkdir()
    (folder / 'a__b.tsv').write_text('from\tto\tkind\tcondition\texceptions'
        '\tsource\treason\nq\tz\tsymbol\t\t\t\twhy\n', encoding='utf-8')
    def check(source, phones, where):
        if 'q' in phones: raise ValueError(f'{where}: q unknown')
    with pytest.raises(ValueError):
        read_relations(tmp_path, check)
