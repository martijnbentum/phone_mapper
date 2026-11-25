'''Build phone_mapper/data/celex/<iso>.json, per-language CELEX tables.

Run with:

    .venv/bin/python scripts/build_celex_disc.py

Steps per language:

1. Take the shared CELEX tables (data/disc_to_ipa.json and
   data/celex_to_ipa.json), restricted to the DISC symbols that occur in
   that language's CELEX word forms (SYMBOLS below, counted from the
   licensed CELEX files with the celex package; primary and alternate
   pronunciations).
2. Apply data_sources/celex/overrides_<iso>.tsv: reviewed decisions where
   the language uses another IPA label than the shared table. Each row
   names the shared IPA it expects; the build fails if the shared table no
   longer says that.
3. Check that DISC -> IPA and CELEX -> IPA are one-to-one, so the inverse
   tables are exact.
'''
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'phone_mapper' / 'data'
SOURCE = ROOT / 'data_sources' / 'celex'
OUT = DATA / 'celex'

SYMBOLS = {
    'nld': '!()*<@AEGIKLMNOSZ_abdefghijklmnoprstuvwxyz|}',
}


def shared_tables():
    '''Return the shared DISC -> IPA and IPA -> CELEX tables.'''
    disc = json.loads((DATA / 'disc_to_ipa.json').read_text())
    celex = json.loads((DATA / 'celex_to_ipa.json').read_text())
    return disc['disc_to_ipa'], celex['ipa_to_celex']


def overrides(language):
    '''Return {disc: (shared_ipa, ipa)} from the reviewed overrides file.'''
    path = SOURCE / f'overrides_{language}.tsv'
    if not path.exists(): return {}
    with path.open(encoding='utf-8') as handle:
        rows = csv.DictReader(handle, delimiter='\t')
        return {row['disc']: (row['shared_ipa'], row['ipa']) for row in rows}


def build(language):
    '''Return the four tables for one language.'''
    disc_to_ipa, ipa_to_celex = shared_tables()
    changes = overrides(language)
    forward, celex_forward = {}, {}
    for disc in SYMBOLS[language]:
        shared = disc_to_ipa[disc]
        ipa = shared
        if disc in changes:
            expected, ipa = changes[disc]
            if expected != shared:
                m = f'{language} override {disc!r} expects {expected!r}, '
                m += f'shared table says {shared!r}'
                raise ValueError(m)
        forward[disc] = ipa
        celex_forward[ipa_to_celex[shared]] = ipa
    unknown = set(changes) - set(SYMBOLS[language])
    if unknown:
        raise ValueError(f'{language} overrides for unused symbols {unknown}')
    for name, table in (('disc', forward), ('celex', celex_forward)):
        if len(set(table.values())) != len(table):
            raise ValueError(f'{language} {name} table is not one-to-one')
    return {'disc_to_ipa': forward,
        'ipa_to_disc': {ipa: disc for disc, ipa in forward.items()},
        'celex_to_ipa': celex_forward,
        'ipa_to_celex': {ipa: c for c, ipa in celex_forward.items()}}


def main():
    OUT.mkdir(exist_ok=True)
    for language in SYMBOLS:
        tables = build(language)
        path = OUT / f'{language}.json'
        path.write_text(json.dumps(tables, ensure_ascii=False, indent=1)
            + '\n', encoding='utf-8')
        print(f'wrote {path} ({len(tables["disc_to_ipa"])} symbols)')


if __name__ == '__main__':
    main()
