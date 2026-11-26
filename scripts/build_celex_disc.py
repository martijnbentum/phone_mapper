'''Build phone_mapper/data/celex/<iso>.json, per-language CELEX tables.

Run with:

    .venv/bin/python scripts/build_celex_disc.py

Steps per language:

1. Take the source table for the DISC symbols that occur in that
   language's CELEX word forms (SYMBOLS below, counted from the licensed
   CELEX files with the celex package; primary and alternate
   pronunciations). The source is data_sources/celex/celex_<iso>.tsv when
   it exists: DISC, CELEX and IPA typed from that language's CELEX guide.
   Otherwise it is the shared CELEX tables (data/disc_to_ipa.json and
   data/celex_to_ipa.json).
2. Apply data_sources/celex/overrides_<iso>.tsv: reviewed decisions where
   the language uses another IPA label than the source. Each row names the
   source IPA it expects; the build fails if the source no longer says
   that.
3. Check that DISC -> IPA and CELEX -> IPA are one-to-one, apart from the
   merges declared in data_sources/celex/merges_<iso>.tsv (a symbol that
   shares its label with a native symbol; the inverse points to the
   native one).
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
    'deu': '#$&)+/012346=@ABEIJNOSUVWXYZ^_abcdefghijklmnopqrstuvwxyz{|~',
    'eng': '#$0123456789@CDEFHIJNPQRSTUVZ_bcdfghijklmnpqrstuvwxz{~',
}


def read_tsv(path):
    '''Return the rows of a tab-separated file, or [] if it is absent.'''
    if not path.exists(): return []
    with path.open(encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def source_table(language):
    '''Return {disc: (celex, ipa)} for the symbols the language uses.'''
    rows = read_tsv(SOURCE / f'celex_{language}.tsv')
    if rows:
        table = {row['disc']: (row['celex'], row['ipa'])
            for row in rows}
    else:
        disc = json.loads((DATA / 'disc_to_ipa.json').read_text())
        celex = json.loads((DATA / 'celex_to_ipa.json').read_text())
        disc, celex = disc['disc_to_ipa'], celex['ipa_to_celex']
        table = {d: (celex[disc[d]], disc[d]) for d in SYMBOLS[language]}
    if set(table) != set(SYMBOLS[language]):
        m = f'{language} source table symbols differ from SYMBOLS: '
        raise ValueError(m + str(set(table) ^ set(SYMBOLS[language])))
    return table


def overrides(language):
    '''Return {disc: (source_ipa, ipa)} from the reviewed overrides file.'''
    rows = read_tsv(SOURCE / f'overrides_{language}.tsv')
    return {row['disc']: (row['source_ipa'], row['ipa']) for row in rows}


def merges(language):
    '''Return {disc: native disc} for symbols that share a native label.'''
    rows = read_tsv(SOURCE / f'merges_{language}.tsv')
    return {row['disc']: row['native'] for row in rows}


def check_one_to_one(language, name, table, merged):
    '''Fail unless labels are unique once declared merges are set aside.'''
    kept = [ipa for symbol, ipa in table.items() if symbol not in merged]
    if len(set(kept)) != len(kept):
        raise ValueError(f'{language} {name} table is not one-to-one')


def build(language):
    '''Return the four tables for one language.'''
    source = source_table(language)
    changes, merged = overrides(language), merges(language)
    unknown = (set(changes) | set(merged)) - set(source)
    if unknown:
        raise ValueError(f'{language} overrides for unused symbols {unknown}')
    forward, celex_forward, merged_celex = {}, {}, set()
    for disc in SYMBOLS[language]:
        celex, ipa = source[disc]
        if disc in changes:
            expected, ipa = changes[disc]
            if expected != source[disc][1]:
                m = f'{language} override {disc!r} expects {expected!r}, '
                m += f'source table says {source[disc][1]!r}'
                raise ValueError(m)
        forward[disc] = ipa
        celex_forward[celex] = ipa
        if disc in merged: merged_celex.add(celex)
    for disc, native in merged.items():
        if forward[disc] != forward[native]:
            m = f'{language} merge {disc!r} -> {native!r}: '
            m += f'{forward[disc]!r} != {forward[native]!r}'
            raise ValueError(m)
    check_one_to_one(language, 'disc', forward, set(merged))
    check_one_to_one(language, 'celex', celex_forward, merged_celex)
    return {'disc_to_ipa': forward,
        'ipa_to_disc': {ipa: disc for disc, ipa in forward.items()
            if disc not in merged},
        'celex_to_ipa': celex_forward,
        'ipa_to_celex': {ipa: c for c, ipa in celex_forward.items()
            if c not in merged_celex}}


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
