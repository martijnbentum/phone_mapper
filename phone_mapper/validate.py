'''Integrity checks for the mapping data shipped with phone_mapper.'''

from .mapper import Mapper, ipa_to_definition


def validate(mapper=None):
    '''Check mapping invariants, return a list of problem descriptions.'''
    from . import arpabet, baldey, cgn, coolest
    if not mapper: mapper = Mapper()
    problems = []
    pairs = [
        ('sampa', mapper.sampa_to_ipa, mapper.ipa_to_sampa),
        ('celex', mapper.celex_to_ipa, mapper.ipa_to_celex),
        ('disc', mapper.disc_to_ipa, mapper.ipa_to_disc),
        ('cgn', cgn.cgn_to_ipa, cgn.ipa_to_cgn),
    ]
    for name, forward, inverse in pairs:
        problems += _check_bijection(name, forward, inverse)
    problems += [f'no definition for {ipa}'
        for ipa in mapper.ipa_set if ipa not in ipa_to_definition]
    for namespace in (arpabet, baldey, cgn, coolest):
        problems += _check_namespace(namespace, mapper.disc_to_ipa)
    for language, words in mapper.ipa_to_example_words.items():
        problems += [f'example words {language}: unknown ipa {ipa}'
            for ipa in words if ipa not in ipa_to_definition]
    problems += _check_maus()
    problems += _check_inventories()
    return problems


def _check_bijection(name, forward, inverse):
    '''The forward and inverse dicts must mirror each other exactly.'''
    problems = []
    for symbol, ipa in forward.items():
        if inverse.get(ipa) != symbol:
            problems.append(f'{name}: {symbol} -> {ipa} -> {inverse.get(ipa)}')
    for ipa, symbol in inverse.items():
        if forward.get(symbol) != ipa:
            problems.append(
                f'{name} inverse: {ipa} -> {symbol} -> {forward.get(symbol)}')
    return problems


def _check_namespace(namespace, disc_to_ipa):
    '''Check mapping pairs and symbol domains for one dataset module.

    Pair check: every value of x_to_y must be a key of y_to_x when that
    inverse exists. This tolerates aliases (two symbols mapping to the
    same target; the inverse keeps one), unlike the strict bijection
    check.
    Domain check: symbols of a known transcription system must belong
    to that system's inventory.
    '''
    problems = []
    mappings = {name: value for name, value in vars(namespace).items()
        if isinstance(value, dict) and '_to_' in name}
    for name, mapping in mappings.items():
        parts = name.split('_to_')
        if len(parts) != 2:
            continue
        source, target = parts
        label = f'{namespace.name}.{name}'
        inverse_name = f'{target}_to_{source}'
        inverse = mappings.get(inverse_name)
        if inverse is not None:
            problems += [
                f'{label}: {symbol} -> {value} missing from {inverse_name}'
                for symbol, value in mapping.items() if value not in inverse]
        source_domain = _domain(source, mappings, disc_to_ipa)
        if source_domain is not None:
            problems += [f'{label}: unknown {source} symbol {symbol}'
                for symbol in mapping if symbol not in source_domain]
        target_domain = _domain(target, mappings, disc_to_ipa)
        if target_domain is not None:
            problems += [f'{label}: unknown {target} symbol {value}'
                for value in mapping.values() if value not in target_domain]
    return problems


def _check_maus():
    '''Check each MAUS language table pair; aliases are allowed.

    The IPA values are not checked against ipa_to_definition: MAUS tables
    list many symbols outside the general IPA set.
    '''
    from . import maus
    problems = []
    for language in maus.languages:
        forward = maus.maus_sampa_to_ipa[language]
        inverse = maus.ipa_to_maus_sampa[language]
        bas = maus.bas_maus_sampa_to_ipa[language]
        label = f'maus.{language}'
        if not set(bas) <= set(forward):
            problems.append(f'{label}: BAS symbols missing from the table')
        problems += [f'{label}: {symbol} -> {ipa} missing from inverse'
            for symbol, ipa in forward.items() if ipa not in inverse]
        problems += [f'{label} inverse: {ipa} -> {symbol} not in forward'
            for ipa, symbol in inverse.items()
            if forward.get(symbol) != ipa]
    return problems


def _domain(system, mappings, disc_to_ipa):
    '''Return the known symbols of a transcription system, or None.'''
    if system == 'ipa': return ipa_to_definition
    if system == 'disc': return disc_to_ipa
    return mappings.get(f'{system}_to_ipa')


UNTIED_AFFRICATES = ('tʃ', 'dʒ', 'ts', 'dz', 'pf', 'tɕ', 'dʑ')


def language_tables(language):
    '''Return {table name: produced labels} for one language.'''
    from . import (arpabet, baldey, celex_disc, cgn, coolest, diphone,
        lexique, maus)
    from .mapper import ipa_to_example_words
    if language == 'nld':
        return {
            'celex_disc': set(celex_disc.disc_to_ipa['nld'].values()),
            'cgn': set(cgn.cgn_to_ipa.values()),
            'baldey': set(baldey.baldey_to_ipa.values()),
            'coolest': set(coolest.coolest_to_ipa.values()),
            'diphone': set(diphone.to_ipa.values()),
            'maus': set(maus.maus_sampa_to_ipa['nld'].values()),
            'example_words': set(ipa_to_example_words['nld']),
        }
    if language == 'deu':
        return {
            'celex_disc': set(celex_disc.disc_to_ipa['deu'].values()),
            'maus': set(maus.maus_sampa_to_ipa['deu'].values()),
            'example_words': set(ipa_to_example_words['deu']),
        }
    if language == 'eng':
        return {
            'celex_disc': set(celex_disc.disc_to_ipa['eng'].values()),
            'maus': set(maus.maus_sampa_to_ipa['eng'].values()),
            'arpabet': set(arpabet.arpabet_to_ipa.values()),
            'example_words': set(ipa_to_example_words['eng']),
        }
    if language == 'fra':
        return {
            'lexique': set(lexique.lexique_to_ipa['fra'].values()),
            'maus': set(maus.maus_sampa_to_ipa['fra'].values()),
            'example_words': set(ipa_to_example_words['fra']),
        }
    raise KeyError(language)


def notation_problems(label):
    '''Return the notation rules one label breaks.'''
    import unicodedata
    problems = []
    if unicodedata.normalize('NFC', label) != label:
        problems.append('not NFC')
    if 'g' in label:
        problems.append('keyboard g U+0067 instead of IPA g U+0261')
    if label.rstrip('ː') in UNTIED_AFFRICATES:
        problems.append('affricate without tie bar')
    return problems


def _check_inventories():
    '''Each language's tables stay inside its inventory and notation.'''
    from . import inventory
    problems = []
    for language in inventory.languages:
        labels = inventory.ipa_inventory[language]
        for table, produced in language_tables(language).items():
            problems += [f'{language} {table}: {label!r} not in inventory'
                for label in sorted(produced - set(labels))]
        for label in labels:
            problems += [f'{language} inventory {label!r}: {problem}'
                for problem in notation_problems(label)]
        for alias, label in inventory.ipa_aliases[language].items():
            if label not in labels:
                problems.append(f'{language} alias {alias!r} -> {label!r}')
            if alias in labels:
                problems.append(f'{language} alias {alias!r} is a label')
    return problems
