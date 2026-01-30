import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class DisabilityCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


DISABILITY_PATTERNS = [
    # Mobility / neuro
    r'\b(paraplegi(?:a|c)|quadriplegi(?:a|c)|tetraplegi(?:a|c)|hemiplegi(?:a|c)|hemiparesis|spinal\s+cord\s+injur(?:y|ies)|SCI)\b',
    r'\b(uses?\s+(?:a\s+)?wheelchair|wheelchair[-\s]user|wheelchair[-\s]?bound)\b',
    r'\b(ambulat(?:es|ing)\s+with\s+(?:cane|walker|rollator|crutch(?:es)?|scooter)|uses?\s+(?:cane|walker|rollator|crutch(?:es)?|mobility\s+scooter))\b',
    r'\b(prosthe(?:sis|tic)\s+(?:limb|device|leg|arm)|amput(?:ee|ation)|AFO\b|orthotic[s]?|orthos(?:is|es))\b',
    r'\b(gait\s+(?:instabilit(?:y|ies)|abnormal|impaired|ataxia|unsteady)|balance\s+(?:issues?|impair(?:ed|ment)))\b',

    # Sensory
    r'\b(legal(?:ly)?\s+blind|blind(?:ness)?|low\s+vision|visual\s+impair(?:ment|ed)|uses?\s+(?:white\s+cane|braille|screen\s+reader))\b',
    r'\b(hearing\s+loss|severe\s+hearing\s+loss|hard\s+of\s+hearing|HOH\b|deaf(?:ness)?|uses?\s+(?:hearing\s+aid[s]?|cochlear\s+implant[s]?)|ASL\s+interpre(?:ter|ting))\b',
    r'\b(nonverbal|minimally\s+verbal|uses?\s+(?:AAC|communication\s+device|speech\s+device|assistive\s+technology))\b',

    # Cognitive / developmental
    r'\b(intellectual\s+disabilit(?:y|ies)|developmental\s+(?:delay|disabilit(?:y|ies))|autism\s+spectrum\s+disorder|ASD\b(?!\s*(?:repair|closure|device))|Down\s+syndrome|traumatic\s+brain\s+injur(?:y|ies)|TBI\b|cognitive\s+impair(?:ment|ed)|dementia|MCI\b)\b',

    # ADL/IADL
    r'\b(difficult(?:y|ies)\s+with\s+(?:ADLs?|IADLs?|self[-\s]?care|bathing|dressing|toilet(?:ing)?|feeding|grooming|transfers?)\b|'
    r'needs?\s+assistance\s+with\s+(?:ADLs?|IADLs?|self[-\s]?care)\b|'
    r'dependent\s+for\s+(?:ADLs?|IADLs?)\b)',

    # Accommodations / accessibility
    r'\b(requires?\s+(?:assistive\s+device|accommodations?|reasonable\s+accommodations?)|ADA\s+accommodations?)\b',
    r'\b(home\s+accessibilit(?:y|ies)\s+modifications?|ramp|grab\s+bars|stair\s+lift|widened\s+doorways)\b',
    r'\b(accessible\s+(?:format|materials|record)|large\s+print|braille|audio\s+format)\b',

    # Work/benefits (contextual)
    r'\b((?:unable|not\s+able)\s+to\s+work\s+(?:due\s+to|because\s+of)\s+(?:disabilit(?:y|ies)|medical\s+condition)|on\s+(?:SSDI|SSI|disability\s+benefits?|disability\s+leave))\b',
]

NEGATION_PATTERNS = [
    r'\b(denies?|no|not|without|negative\s+for|no\s+longer|resolved)\b',
]
RESOLUTION_PATTERNS = [
    r'\b(independent\s+with\s+(?:ADLs?|IADLs?)|ambulates?\s+independently|no\s+(?:assistive\s+device|aid)s?\s+needed|normal\s+gait|gait\s+stable)\b',
    r'\b(hearing\s+WNL|hearing\s+within\s+normal\s+limits|vision\s+20/20(?:\s+with\s+correction)?|vision\s+normal)\b',
    r'\b(cognitively\s+intact|no\s+functional\s+limitations?)\b',
]

EXCLUSION_PATTERNS = [
    r'\b(double|single)[-\s]?blind\b.*\b(trial|study)\b',  # research usage of 'blind'
    r'\b(court|legal)\s+hearing\b',  # legal hearing
    r'\bASD\b(?=.*\b(atrial|septal|defect|closure|repair|device)\b)',  # cardiac ASD
    r'\bHOH\b(?=.*\b(household|head\s+of\s+household)\b)',  # HOH = head of household
]

DISABILITY_PAT = regexify_list(DISABILITY_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)
RESOLUTION_PAT = regexify_list(RESOLUTION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=DisabilityCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=DisabilityCategory.EXCLUDED)
is_resolved = lambda **x: check_if_pattern_around(RESOLUTION_PAT, **dict(x, window=50),
                                                 return_concept=DisabilityCategory.RESOLVED)

REGEXES = [
    (DISABILITY_PAT, DisabilityCategory.YES, [is_negated, is_excluded, is_resolved])
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
