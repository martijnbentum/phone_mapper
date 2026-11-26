'''Build phone_mapper/data/lexique/<iso>.json, Lexique phon tables.

Run with:

    .venv/bin/python scripts/build_lexique.py

Lexique (French) writes the phon and syll fields in its own one-character
code. The source table is data_sources/lexique/lexique_<iso>.tsv: Lexique
symbol, IPA label, example word, and a note on reviewed decisions. The
build checks that the table is one-to-one and NFC, and writes the forward
and inverse tables. The 37 symbols are all symbols in Lexique 3.83 phon.
'''
import csv
import json
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data_sources' / 'lexique'
OUT = ROOT / 'phone_mapper' / 'data' / 'lexique'
LANGUAGES = ('fra',)
SYMBOLS = {'fra': 'pbtdkgfvszSZxmnNGlRjw8ieEaOouy29°51@§'}


def read_table(language):
    '''Return {lexique symbol: ipa} from the source table.'''
    path = SOURCE / f'lexique_{language}.tsv'
    with path.open(encoding='utf-8') as handle:
        rows = list(csv.DictReader(handle, delimiter='\t'))
    return {row['lexique']: row['ipa'] for row in rows}


def check(language, table):
    '''Fail on a missing symbol, a shared label, or a non-NFC label.'''
    if set(table) != set(SYMBOLS[language]):
        sys.exit(f'{language}: symbols differ from SYMBOLS')
    if len(set(table.values())) != len(table):
        sys.exit(f'{language}: two symbols share an IPA label')
    for symbol, ipa in table.items():
        if unicodedata.normalize('NFC', ipa) != ipa:
            sys.exit(f'{language}: {symbol} -> {ipa!r} is not NFC')


def main():
    OUT.mkdir(exist_ok=True)
    for language in LANGUAGES:
        table = read_table(language)
        check(language, table)
        data = {'lexique_to_ipa': table,
            'ipa_to_lexique': {ipa: s for s, ipa in table.items()}}
        path = OUT / f'{language}.json'
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1)
            + '\n', encoding='utf-8')
        print(f'wrote {path} ({len(table)} symbols)')


if __name__ == '__main__':
    main()
