'''Build phone_mapper/data/inventory/<iso>.json, one phone set per language.

Run with:

    .venv/bin/python scripts/build_inventory.py

Run it after build_celex_disc.py and build_maus_maps.py. Per language:

1. Collect every label the language's tables produce (SOURCES below).
2. Type each label from phone_mapper/data/ipa_to_definition.json:
   'diphthong', 'non-syllabic vowel' or 'vowel' when the definition says
   so, 'consonant' otherwise (remarks in parentheses are ignored: "possible
   linking r (pronounced only before a vowel)" is a consonant); MAUS pause
   and noise labels are 'non-speech'. The build fails for a label without
   a definition.
3. Add data_sources/inventory/aliases_<iso>.tsv: other spellings of a label
   (older table versions, other corpora) mapped to the inventory label.
   The build fails if an alias target is not in the inventory or an alias
   is itself an inventory label.
'''
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from phone_mapper import (arpabet, baldey, celex_disc, cgn, coolest,  # noqa
    diphone, ipa_to_definition, ipa_to_example_words, lexique, maus)

OUT = ROOT / 'phone_mapper' / 'data' / 'inventory'
ALIASES = ROOT / 'data_sources' / 'inventory'
NON_SPEECH = {'(.)', '(..)', '(...)'}

SOURCES = {
    'nld': lambda: {
        'celex_disc': celex_disc.disc_to_ipa['nld'].values(),
        'cgn': cgn.cgn_to_ipa.values(),
        'baldey': baldey.baldey_to_ipa.values(),
        'coolest': coolest.coolest_to_ipa.values(),
        'diphone': diphone.to_ipa.values(),
        'maus': maus.maus_sampa_to_ipa['nld'].values(),
        'example_words': ipa_to_example_words['nld'].keys(),
    },
    'deu': lambda: {
        'celex_disc': celex_disc.disc_to_ipa['deu'].values(),
        'maus': maus.maus_sampa_to_ipa['deu'].values(),
        'example_words': ipa_to_example_words['deu'].keys(),
    },
    'eng': lambda: {
        'celex_disc': celex_disc.disc_to_ipa['eng'].values(),
        'maus': maus.maus_sampa_to_ipa['eng'].values(),
        'arpabet': arpabet.arpabet_to_ipa.values(),
        'example_words': ipa_to_example_words['eng'].keys(),
    },
    'fra': lambda: {
        'lexique': lexique.lexique_to_ipa['fra'].values(),
        'maus': maus.maus_sampa_to_ipa['fra'].values(),
        'example_words': ipa_to_example_words['fra'].keys(),
    },
}


def label_type(label):
    '''Return vowel, diphthong, consonant or non-speech for one label.'''
    if label in NON_SPEECH: return 'non-speech'
    definition = ipa_to_definition.get(label)
    if definition is None:
        raise ValueError(f'no definition for {label!r}')
    definition = re.sub(r'\([^)]*\)', '', definition)
    if 'diphthong' in definition: return 'diphthong'
    if 'non-syllabic' in definition and 'vowel' in definition:
        return 'non-syllabic vowel'
    if 'vowel' in definition: return 'vowel'
    return 'consonant'


def aliases(language, labels):
    '''Read and check the alias table of one language.'''
    path = ALIASES / f'aliases_{language}.tsv'
    if not path.exists(): return {}
    with path.open(encoding='utf-8') as handle:
        rows = {row['alias']: row['label']
            for row in csv.DictReader(handle, delimiter='\t')}
    for alias, label in rows.items():
        if label not in labels:
            raise ValueError(f'{language} alias {alias!r} -> unknown {label!r}')
        if alias in labels:
            raise ValueError(f'{language} alias {alias!r} is a label')
    return rows


def build(language):
    '''Return the inventory dict of one language.'''
    sources = {name: set(values)
        for name, values in SOURCES[language]().items()}
    labels = sorted(set().union(*sources.values()))
    return {'labels': {label: label_type(label) for label in labels},
        'sources': {label: sorted(name for name, values in sources.items()
            if label in values) for label in labels},
        'aliases': aliases(language, set(labels))}


def main():
    OUT.mkdir(exist_ok=True)
    for language in SOURCES:
        inventory = build(language)
        path = OUT / f'{language}.json'
        path.write_text(json.dumps(inventory, ensure_ascii=False, indent=1)
            + '\n', encoding='utf-8')
        print(f'wrote {path} ({len(inventory["labels"])} labels, '
            f'{len(inventory["aliases"])} aliases)')


if __name__ == '__main__':
    main()
