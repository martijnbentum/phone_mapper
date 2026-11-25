'''Per-language tables, inventories, notation, and snapshots.'''
import hashlib
import json
from pathlib import Path

import pytest

from phone_mapper import (baldey, celex_disc, cgn, coolest, diphone,
    inventory, maus)
from phone_mapper.validate import language_tables, notation_problems

SNAPSHOTS = Path(__file__).parent / 'snapshots'
IPA_G = 'ɡ'
KEYBOARD_G = 'g'


def table_hashes(language):
    '''Return {table: sha256} of every table that defines a language.'''
    if language != 'nld':
        raise KeyError(language)
    tables = {
        'celex_disc': {key: getattr(celex_disc, key)['nld'] for key in
            ('disc_to_ipa', 'celex_to_ipa')},
        'cgn': cgn.cgn_to_ipa,
        'baldey': baldey.baldey_to_ipa,
        'coolest': coolest.coolest_to_ipa,
        'diphone': diphone.to_ipa,
        'maus': maus.maus_sampa_to_ipa['nld'],
        'inventory': {'labels': inventory.ipa_inventory['nld'],
            'aliases': inventory.ipa_aliases['nld']},
    }
    return {name: hashlib.sha256(json.dumps(table, ensure_ascii=False,
        sort_keys=True).encode()).hexdigest() for name, table in tables.items()}


# ── Dutch review decisions (2026-11) ──────────────────────────────────────

def test_dutch_g_is_ipa_g_everywhere():
    assert celex_disc.disc_to_ipa['nld']['g'] == IPA_G
    assert cgn.cgn_to_ipa['g'] == IPA_G
    assert baldey.baldey_to_ipa['g'] == IPA_G
    assert coolest.coolest_to_ipa['g'] == IPA_G
    assert maus.maus_sampa_to_ipa['nld']['g'] == IPA_G
    assert diphone.to_ipa['g'] == IPA_G


@pytest.mark.parametrize('symbol,ipa', [
    ('w', 'ʋ'), ('i', 'iː'), ('u', 'uː'), ('y', 'yː'), ('ui', 'œy'),
    ('Y', 'ʉ'), ('O:', 'ɔː'), ('EI', 'ɛi'), ('Ei', 'ɛi')])
def test_dutch_maus_follows_legacy(symbol, ipa):
    assert maus.maus_sampa_to_ipa['nld'][symbol] == ipa


@pytest.mark.parametrize('disc,ipa', [
    ('w', 'ʋ'), ('}', 'ʉ'), ('<', 'ɔː'), ('_', 'd͡ʒ'), ('i', 'iː'),
    ('!', 'iːː')])
def test_dutch_celex(disc, ipa):
    assert celex_disc.disc_to_ipa['nld'][disc] == ipa


def test_dutch_zone_vowel_is_open_mid():
    assert cgn.cgn_to_ipa['O:'] == 'ɔː'
    assert celex_disc.celex_to_ipa['nld']['Q:'] == 'ɔː'


def test_dutch_celex_tables_are_exact_inverses():
    for forward, inverse in (('disc_to_ipa', 'ipa_to_disc'),
            ('celex_to_ipa', 'ipa_to_celex')):
        table = getattr(celex_disc, forward)['nld']
        back = getattr(celex_disc, inverse)['nld']
        assert {ipa: symbol for symbol, ipa in table.items()} == back


# ── inventories ───────────────────────────────────────────────────────────

@pytest.mark.parametrize('language', inventory.languages)
def test_tables_stay_inside_their_inventory(language):
    labels = set(inventory.ipa_inventory[language])
    for table, produced in language_tables(language).items():
        assert produced <= labels, table


@pytest.mark.parametrize('language', inventory.languages)
def test_inventory_notation(language):
    for label in inventory.ipa_inventory[language]:
        assert notation_problems(label) == [], label


def test_normalize_maps_dutch_aliases():
    assert inventory.normalize(KEYBOARD_G, 'nld') == IPA_G
    assert inventory.normalize('ʏ', 'nld') == 'ʉ'
    assert inventory.normalize('ui', 'nld') == 'œy'
    assert inventory.normalize('ʋ', 'nld') == 'ʋ'


def test_normalize_rejects_unknown_labels_and_languages():
    with pytest.raises(ValueError):
        inventory.normalize('ʁ', 'nld')
    with pytest.raises(KeyError):
        inventory.normalize('a', 'xxx')


def test_notation_rules():
    assert notation_problems(IPA_G) == []
    assert notation_problems(KEYBOARD_G)
    assert notation_problems('tʃ')
    assert notation_problems('t͡ʃ') == []


# ── snapshots: reviewed languages must not change by accident ─────────────
# A deliberate change updates tests/snapshots/<iso>.json in the same commit:
#     .venv/bin/python -c "from tests.test_languages import write_snapshot;
#         write_snapshot('nld')"

def write_snapshot(language):
    path = SNAPSHOTS / f'{language}.json'
    path.write_text(json.dumps(table_hashes(language), indent=1) + '\n')


@pytest.mark.parametrize('language', ['nld'])
def test_reviewed_language_snapshot(language):
    expected = json.loads((SNAPSHOTS / f'{language}.json').read_text())
    assert table_hashes(language) == expected
