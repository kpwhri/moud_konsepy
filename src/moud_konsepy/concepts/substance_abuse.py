import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class SubstanceAbuseCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


SUBSTANCE_ABUSE_PATTERNS = [
    # Diagnoses
    r'\b((?:alcohol|opioid(?:s)?|opiate(?:s)?|heroin|fentanyl|meth(?:amphetamine)?|cocaine|crack|benzodiazepin(?:e|es)|benzos?|stimulants?|sedatives?|cannabis|marijuana|THC|hallucinogens?|PCP|MDMA|ecstasy|kratom|inhalants?|polysubstance)\s+(?:use\s+disorder|abuse|dependen(?:t|ce)))\b',
    r'\b(substance\s+use\s+disorder|drug\s+(?:abuse|dependence))\b',
    r'\b(AUD|OUD|CUD|SUD)\b',

    # Active use / quantity
    r'\b(drinks?\s+\d+\+?\s+(?:beers?|shots?|drinks?)\s+(?:daily|per\s+day)|drinks?\s+daily|daily\s+drinking)\b',
    r'\b(uses?\s+(?:heroin|fentanyl|meth(?:amphetamine)?|cocaine|crack|marijuana|cannabis|THC)\s+(?:daily|every\s+day|2x\/?day|twice\s+daily|3x\/?week|weekly))\b',
    r'\b(recent\s+(?:alcohol|cocaine|heroin|meth(?:amphetamine)?|cannabis|marijuana)\s+use|admits?\s+to\s+use)\b',

    # Prescription misuse
    r'\b(prescription\s+(?:opioid|benzo(?:diazepine)?|stimulant)\s+(?:misuse|overuse)|taking\s+more\s+than\s+prescribed|early\s+refills?|refill\s+early|doctor\s+shopping|multiple\s+prescribers|lost\s+prescriptions?)\b',

    # Overdose / ED care
    r'\b(overdos(?:e|ed)|OD\b(?!\s*(?:eye|ocular|vision)))\b',
    r'\b(naloxone|narcan)\b',
    r'\b(?:ED|ER|emergency\s+department)\s+visit(?:s)?\s+(?:for|due\s+to)\s+(?:intoxication|overdose|alcohol|drugs?)\b',

    # Withdrawal / physiology
    r'\b(withdrawal|withdrawal\s+symptoms?|DTs?|delirium\s+tremens|CIWA|COWS|cravings?|tolerance)\b',

    # Functional / legal impact
    r'\b(work\s+(?:performance|attendance)\s+(?:declining|issues?)|lost\s+(?:job|employment)|relationship\s+(?:problems?|strain)|legal\s+(?:issues?|troubles?)|DUI|DWI)\b',
    r'\b(cannot|can\'t)\s+sleep\s+without\s+(?:cannabis|marijuana|THC|alcohol)\b',

    # Recovery / treatment / monitoring
    r'\b(in\s+recovery|abstinen(?:t|ce)|sober(?:\s+for)?\s+\d+\s+(?:months?|years?))\b',
    r'\b(Alcoholics\s+Anonymous|AA)\b',
    r'\b(Narcotics\s+Anonymous|NA\s+(?:meetings?|sponsorship|sponsor|attendance))\b',
    r'\b(relapse\s+(?:risk|triggers?|prevention|assessed))\b',
    r'\b(MAT|medication[-\s]?assisted\s+treatment|buprenorphine|suboxone|methadone|naltrexone|vivitrol|acamprosate|disulfiram)\b',
    r'\b(intensive\s+outpatient\s+treatment|intensive\s+outpatient|IOP|detox|residential\s+treatment|rehab)\b',
    r'\b(urine\s+drug\s+screen|UDS|toxicology\s+screen|tox\s+screen)\s+(?:positive|neg(?:ative)?|compliant)\b',
    r'\b(benzodiazepin(?:e|es)|benzos?|opioids?)\b(?:(?:\W+\w+){0,3})\b(taper|wean(?:ing)?)\b',
]

# Negation / low-risk (apply via token windowing; do NOT exclude recovery terms)
NEGATION_PATTERNS = [
    r'\b(denies?|no|not|without|negative\s+for|never)\b',
    r'\b(no\s+(?:current\s+)?(alcohol|drug|substance)\s+use|no\s+history\s+of\s+(?:SUD|substance\s+use)|UDS\s+negative|tox\s+screen\s+negative|drinks?\s+socially|occasional\s+alcohol)\b',
]

# Exclusions (apply within ±4–6 tokens)
EXCLUSION_PATTERNS = [
    r'\bOD\b(?=.*\b(eye|ocular|vision|glasses|refraction|retina|fundus|contact\s+lenses)\b)',
    r'\bAA\b(?=.*\b(battery|batteries|degree|associate|assoc\.)\b)',
    r'\bNA\b(?!\s*(?:meeting|meetings|sponsor|sponsorship|group|Narcotics\s+Anonymous)\b)',
    r'\b(withdrawal\s+of\s+(?:care|treatment|life\s+support))\b',
    r'\b(elder|child|intimate\s+partner|domestic)\s+abuse\b',
    r'\b(insulin|oxygen|steroid|ventilator)\s+dependen(?:t|ce)\b',
]

SUBSTANCE_ABUSE_PAT = regexify_list(SUBSTANCE_ABUSE_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=SubstanceAbuseCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=SubstanceAbuseCategory.EXCLUDED)

REGEXES = [
    (SUBSTANCE_ABUSE_PAT, SubstanceAbuseCategory.YES, [is_negated, is_excluded])
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
