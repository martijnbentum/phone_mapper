'''Per-language tables, inventories, notation, and snapshots.'''
import hashlib
import json
from pathlib import Path

import pytest

from phone_mapper import (arpabet, baldey, celex_disc, cgn, coolest,
    diphone, inventory, lexique, maus)
from phone_mapper.validate import language_tables, notation_problems

SNAPSHOTS = Path(__file__).parent / 'snapshots'
IPA_G = 'ɡ'
KEYBOARD_G = 'g'


def table_hashes(language):
    '''Return {table: sha256} of every table that defines a language.'''
    if language not in ('nld', 'deu', 'eng', 'fra'):
        raise KeyError(language)
    tables = {
        'maus': maus.maus_sampa_to_ipa[language],
        'inventory': {'labels': inventory.ipa_inventory[language],
            'aliases': inventory.ipa_aliases[language]},
    }
    if language in celex_disc.languages:
        tables['celex_disc'] = {key: getattr(celex_disc, key)[language]
            for key in ('disc_to_ipa', 'celex_to_ipa')}
    if language == 'fra':
        tables['lexique'] = lexique.lexique_to_ipa['fra']
    if language == 'nld':
        tables.update({'cgn': cgn.cgn_to_ipa,
            'baldey': baldey.baldey_to_ipa,
            'coolest': coolest.coolest_to_ipa,
            'diphone': diphone.to_ipa})
    if language == 'eng':
        tables['arpabet'] = {key: getattr(arpabet, key) for key in
            ('arpabet_to_ipa', 'arpabet_to_disc', 'disc_to_arpabet_nearest',
            'arpabet_to_disc_nearest')}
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
    ('w', 'ʋ'), ('i', 'i'), ('u', 'u'), ('y', 'y'), ('ui', 'œy'),
    ('Y', 'ʏ'), ('O:', 'ɔː'), ('EI', 'ɛi'), ('Ei', 'ɛi')])
def test_dutch_maus(symbol, ipa):
    assert maus.maus_sampa_to_ipa['nld'][symbol] == ipa


@pytest.mark.parametrize('disc,ipa', [
    ('w', 'ʋ'), ('}', 'ʏ'), ('<', 'ɔː'), ('_', 'd͡ʒ'), ('i', 'i'),
    ('!', 'iː'), ('(', 'yː')])
def test_dutch_celex(disc, ipa):
    assert celex_disc.disc_to_ipa['nld'][disc] == ipa


def test_dutch_zone_vowel_is_open_mid():
    assert cgn.cgn_to_ipa['O:'] == 'ɔː'
    assert celex_disc.celex_to_ipa['nld']['O:'] == 'ɔː'  # zone [zO:] (guide p. 3-27)


def test_dutch_celex_tables_are_exact_inverses():
    for forward, inverse in (('disc_to_ipa', 'ipa_to_disc'),
            ('celex_to_ipa', 'ipa_to_celex')):
        table = getattr(celex_disc, forward)['nld']
        back = getattr(celex_disc, inverse)['nld']
        assert {ipa: symbol for symbol, ipa in table.items()} == back


# ── German review decisions (2026-11): CELEX ──────────────────────────────

@pytest.mark.parametrize('disc,ipa', [
    ('g', IPA_G), ('w', 'w'), ('r', 'r'), ('x', 'x'), ('/', 'œ'),
    ('U', 'ʊ'), ('+', 'p͡f'), ('=', 't͡s'), ('J', 't͡ʃ'), ('_', 'd͡ʒ'),
    ('W', 'aɪ'), ('2', 'aɪ'), ('B', 'aʊ'), ('6', 'aʊ'), ('X', 'ɔʏ'),
    ('4', 'ɔɪ'), ('1', 'eɪ')])
def test_german_celex_disc(disc, ipa):
    assert celex_disc.disc_to_ipa['deu'][disc] == ipa


@pytest.mark.parametrize('celex,ipa', [
    ('Q', 'œ'), ('U', 'ʊ'), ('pf', 'p͡f'), ('ai', 'aɪ'), ('aI', 'aɪ'),
    ('Oy', 'ɔʏ'), ('Q~:', 'œ̃ː')])
