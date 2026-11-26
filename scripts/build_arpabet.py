'''Build phone_mapper/data/arpabet/, the ARPAbet tables.

Run with:

    .venv/bin/python scripts/build_arpabet.py

Run it after build_celex_disc.py. Sources in data_sources/arpabet/:

1. arpabet.tsv: exact tables. Each ARPAbet symbol, its IPA (the usual
   ARPAbet -> IPA conversion: American qualities, no length marks) and
   the English CELEX DISC symbol of the same phoneme, if English CELEX
   has one. H is a variant of HH: both map to h, the inverses point to HH.
2. nearest_eng_disc_to_arpabet.tsv and nearest_arpabet_to_eng_disc.tsv:
   approximations for symbols without an exact counterpart, each with a
   reason citing a word in CELEX and CMUdict. The nearest tables cover
   every symbol: exact matches plus these approximations. They are
   lookups for "the closest symbol in the other system", never inverses.
'''
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from phone_mapper import celex_disc  # noqa

SOURCE = ROOT / 'data_sources' / 'arpabet'
OUT = ROOT / 'phone_mapper' / 'data' / 'arpabet'
VARIANTS = {'H': 'HH'}


def read_tsv(name):
    '''Return the rows of one source file.'''
    with (SOURCE / name).open(encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def invert(table):
    '''Invert a table, skipping declared variants.'''
    return {value: key for key, value in table.items()
        if key not in VARIANTS}


def exact_tables():
    '''Return the ARPAbet <-> IPA and ARPAbet <-> DISC tables.'''
    rows = read_tsv('arpabet.tsv')
    to_ipa = {row['arpabet']: row['ipa'] for row in rows}
    to_disc = {row['arpabet']: row['disc'] for row in rows if row['disc']}
    english = celex_disc.disc_to_ipa['eng']
    unknown = set(to_disc.values()) - set(english)
    if unknown: raise ValueError(f'not English DISC: {unknown}')
    for name, table in (('ipa', to_ipa), ('disc', to_disc)):
        kept = [v for k, v in table.items() if k not in VARIANTS]
        if len(set(kept)) != len(kept):
            raise ValueError(f'arpabet_to_{name} is not one-to-one')
    return to_ipa, to_disc


def nearest_tables(to_ipa, to_disc):
    '''Return the three nearest-match tables.'''
    english = celex_disc.disc_to_ipa['eng']
    from_disc = invert(to_disc)
    disc_rows = read_tsv('nearest_eng_disc_to_arpabet.tsv')
    for row in disc_rows:
        if row['disc'] in from_disc:
            raise ValueError(f'nearest for exact DISC {row["disc"]!r}')
        if english[row['disc']] != row['ipa']:
            raise ValueError(f'DISC {row["disc"]!r} is not {row["ipa"]!r}')
        if row['arpabet'] not in to_ipa:
            raise ValueError(f'unknown ARPAbet {row["arpabet"]!r}')
    disc_nearest = dict(from_disc)
    disc_nearest.update({row['disc']: row['arpabet'] for row in disc_rows})
    missing = set(english) - set(disc_nearest)
    if missing: raise ValueError(f'English DISC without ARPAbet: {missing}')
    disc_nearest = {disc: disc_nearest[disc] for disc in english}
    arpa_rows = read_tsv('nearest_arpabet_to_eng_disc.tsv')
    arpa_nearest = dict(to_disc)
    for row in arpa_rows:
        if row['arpabet'] in to_disc:
            raise ValueError(f'nearest for exact ARPAbet {row["arpabet"]!r}')
        if row['disc'] not in english:
            raise ValueError(f'not English DISC: {row["disc"]!r}')
        arpa_nearest[row['arpabet']] = row['disc']
    missing = set(to_ipa) - set(arpa_nearest)
    if missing: raise ValueError(f'ARPAbet without DISC: {missing}')
    arpa_nearest = {arpa: arpa_nearest[arpa] for arpa in to_ipa}
    return {'disc_to_arpabet_nearest': disc_nearest,
        'ipa_to_arpabet_nearest': {english[disc]: arpa
            for disc, arpa in disc_nearest.items()},
        'arpabet_to_disc_nearest': arpa_nearest}


def write(name, data):
    path = OUT / name
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n',
        encoding='utf-8')
    print(f'wrote {path}')


def main():
    to_ipa, to_disc = exact_tables()
    write('arpabet_to_ipa.json', {'arpabet_to_ipa': to_ipa,
        'ipa_to_arpabet': invert(to_ipa)})
    write('arpabet_to_disc.json', {'arpabet_to_disc': to_disc,
        'disc_to_arpabet': invert(to_disc)})
    write('nearest.json', nearest_tables(to_ipa, to_disc))


if __name__ == '__main__':
    main()
