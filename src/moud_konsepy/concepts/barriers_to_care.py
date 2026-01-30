import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around, check_if_pattern_before, check_if_pattern_after

from moud_konsepy.utils import regexify_list


class BarriersToCareCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


BARRIERS_TO_CARE_PATTERNS = [
    #  Transportation barriers 
    r'\b(no|lack(?:s)?\s+of|limited)\s+(?:reliable\s+)?transportation\b',
    r'\b(cannot|can\'t|unable\s+to)\s+(?:afford\s+)?(?:gas|fare|transportation|uber|lyft|rides?)\b',
    r'\b(lives?\s+in\s+rural\s+area|rural\s+area\s+with\s+limited\s+transport)\b',
    r'\b(nearest\s+(?:specialist|clinic)\s+\d+\s+miles?\s+away)\b',
    r'\b(paratransit|non[-\s]?emergency\s+medical\s+transport(?:ation)?|NEMT)\b',
    r'\b(missed|no[-\s]?show(?:ed)?)\s+(?:appointment|visit)s?.{0,50}\b(transport|ride|bus|transit)\b',

    #  Financial / insurance barriers 
    r'\b(uninsured|underinsured|no\s+insurance\s+coverage)\b',
    r'\b(cannot|can\'t|unable\s+to)\s+afford\s+(?:copay(?:ment)?s?|medications?|meds?|labs?|imaging|care|visit|treatment)\b',
    r'\b(ration(?:ing|ed)\s+(?:meds?|medications?|insulin)\s+(?:due\s+to|because\s+of)\s+cost)\b',
    r'\b(delaying|deferred|postpon(?:e|ed))\s+(?:care|preventive\s+care)\s+(?:due\s+to|because\s+of)\s+(?:cost|financial\s+burden)\b',
    r'\b(high\s+deductible|cost\s+barrier|financial\s+burden)\b',

    #  Language / health literacy 
    r'\b(spanish[-\s]?speaking\s+only|limited\s+english\s+proficiency|LEP)\b',
    r'\b(interpreter\s+(?:needed|needs|required|requested|arranged)|needs?\s+(?:ASL|sign\s+language)\s+interpre(?:ter|ting))\b',
    r'\b(limited\s+health\s+literacy|low\s+literacy|difficulty\s+understanding\s+(?:instructions|materials|care\s+plan))\b',

    #  Discrimination in healthcare 
    r'\b(reported|reports?)\s+(?:prior\s+)?discrimination\s+(?:by|in)\s+(?:healthcare|care)\s+(?:providers?|system)\b',
    r'\bdiscriminat(?:ed|ion)\s+based\s+on\s+(?:race|language|disability|insurance)\b',
    r'\bhesitant\s+to\s+access\s+care\b',

    #  Scheduling / navigation barriers 
    r'\bworks?\s+nights?\b.{0,60}\b(?:appointments?|clinic)\b.{0,40}\bduring\s+work\s+hours\b',
    r'\b(cannot|can\'t|unable\s+to)\s+take\s+time\s+off\b',
    r'\b(evening|after[-\s]?hours)\s+appointments?\s+(?:needed|required|preferred)\b',
    r'\b(?:need|requir|prefer)\w*\s*(evening|after[-\s]?hours)\s+appointments?\b',
    r'\b(difficulty|trouble|struggl(?:e|ing))\s+(?:schedul(?:e|ing)|navigat(?:e|ing))\s+(?:the\s+)?(?:healthcare|care)\s+system\b',
    r'\bno\s+appointment\s+availability\b',
    r'\bnext\s+appointment\s+in\s+\d+\s+(?:weeks?|months?)\b',
    r'\blong\s+wait\s+times?\b',

    #  Childcare / caregiver conflicts 
    r'\b(lacks?|no)\s+child\s*care\b',
    r'\bunable\s+to\s+attend\s+appointments?\s+without\s+bringing\s+(?:\d+\s+)?(?:children|kids)\b',

    #  Provider shortage / access 
    r'\bprovider\s+shortage\b',
    r'\blimited\s+(?:primary\s+care|specialist)\s+availability\b',
    r'\bno\s+PCP\s+accepting\s+new\s+patients\b',

    #  Deaf/Hard of Hearing communication access 
    r'\b(deaf|hard\s+of\s+hearing)\b.{0,60}\b(video\s+relay\s+services?|VRS|did\s+not\s+accommodate|communication\s+access\s+plan)\b',

    #  Homelessness complicating continuity (as a barrier to care) 
    r'\bhomeless(?:ness)?\b.{0,60}\bcomplicat(?:es|ing)\s+(?:record|care)\s+continuity\b',
]

# Negation / low-risk (apply via token windowing; do NOT exclude recovery terms)
NEGATION_PATTERNS = [
    # Generic negation cues
    r'\b(denie[sd]|deny|no|not|without|negative\s+for)\b',
]

POSTNEGATION_PATTERNS = [
    # Generic negation cues
    r'\b(negative|none)\b',
]

# Exclusions (apply within ±4–6 tokens)
EXCLUSION_PATTERNS = [
    # Technical 'interpreter' (programming / tooling)
    r'\b(python|code|sql|javascript|java|r)\b.{0,20}\binterpreter\b',
    r'\binterpreter\b.{0,20}\b(python|code|sql|javascript|java|r)\b',

    # Networking / technical 'transport'
    r'\btransport\s+layer\b',
    r'\bTLS\b',

    # Admin/training/policy mentions of discrimination/copay/insurance, not patient barriers
    r'\bdiscrimination\b.{0,20}\b(training|module|policy|policies|memo|education|awareness)\b',
    r'\b(copay|copayment|insurance)\b.{0,15}\b(policy|policies|memo|update|notice)\b',

    # Childcare center administrative references
    r'\bchild\s*care\s+(?:center|programme?|program)\b',

    # Generic system announcements (optional)
    r'\bportal\b.{0,20}\bupdate\b',

    r'\breliable\s+transportation\b',
    r'\bcomprehensive\s+insurance\b',
    r'\binterpreter\s+available\b',
    r'\bno\s+financial\s+concerns\b',
    r'\bflexible\s+work\s+schedule\b',
    r'\bgood\s+health\s+literacy\b',
    r'\bno\s+scheduling\s+conflicts?\b',
]

BARRIERS_TO_CARE_PAT = regexify_list(BARRIERS_TO_CARE_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
POSTNEGATION_PAT = regexify_list(POSTNEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_prenegated = lambda **x: check_if_pattern_before(NEGATION_PAT, **x, return_concept=BarriersToCareCategory.NO)
is_postnegated = lambda **x: check_if_pattern_after(POSTNEGATION_PAT, **x, return_concept=BarriersToCareCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=BarriersToCareCategory.EXCLUDED)

REGEXES = [
    (BARRIERS_TO_CARE_PAT, BarriersToCareCategory.YES, [is_prenegated, is_postnegated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
