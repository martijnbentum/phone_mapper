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


def test_variety_differences_are_declared():
    # varieties are written out in full; every difference with eng-GB on the
    # phones they share is declared (data_sources/varieties/eng.tsv), and
    # nothing else
    import csv
    path = MAPS.parent / 'varieties' / 'eng.tsv'
    declared = {(r['variety'], r['ipa'], r['field']): (r['eng-GB'], r['value'])
        for r in csv.DictReader(path.open(encoding='utf-8'), delimiter='\t')}
    found = {}
    for other in (language('eng-US'), language('eng-AU'), language('eng-NZ'),
            language('eng-SC')):
        for ipa in set(GB.phones) & set(other.phones):
            a, b = GB.phones[ipa], other.phones[ipa]
            key = (other.id, ipa)
            if a.status != b.status: found[key + ('status',)] = (a.status, b.status)
            ta, tb = (p.refinements.get('tense', '') for p in (a, b))
            if ta != tb: found[key + ('tense',)] = (ta, tb)
            else: assert a.features == b.features, key  # only tense changes features
    assert found == declared


AU = language('eng-AU')


def test_au_webmaus_sampa_is_the_au_part_of_01():
    labels = set(bas_labels('au'))
    assert set(AU.webmaus_sampa.table()) == labels
    assert AU.webmaus_sampa.table() == {label: maus_sampa_to_ipa['eng'][label]
        for label in labels}
    assert AU.webmaus_sampa.from_ipa('ɹ') == 'r\\'  # what the AU model writes


def test_au_every_phone_is_mapped_and_reviewed():
    used = {p.ipa for a in AU.alphabets.values()
        for m in a.mappings.values() for p in m.phones}
    assert used == set(AU.phones)
    assert [ipa for ipa, p in AU.phones.items()
        if p.category != 'non-speech' and not p.status] == []
    status = {ipa: p.status for ipa, p in AU.phones.items()}
    assert status['ɑe'] == 'core' and status['ɒɪ'] == 'undescribed'
    assert status['ʊə'] == 'marginal'


def test_au_examples():
    missing = {ipa for ipa, p in AU.phones.items()
        if p.status in ('core', 'marginal') and not AU.examples(ipa)}
    assert missing == set()
    assert repr(AU.example('ɑe')) == "Example('nice', 'n [ɑe] s')"
    assert AU.example('ɾ').in_alphabet('webmaus_sampa') == 'b 6 4 @'


NZ = language('eng-NZ')


def test_nz():
    labels = set(bas_labels('nz'))
    assert NZ.webmaus_sampa.table() == {label: maus_sampa_to_ipa['eng'][label]
        for label in labels}
    assert NZ.webmaus_sampa.from_ipa('ɹ') == 'r'  # what the NZ model writes
    used = {p.ipa for a in NZ.alphabets.values()
        for m in a.mappings.values() for p in m.phones}
    assert used == set(NZ.phones)
    assert [ipa for ipa, p in NZ.phones.items()
        if p.category != 'non-speech' and not p.status] == []
    missing = {ipa for ipa, p in NZ.phones.items()
        if p.status in ('core', 'marginal') and not NZ.examples(ipa)}
    assert missing == set()


SC = language('eng-SC')


def test_sc():
    labels = set(bas_labels('sc'))
    assert SC.webmaus_sampa.table() == {label: maus_sampa_to_ipa['eng'][label]
        for label in labels}
    assert SC.webmaus_ipa.to_ipa('ə͂') == 'ə̃'  # BAS U+0342 for the nasal mark
    used = {p.ipa for a in SC.alphabets.values()
        for m in a.mappings.values() for p in m.phones}
    assert used == set(SC.phones)
    assert [ipa for ipa, p in SC.phones.items()
        if p.category != 'non-speech' and not p.status] == []
    missing = {ipa for ipa, p in SC.phones.items()
        if p.status in ('core', 'marginal') and not SC.examples(ipa)}
    assert missing == set()
