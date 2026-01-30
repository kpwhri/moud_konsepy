import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class TransitionsCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


TRANSITIONS_OF_CARE_PATTERNS = [
    # Hospital / ED discharge and follow-up
    r'\b(discharged\s+from\s+(?:inpatient|psychiatr(?:y|ic)|hospital(?:ization)?)|hospital\s+discharge|post[-\s]?discharge|recent(?:ly)?\s+discharged)\b',
    r'\b(post[-\s]?(?:ed|er)|recent)\s+(?:ed|er|emergency\s+department)\s+(?:visit|discharge)s?\b',
    r'\b(ed|er|emergency\s+department)\s+follow[-\s]?up\b',

    # Transfers / transitions of care
    r'\btransferred?\s+care\s+from\b.*?\bto\b',
    r'\btransition(?:ing)?\s+from\s+p(?:a|ae)diatric\s+to\s+adult\b.*?(?:clinic|care|rheumatology|medicine)?',
    r'\btransition(?:s)?\s+of\s+care\b|\bTOC\b|\bTCM\s+(?:call|outreach|completed)\b',
    r'\bhandoff\s+(?:to|from)\s+(?:hospital|clinic|provider|service)\b',

    # PCP / system changes / establishing care / records movement
    r'\bchanged?\s+(?:PCP|primary\s+care\s+provider)\b|\bnew\s+PCP\b|\bchanged?\s+(?:providers?|systems?)\b',
    r'\bestablish(?:ed|ing)\s+(?:care|in\s+our\s+clinic)\b|\bnew\s+patient\s+intake\b',
    r'\b(previous|outside)\s+records?\s+(?:requested|obtained|received|pending)\b',
    r'\b(care\s+summary\s+sent|continuity\s+of\s+care\s+document|CCD)\b',

    # Referrals / specialist onboarding
    r'\breferr(?:ed|al)\s+to\s+(?:[a-z]+ology|specialist|clinic)\b|\bconsult\s+to\s+(?:[a-z]+ology|service|specialist)\b',
    r'\bnew\s+specialist\b|\bfirst\s+visit\s+with\s+specialist\b',

    # Insurance changes / coverage gaps
    r'\b(loss\s+of\s+insurance\s+coverage|lost\s+insurance|gap\s+in\s+coverage|coverage\s+gap)\b',
    r'\bchange(?:d)?\s+(?:insurance|plan|coverage)\b|\bnew\s+insurance\s+plan\b',
    r'\bapplying\s+for\s+(?:Medicaid|ACA|exchange)\b|\bplan\s+switch\b|\bbridge\s+prescriptions?\b',

    # Care coordination / communication
    r'\bcomplex\s+care\s+coordination\s+(?:required|needs?)\b|\bcare\s+coordinator\s+assigned\b|\bcare\s+coordination\s+gaps?\b',
    r'\bcommunication\s+barriers?\s+between\s+providers?\b|\bprovider\s+communication\s+issues?\b',
    r'\bcare\s+plan\s+(?:updated|shared|sent)\b',

    # Medication reconciliation
    r'\bmedication\s+reconciliation\b|\bmed\s+recon(?:ciliation)?\b',
    r'\bmedication\s+reconciliation\b.{0,40}\b(needs?|needed|pending|discrepanc(?:y|ies)|required|to\s+be\s+completed|incomplete|performed|completed)\b',

    # Moves/relocation tied to establishing/transitioning care
    r'\brecently\s+moved\s+(?:to|back\s+to)\s+(?:the\s+)?(?:area|region|state|city)\b',
    r'\brecently\s+moved\b.{0,80}\b(establish(?:ed|ing)\s+care|records?\s+requested|new\s+patient\s+intake)\b',
]


NEGATION_PATTERNS = [
    # Generic negation cues (apply within ≤6 tokens before a positive)
    r'\b(denies?|no|not|without|negative\s+for)\b',

    # Specific denials / stability near TOC items
    r'\bno\s+(?:recent\s+)?(hospitalizations?|ed\s+visits?|discharges?)\b',
    r'\bno\s+change\s+in\s+(?:pcp|provider|insurance|coverage)\b',
    r'\bno\s+referral\s+needed\b',
    r'\bcontinuity\s+of\s+care\s+maintained\b',
    r'\badequate\s+provider\s+communication\b|\bno\s+communication\s+barriers?\b',
    r'\bno\s+care\s+coordination\s+needs?\b',

    # Resolved / completed items that negate active transition risk
    r'\bmedication\s+reconciliation\s+completed\s+(?:without\s+discrepanc(?:y|ies)|and\s+up\s+to\s+date)\b',
    r'\brecords?\s+(?:up[-\s]?to[-\s]?date|already\s+received|available)\b',
    r'\bstable\s+in\s+outpatient\s+care\b|\bremains?\s+with\s+same\s+provider\b|\bremains?\s+on\s+same\s+insurance\b',
]


EXCLUSION_PATTERNS = [
    # Technical/file/data transfers & IT migrations
    r'\b(file|data|image|dicom|pacs|hl7|ftp|sftp|network|etl|database|system)\b.{0,8}\btransfer\b',
    r'\btransfer\b.{0,8}\b(file|data|image|dicom|pacs|hl7|ftp|sftp|network|etl|database|system)\b',
    r'\bdata\s+migration\b|\bsystem\s+go[-\s]?live\b|\behr\s+transition\s+(?:project|plan)\b',

    # Mobility/therapy “transfers” (PT/OT), not care-setting transitions
    r'\b(sit[-\s]?to[-\s]?stand|stand[-\s]?pivot|bed[-\s]?to[-\s]?chair|bedside)\b.{0,8}\btransfer\b',
    r'\btransfer\b.{0,8}\b(bench|board|gait|wheelchair|walker|lift)\b',
    r'\btransfer\s+training\b',

    # Non-clinical “transition” usage
    r'\btransition\s+lenses\b|\bgender\s+transition\b|\btransition\s+of\s+power\b',

    # Policy/admin mentions not patient-specific
    r'\b(insurance|coverage|plan)\b.{0,12}\b(policy|memo|bulletin|notice|training)\b',
    r'\borganizational?\s+transition\b',
]

TRANSITIONS_OF_CARE_PAT = regexify_list(TRANSITIONS_OF_CARE_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=TransitionsCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=TransitionsCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, TransitionsCategory.EXCLUDED),
    (TRANSITIONS_OF_CARE_PAT, TransitionsCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