def test_german_celex_tokens_follow_the_guide(celex, ipa):
    assert celex_disc.celex_to_ipa['deu'][celex] == ipa


def test_german_loan_diphthongs_merge_into_native_ones():
    assert celex_disc.ipa_to_disc['deu']['aɪ'] == 'W'
    assert celex_disc.ipa_to_disc['deu']['aʊ'] == 'B'
    assert celex_disc.ipa_to_celex['deu']['aɪ'] == 'ai'
    assert celex_disc.ipa_to_celex['deu']['aʊ'] == 'au'


def test_german_celex_tables_are_inverses_apart_from_merges():
    merged = {'disc_to_ipa': {'2', '6'}, 'celex_to_ipa': {'aI', 'aU'}}
    for forward, inverse in (('disc_to_ipa', 'ipa_to_disc'),
            ('celex_to_ipa', 'ipa_to_celex')):
        table = getattr(celex_disc, forward)['deu']
        back = getattr(celex_disc, inverse)['deu']
        assert {ipa: symbol for symbol, ipa in table.items()
            if symbol not in merged[forward]} == back


def test_german_celex_labels_follow_notation_rules():
    for ipa in celex_disc.disc_to_ipa['deu'].values():
        assert notation_problems(ipa) == [], ipa



@pytest.mark.parametrize('symbol,ipa', [
    ('g', IPA_G), ('pf', 'p͡f'), ('ts', 't͡s'), ('tS', 't͡ʃ'), ('dZ', 'd͡ʒ'),
    ('aI', 'aɪ'), ('aU', 'aʊ'), ('OY', 'ɔʏ')])
def test_german_maus(symbol, ipa):
    assert maus.maus_sampa_to_ipa['deu'][symbol] == ipa


def test_german_labels_have_definitions():
    from phone_mapper import ipa_to_definition
    pauses = {'(.)', '(..)', '(...)'}
    labels = set(celex_disc.disc_to_ipa['deu'].values())
    labels |= set(maus.maus_sampa_to_ipa['deu'].values()) - pauses
    assert labels - set(ipa_to_definition) == set()


def test_german_example_words_cover_the_celex_labels():
    from phone_mapper import ipa_to_example_words
    words = ipa_to_example_words['deu']
    assert set(words) == set(celex_disc.disc_to_ipa['deu'].values())
    assert words['aɪ'] == 'weit' and words['aʊ'] == 'Haut'


# ── English review decisions (2026-11): CELEX ─────────────────────────────

@pytest.mark.parametrize('disc,ipa', [
    ('g', IPA_G), ('w', 'w'), ('r', 'ɹ'), ('R', 'ʳ'), ('J', 't͡ʃ'),
    ('_', 'd͡ʒ'), ('2', 'aɪ'), ('Q', 'ɒ'), ('U', 'ʊ'), ('c', 'æ̃'),
    ('5', 'əʊ'), ('x', 'x'), ('C', 'ŋ̩'), ('P', 'l̩')])
def test_english_celex_disc(disc, ipa):
    assert celex_disc.disc_to_ipa['eng'][disc] == ipa


@pytest.mark.parametrize('celex,ipa', [
    ('O', 'ɒ'), ('O:', 'ɔː'), ('U', 'ʊ'), ('r*', 'ʳ'), ('&~', 'æ̃'),
    ('tS', 't͡ʃ')])
def test_english_celex_tokens_follow_the_guide(celex, ipa):
    assert celex_disc.celex_to_ipa['eng'][celex] == ipa


def test_english_celex_tables_are_exact_inverses():
    for forward, inverse in (('disc_to_ipa', 'ipa_to_disc'),
            ('celex_to_ipa', 'ipa_to_celex')):
        table = getattr(celex_disc, forward)['eng']
        back = getattr(celex_disc, inverse)['eng']
        assert {ipa: symbol for symbol, ipa in table.items()} == back
    for ipa in celex_disc.disc_to_ipa['eng'].values():
        assert notation_problems(ipa) == [], ipa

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
    assert inventory.normalize('ʉ', 'nld') == 'ʏ'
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


