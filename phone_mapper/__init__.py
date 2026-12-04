'''phone_mapper: phone labels mapped between transcription alphabets.

0.2 (per language; see docs/):

    from phone_mapper import language
    nld = language('nld')
    nld.celex_disc.to_ipa('K')      # 'ɛi'
    nld.webmaus_sampa.table()       # {label: ipa}
    nld.phones['ɛi'].features
    nld.phones['ɛi'].scales         # height, backness per part
    nld.phones['ɛi'].as_dict()      # plain data (JSON)

0.1 module tables (celex_disc, maus, cgn, ...) and the names below stay
unchanged until every language is in 0.2; then they are removed in one
release (docs/design.md, Compatibility layer).
'''
from .mapper import (
    Mapper,
    celex_to_ipa,
    counts,
    disc_to_ipa,
    ipa_set,
    ipa_to_celex,
    ipa_to_definition,
    ipa_to_disc,
    ipa_to_example_words,
    ipa_to_sampa,
    sampa_to_ipa,
    show,
)
from .validate import validate

from .features import Features
from .language import Example, Language, language
from .library import IPALibrary, ipa_library
from .mapping import Alphabet, Mapping
from .phone import Adaptation, Phone
from .report import report
from .scales import Scales

__all__ = [
    # 0.2
    'Adaptation',
    'Alphabet',
    'Example',
    'Features',
    'IPALibrary',
    'Language',
    'Mapping',
    'Phone',
    'Scales',
    'ipa_library',
    'language',
    'report',
    # 0.1
    'Mapper',
    'celex_to_ipa',
    'counts',
    'disc_to_ipa',
    'ipa_set',
    'ipa_to_celex',
    'ipa_to_definition',
    'ipa_to_disc',
    'ipa_to_example_words',
    'ipa_to_sampa',
    'sampa_to_ipa',
    'show',
    'validate',
]
