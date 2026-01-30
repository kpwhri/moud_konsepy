import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class HousingInsecurityCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDE = 2


HOUSING_INSECURITY_PATTERNS = [
    r'\b(homeless(ness)?|unhoused|house\s*(?:less|insecure)|no\s*(?:fixed|permanent|stable)\s*(?:address|residence|housing)|NFA)\b',
    r'\b((?:living|sleeping)\s+in\s+(?:a\s+)?(?:car|truck|van|RV|vehicle)s?)\b',
    r'\b(couch[-\s]?surf(?:ing|er)?|doubled[-\s]?up)\b',
    r'\b(shelter|emergency shelter|night shelter|drop[-\s]?in)\b',
    r'\b(transitional|temporary|bridge)\s+housing\b|\b((?:motel|hotel)|extended[-\s]?stay|SRO\short\W*term\W*rental)\b',
    r'\b(housing (?:insecurity|instabilit(?:y|ies)|unstable|precarious)|unstable\s+housing)\b',
    r'\b(frequent|multiple)\s+moves?\b|\bmoved\s+\d+\s+times?\b',
    r'\b(evict(?:ed|ion|ing)|eviction\s+notice|3[-\s]?day\s+notice|pay\s+or\s+quit|unlawful\s+detainer|UD\s+case)\b',
    r'\b(landlord\s+(?:dispute|conflict)\w*|lease\s+violation)\b',
    r'\b(behind\s+on\s+rent|rent\s+arrears|can(?:not|\'t)\s+pay\s+rent|unable\s+to\s+pay\s+rent)\b',
    r'\b(can(?:not|\'t)\s+afford\s+(?:rent|housing)|rent\s+too\s+high|rent\s+burden(?:ed)?|>\s*30%.*rent)\b',
    r'\b(utility|utilities)\s+(?:shut[-\s]?off|disconnection|cut\s+off)|unable\s+to\s+pay\s+utilities\b',
    r'\b(unsafe|uninhabitable|substandard)\s+(?:housing|conditions?)\b',
    r'\b(code\s+violations?|habitability\s+issues?)\b',
    r'\b(overcrowd(?:ed|ing)|too\s+many\s+people\s+(?:in|per)\s+(?:room|bedroom)s?)\b',
    r'\b(inadequate\s+sanitation|no\s+heat|no\s+running\s+water|no\s+electricity|mold|mil(?:d)?ew|pest(?:s)?|infestation)\b',
    r'\b(wait\s*list|waitlist)\s+for\s+(?:housing|Section\s*8|voucher|PSH)\b',
    r'\b(housing\s+voucher|Section\s*8|HCV)\s+(?:pending|applied|approved|expired)\b',
    r'\b(rapid\s+rehousing|RRH|permanent\s+supportive\s+housing|PSH)\b',
]

NEGATION_PATTERNS = [
    r'\b(denies?|no|not|without|negative\s+for|no\s+longer|resolved)\b',
    r'\b(stable\s+housing|permanently?\s+housed|now\s+housed|obtained\s+housing|housed\s+with\s+lease|owns?\s+home|mortgage)\b',
]

EXCLUSION_PATTERNS = [
    r'\b(animal|pet|dog|cat)\b(?:\W+\w+){0,3}?\W*(shelter)\b|\b(shelter)\b(?:\W+\w+){0,3}?\W*(animal|pet|dog|cat)\b',
    r'\b(camping)\b(?:(?:\W+\w+){0,3})\W*(vacation|trip|hiking|backpacking|national\s+park)\b',
]

HOUSING_INSECURITY_PAT = regexify_list(HOUSING_INSECURITY_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=HousingInsecurityCategory.NO)

REGEXES = [
    (EXCLUSION_PAT, HousingInsecurityCategory.EXCLUDE),
    (HOUSING_INSECURITY_PAT, HousingInsecurityCategory.YES, [is_negated])
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
