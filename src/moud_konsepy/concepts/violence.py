import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class ViolenceCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


VIOLENCE_PATTERNS = [
    # IPV / domestic violence / restraining orders
    r"\b(intimate\s+partner\s+violence|IPV|domestic\s+violence|DV)\b",
    r"\b(victim|survivor)\s+of\s+(?:domestic|intimate\s+partner)\s+violence\b",

    # Protective / restraining orders + safety planning
    r"\b(restraining\s+order|protective\s+order|order\s+of\s+protection|no[-\s]?contact\s+order|DVPO)\b",
    r"\b(safety\s+(?:assessment|plan(?:ning)?))\s+(?:completed|initiated|updated)\b",

    # Abuse subtypes, including neglect; support "history of", "hx of", "h/o", and "story of"
    r"\b(?:history|hx|h\/o|story)\s+of\s+(?:childhood\s+)?(?:physical|sexual|emotional|financial|psychological|verbal|digital|online|neglect)\s+abuse\b",
    r"\b(?:history|hx|h\/o|story)\s+of\s+(?:childhood\s+)?neglect\b",

    # Assault / SA
    r"\b(assault(?:ed)?|battery|rape|sexual\s+assault|molestation)\b",

    # Bullying / harassment / threats / stalking
    r"\b(bull(?:y|ied|ying)|harass(?:ed|ment)|threat(?:s|ened|ening)|stalk(?:ed|ing))\b",

    # Combat exposure / MST / trauma & PTSD
    r"\b(combat\s+exposure|military\s+sexual\s+trauma|MST|wartime\s+trauma)\b",
    r"\b(PTSD|post[-\s]?traumatic\s+stress\s+disorder)\b",

    # Community/witness violence
    r"\b(community\s+violence|witness(?:ed)?\s+(?:violence|shooting|homicide|assault))\b",

    # Services / forensic / law enforcement involvement
    r"\b(domestic\s+violence\s+shelter|DV\s+shelter|safe\s+house|SAFE|SANE)\b",
    r"\b(police\s+report\s+filed|law\s+enforcement\s+notified)\b",

    # Trauma-informed care (keep only when paired with trauma/violence terms nearby)
    # Use a bounded window to avoid generic uses
    r"\btrauma[-\s]?informed\s+(?:care|therapy|counseling)\b(?=(?:.{0,80})\b(PTSD|trauma|abuse|violence|assault|IPV|DV)\b)",

    # Spanish (optional)
    r"\b(violencia\s+dom[eé]stica|violencia\s+de\s+pareja|abuso\s+(?:f[ií]sico|sexual|emocional|financiero)|negligencia)\b",
    r"\b(orden\s+de\s+(?:restricci[oó]n|protecci[oó]n)|sin\s+contacto)\b",
]
# ---------------------------------------
# Violence — NEGATION / RESOLUTION cues
# ---------------------------------------
NEGATION_PATTERNS = [
    r"\b(denies?|deny|no|not|without|negative\s+for|or)\b",
    r"\bdenies?\s+(?:IPV|domestic\s+violence|abuse|assault|threats|stalking)\b",
    r"\bfeels?\s+safe\s+(?:at\s+home|with\s+partner|in\s+relationship)\b",
    r"\bno\s+(?:safety\s+concerns|protective\s+order|restraining\s+order)\b",
    r"\bno\s+history\s+of\s+(?:abuse|trauma|violence)\b",
]

EXCLUSION_PATTERNS = [
    # Admin/training/policy not patient-specific
    r"\bviolence\s+(?:training|prevention|program|awareness|campaign|flyer|handout)\b",
    # Animal shelter (avoid 'shelter' FPs)
    r"\b(animal|pet|dog|cat)\b.{0,3}\bshelter\b|\bshelter\b.{0,3}\b(animal|pet|dog|cat)\b",
    # Media/sports/video game violence
    r"\b(video\s+game|movie|media|sports?)\s+violence\b",
    # Policy/admin templates
    r"\bprotective\s+order\s+(?:policy|training|template)\b",
]

VIOLENCE_PAT = regexify_list(VIOLENCE_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=ViolenceCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=ViolenceCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, ViolenceCategory.EXCLUDED),
    (VIOLENCE_PAT, ViolenceCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
