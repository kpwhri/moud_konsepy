import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class IsolationCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


ISOLATION_PATTERNS = [
    # Bereavement / widowhood / loss
    r'\b(recent(?:ly)?\s+)?(widow(?:ed)?|widower|bereave(?:d|ment)|lost\s+(?:spouse|partner|wife|husband|child|son|daughter|parent|mother|father|best\s+friend|friend|caregiver)|death\s+of\s+(?:spouse|partner|family|mother|father|parent|child|friend))\b',

    # Separation / divorce / relationship dissolution
    r'\b(recent(?:ly)?\s+)?(separat(?:ed|ion)|divorc(?:ed|e)|break[-\s]?up|relationship\s+(?:loss|ended|dissolution)|lost\s+custody)\b',

    # Social isolation / loneliness / withdrawal
    r'\b(social\s+isolation|socially\s+isolated|isolat(?:ed|ion)|lonel(?:y|iness)|feels?\s+(?:very\s+)?alone|deeply\s+alone|withdrawn?\s+from\s+(?:social\s+)?activities?)\b',

    # Limited social network/support
    r'\b(limited\s+(?:social\s+)?support(?:\s+system)?|no\s+(?:established\s+)?social\s+network|few\s+friends|limited\s+relationships?)\b',

    # Estrangement
    r'\b(estrang(?:ed|ement)\s+from\s+(?:family|family\s+of\s+origin|parents?|children|relatives))\b',

    # Living alone (+ optional lack of support)
    r'\b(lives?\s+alone|living\s+alone)\b(?:.*?\b(no|limited)\s+(?:support|support\s+network|local\s+support)\b)?',

    # Recent move + no network
    r'\b(moved\s+to\s+(?:a\s+)?new\s+cit(?:y|ies)?|new\s+to\s+(?:the\s+)?area)\b(?:.*?\b(no|limited)\s+social\s+network\b)?',

    # Grief-specific terms
    r'\b(complicated\s+grief|grief\s+counsel(?:or|ing)|grieving)\b',

    # Suicidality (contextual)
    r'\b(suicidal\s+ideation)\b',
]

# NEGATION / RESOLUTION patterns (use with token-window logic)
NEGATION_PATTERNS = [
    r'\b(denies?|no|not|without|negative\s+for|no\s+longer|resolv(?:ed|es))\b',
]
RESOLUTION_PATTERNS = [
    r'\b(good\s+social\s+support|strong\s+support\s+system|active\s+social\s+network|engaged\s+in\s+activities|regular\s+social\s+activities|not\s+feeling\s+lonely)\b',
]

# CONTEXTUAL EXCLUSIONS (apply within 3–6 tokens around the hit)
EXCLUSION_PATTERNS = [
    r'\b(isolation\s+(?:precautions?|room|gown|mask|airborne|droplet|contact))\b',  # infection control
    r'\b(isolation\s+(?:valve|transformer|circuit|power|lockout|tagout))\b',  # technical isolation
    r'\b(custody\s+hearing)\b',  # admin/legal event
    r'\b(isolation\s+protocols?|unit\s+isolation)\b',  # program/unit, not patient state
]

ISOLATION_PAT = regexify_list(ISOLATION_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)
RESOLUTION_PAT = regexify_list(RESOLUTION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=IsolationCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=IsolationCategory.EXCLUDED)
is_resolved = lambda **x: check_if_pattern_around(RESOLUTION_PAT, **dict(x, window=50),
                                                 return_concept=IsolationCategory.RESOLVED)

REGEXES = [
    (ISOLATION_PAT, IsolationCategory.YES, [is_negated, is_excluded, is_resolved])
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