def test_german_inventory_types_and_aliases():
    labels = inventory.ipa_inventory['deu']
    assert labels['ɐ̯'] == 'non-syllabic vowel'
    assert labels['ɐ'] == 'vowel'
    assert labels['aɪ'] == 'diphthong' and labels['p͡f'] == 'consonant'
    assert {'ʀ', 'ʎ', 'ʁ', 'r'} <= set(labels)
    for alias, label in (('g', IPA_G), ('pf', 'p͡f'), ('tʃ', 't͡ʃ'),
            ('ai', 'aɪ'), ('au', 'aʊ'), ('ɔy', 'ɔʏ'), ('ɑɪ', 'aɪ'),
            ('ʋ', 'w')):
        assert inventory.normalize(alias, 'deu') == label


def test_english_inventory_types_and_aliases():
    labels = inventory.ipa_inventory['eng']
    assert labels['ʳ'] == 'consonant' and labels['ɹ'] == 'consonant'
    assert labels['aɪ'] == 'diphthong' and labels['ə̃'] == 'vowel'
    assert 'r' not in labels
    for alias, label in (('g', IPA_G), ('tʃ', 't͡ʃ'), ('r', 'ɹ'),
            ('*', 'ʳ'), ('ɑɪ', 'aɪ'), ('ai', 'aɪ'), ('ʋ', 'w')):
        assert inventory.normalize(alias, 'eng') == label


def test_english_example_words_cover_the_celex_labels():
    from phone_mapper import ipa_to_example_words
    words = ipa_to_example_words['eng']
    assert set(words) == set(celex_disc.disc_to_ipa['eng'].values())
    assert words['ɹ'] == 'rat' and words['ʳ'] == 'father'


# ── French: Lexique 3.83 phon (review) ───────────────────────

@pytest.mark.parametrize('symbol, ipa', [('N', 'ɲ'), ('G', 'ŋ'),
    ('@', 'ɑ̃'), ('°', 'ə'), ('8', 'ɥ'), ('5', 'ɛ̃'), ('1', 'œ̃'),
    ('§', 'ɔ̃'), ('R', 'ʁ'), ('g', IPA_G), ('x', 'x')])
def test_french_lexique(symbol, ipa):
    assert lexique.lexique_to_ipa['fra'][symbol] == ipa


def test_french_lexique_tables_are_exact_inverses():
    forward = lexique.lexique_to_ipa['fra']
    back = lexique.ipa_to_lexique['fra']
    assert {ipa: s for s, ipa in forward.items()} == back


def test_french_lexique_matches_maus_labels():
    lexique_labels = set(lexique.lexique_to_ipa['fra'].values())
    maus_labels = set(maus.maus_sampa_to_ipa['fra'].values())
    assert lexique_labels - maus_labels == {'x'}


def test_french_inventory_types_and_aliases():
    labels = inventory.ipa_inventory['fra']
    assert labels['ɥ'] == 'consonant' and labels['œ̃'] == 'vowel'
    assert inventory.normalize('g', 'fra') == IPA_G


def test_french_example_words_cover_the_lexique_labels():
    from phone_mapper import ipa_to_example_words
    words = ipa_to_example_words['fra']
    assert set(words) == set(lexique.lexique_to_ipa['fra'].values())
    assert words['ɲ'] == 'agneau' and words['ɑ̃'] == 'chanter'


# ── snapshots: reviewed languages must not change by accident ─────────────
# A deliberate change updates tests/snapshots/<iso>.json in the same commit:
#     .venv/bin/python -c "from tests.test_languages import write_snapshot;
#         write_snapshot('nld')"

def write_snapshot(language):
    path = SNAPSHOTS / f'{language}.json'
    path.write_text(json.dumps(table_hashes(language), indent=1) + '\n')


@pytest.mark.parametrize('language', ['nld', 'deu', 'eng', 'fra'])
def test_reviewed_language_snapshot(language):
    expected = json.loads((SNAPSHOTS / f'{language}.json').read_text())
    assert table_hashes(language) == expected
