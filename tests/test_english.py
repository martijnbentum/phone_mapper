'''English (eng-GB) in 0.2: phones and alphabets against the 0.1 tables.'''
from pathlib import Path

from phone_mapper.celex_disc import (celex_to_ipa, disc_to_ipa, ipa_to_celex,
    ipa_to_disc)
from phone_mapper.language import language
from phone_mapper.arpabet import arpabet_to_ipa, ipa_to_arpabet
from phone_mapper.maus import maus_sampa_to_ipa

GB = language('eng-GB')
US = language('eng-US')
MAPS = Path(__file__).resolve().parents[1] / 'data_sources' / 'maus'


def bas_labels(variety):
    path = MAPS / f'maus_english_{variety}_phoneme_map.txt'
    return [line.split('\t')[0] for line in path.read_text().splitlines()
        if line.strip() and not line.startswith(('%', 'MAUS\t'))]


def test_gb_celex_tables_match_01():
    assert GB.celex_disc.table() == disc_to_ipa['eng']
    assert GB.celex_disc.inverse() == ipa_to_disc['eng']
    assert GB.celex_clx.table() == celex_to_ipa['eng']
    assert GB.celex_clx.inverse() == ipa_to_celex['eng']
    assert GB.celex_disc.to_ipa('r') == 'ɹ'
    assert GB.celex_disc.to_ipa('R') == 'ʳ'  # linking r marker


def test_gb_webmaus_sampa_is_the_gb_part_of_01():
    labels = bas_labels('gb')
    assert set(GB.webmaus_sampa.table()) == set(labels)
    assert GB.webmaus_sampa.table() == {label: maus_sampa_to_ipa['eng'][label]
        for label in labels}
    assert GB.webmaus_ipa.to_ipa('r') == 'ɹ'  # BAS alveolar trill


def test_gb_every_phone_is_mapped_and_reviewed():
    used = {p.ipa for a in GB.alphabets.values()
        for m in a.mappings.values() for p in m.phones}
    assert used == set(GB.phones)
    unreviewed = [ipa for ipa, p in GB.phones.items()
        if p.category != 'non-speech' and not p.status]
    assert unreviewed == []
    status = {ipa: p.status for ipa, p in GB.phones.items()}
    assert status['ʔ'] == 'core' and status['x'] == 'marginal'
    assert status['ã'] == 'undescribed'
    tense = {ipa: p.refinements.get('tense', '') for ipa, p in
        GB.phones.items()}
    assert tense['iː'] == 'tense' and tense['ɪ'] == 'lax'
    assert tense['ɜː'] == 'tense' and tense['ə'] == ''


def test_gb_examples():
    missing = {ipa for ipa, p in GB.phones.items()
        if p.status in ('core', 'marginal') and not GB.examples(ipa)}
    assert missing == set()
    assert repr(GB.example('ʳ')) == "Example('father', 'f ɑː ð ə [ʳ]')"
    assert GB.example('n̩').in_alphabet('celex_disc') == 'b V t H'
    assert [e.word for e in GB.examples('ʔ')] == ['button']


def test_us_arpabet_matches_01():
    assert US.arpabet.table() == arpabet_to_ipa
    assert US.arpabet.inverse() == ipa_to_arpabet
    assert US.arpabet.to_ipa('DX') == 'ɾ' and US.arpabet.to_ipa('ER') == 'ɝ'


def test_us_webmaus_sampa_is_the_us_part_of_01():
    labels = set(bas_labels('us')) | {'@`'}  # @` added by the CV stress fix
    assert set(US.webmaus_sampa.table()) == labels
    assert US.webmaus_sampa.table() == {label: maus_sampa_to_ipa['eng'][label]
        for label in labels}
    assert US.webmaus_sampa.from_ipa('ɹ') == 'R'  # what the US model writes
    assert US.webmaus_ipa.to_ipa('ʀ') == 'ɹ'


def test_us_every_phone_is_mapped_and_reviewed():
    used = {p.ipa for a in US.alphabets.values()
        for m in a.mappings.values() for p in m.phones}
    assert used == set(US.phones)
    assert [ipa for ipa, p in US.phones.items()
        if p.category != 'non-speech' and not p.status] == []


def test_us_examples():
    missing = {ipa for ipa, p in US.phones.items()
        if p.status in ('core', 'marginal') and not US.examples(ipa)}
    assert missing == set()
    assert repr(US.example('ɾ')) == "Example('muddy', 'm ʌ [ɾ] i')"
    assert US.example('ɑ').in_alphabet('arpabet') == 'G AA T'
    assert US.example('ɒ').in_alphabet('webmaus_sampa') == 'g Q t'


def test_gb_us_differences_are_declared():
    # varieties are written out in full; every difference between the phones
    # they share is declared (data_sources/varieties/eng.tsv) and nothing else
    import csv
    path = MAPS.parent / 'varieties' / 'eng.tsv'
    declared = {(r['ipa'], r['field']): (r['eng-GB'], r['eng-US'])
        for r in csv.DictReader(path.open(encoding='utf-8'), delimiter='\t')}
    found = {}
    for ipa in set(GB.phones) & set(US.phones):
        a, b = GB.phones[ipa], US.phones[ipa]
        if a.status != b.status: found[(ipa, 'status')] = (a.status, b.status)
        ta, tb = (p.refinements.get('tense', '') for p in (a, b))
        if ta != tb: found[(ipa, 'tense')] = (ta, tb)
        if not found.get((ipa, 'tense')):
            assert a.features == b.features, ipa  # only tense changes features
    assert found == declared
