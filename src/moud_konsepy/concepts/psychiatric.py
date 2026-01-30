import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class PsychiatricCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


PSYCHIATRIC_PATTERNS = [
    # Diagnosed disorders (common + acronyms)
    r'\b(major\s+depress(?:ive|ion)\s+disorder|MDD)\b',
    r'\b(bipolar\s+(?:I|II)\s+disorder|bipolar\s+disorder)\b',
    r'\b(generalized\s+anxiety\s+disorder|GAD)\b',
    r'\b(ptsd|post[-\s]?traumatic\s+stress\s+disorder)\b',
    r'\b(schizoaffective|schizophreni(?:a|form)|schizophrenia\s+spectrum\s+disorder)\b',
    r'\b(adjustment\s+disorder(?:\s+with\s+(?:anxious|depressed)\s+mood)?)\b',
    r'\b(panic\s+disorder|panic\s+attacks?)\b',
    r'\b(ocd|obsessive[-\s]?compulsive\s+disorder)\b',
    r'\b(adhd|attention[-\s]?deficit(?:\/hyperactivity)?\s+disorder)\b',

    # Active symptoms
    r'\b(hallucinations?|auditory\s+hallucinations?|visual\s+hallucinations?|command\s+hallucinations?)\b',
    r'\b(delusion(?:s|al)|paranoia|psychosis|psychotic)\b',
    r'\b(manic|mania|hypomanic|hypomania)\b',
    r'\b(depressed\s+mood|anhedonia|worthlessness|hopelessness|guilt|tearful)\b',
    r'\b(anxiety|anxious|hypervigilance|nightmares|flashbacks)\b',
    r'\b(sleep\s+disturbance|insomnia)\b',
    r'\b(panic\s+attacks?\s*\d+x\/?(?:week|mo|month))\b',

    # Suicidality / homicidality (screening and status)
    r'\b(suicidal\s+ideation|SI\b(?!\w)|suicidality|suicide\s+risk)\b',
    r'\b(homicidal\s+ideation|HI\b(?!\w))\b',
    r'\b(suicide\s+safety\s+plan|safety\s+plan\s+completed)\b',

    # Hospitalization / care setting
    r'\b(psych(?:iatric)?\s+hospital(?:ization|ized|stay)|inpatient\s+psychiatr(?:y|ic))\b',
    r'\b(psychiatric\s+urgent\s+care|crisis\s+stabilization)\b',

    # Psychotropic medication management
    r'\b(on|started|restart(?:ed)?|titrating|discharged\s+on)\s+(?:sertraline|fluoxetine|paroxetine|citalopram|escitalopram|venlafaxine|duloxetine|bupropion|mirtazapine|trazodone)\b',
    r'\b(on|started|restart(?:ed)?|titrating|discharged\s+on)\s+(?:lithium|valproate|divalproex|lamotrigine|carbamazepine)\b',
    r'\b(on|started|restart(?:ed)?|titrating|discharged\s+on)\s+(?:aripiprazole|olanzapine|quetiapine|risperidone|ziprasidone|lurasidone|clozapine)\b',
    r'\b(buspirone|propranolol\s+for\s+anxiety|prazosin\s+for\s+nightmares)\b',
    r'\b(medication\s+(?:adjustment|changes?)\s+due\s+to\s+side\s+effects|psychotropic\s+medication\s+management)\b',

    # Therapy / services
    r'\b(cognitive\s+behavioral\s+therapy|CBT|trauma[-\s]?focused\s+therapy|exposure\s+therapy|supportive\s+counseling|psychiatry\s+follow[-\s]?up)\b',
    r'\b(referred\s+to\s+(?:psychiatry|psychology|therapy|counseling))\b',
    r'\b(veteran\s+services\s+coordinator|case\s+management\s+for\s+mental\s+health)\b',

    # Functional impact
    r'\b(affecting|impairing)\s+(?:work|school|social|daily)\s+(?:function(?:ing)?|performance)\b',

    # Quantified dosing / examples alignment
    r'\bsertraline\s+\d{2,3}\s*mg\b|\blithium\b.*?\b(?:olanzapine|quetiapine)\b|\b2nd[-\s]?generation\s+antipsychotic\b',
]

NEGATION_PATTERNS = [
    # Generic negation cues (use ≤6 tokens before a positive)
    r'\b(denies?|no|not|without|negative\s+for)\b',

    # Specific denials / resolved statuses
    r'\bSI\b\s*(?:/|and)?\s*HI\b\s*negative\b|\b(suicidal|homicidal)\s+ideation\s+(?:screened\s+)?negative\b',
    r'\bdenies?\s+(?:suicidal|homicidal)\s+ideation\b',
    r'\bpsychosis\s+ruled\s+out\b|\bno\s+psychosis\b|\bno\s+hallucinations\b|\bno\s+delusions\b',
    r'\bno\s+(?:depression|anxiety|manic\s+symptoms?)\b',
    r'\bpsychiatric\s+symptoms?\s+(?:resolved|improved|in\s+remission)\b',
    r'\bstable\s+on\s+(?:current\s+)?medication\b|\bno\s+side\s+effects\b',
    r'\bno\s+history\s+of\s+psychiatric\s+hospitalization\b',
]

EXCLUSION_PATTERNS = [
    # Nonclinical/administrative uses of terms
    r'\brisk\s+management\s+plan\b',  # generic admin 'safety plan'
    r'\btrial\b.{0,20}\b(placebo|arm|blinded|mask(?:ed|ing)|randomi[sz]ed)\b',  # research context
    r'\bcase\s+management\b(?!.*\bmental\s+health\b)',  # generic case mgmt not mental health
    r'\bbehavioral\s+interview\b|\bbehavioral\s+assessment\b(?!.*\bclinic|patient)\b',

    # Technical / device / non-psychiatric uses
    r'\bpsychosis\b in \bParkinson\'?s\b|\bleukoencephalopathy\b',  # medical differentials (optional stricter filter)
    r'\bOCD\b(?=.*\b(cleaning|organizing|joke|humor)\b)',  # casual nonclinical use
    r'\bADHD\b(?=.*\b(meme|trend|joke|self[-\s]?diagnosed)\b)',  # casual nonclinical use

    # Safety terms outside mental-health context
    r'\bpatient\s+safety\s+plan\b(?=.*\bfalls?|pressure\s+injury|handoff)\b',

    # Admin-only appointment text with no psych signal
    r'\bappointment\s+scheduled\b(?!.*\bpsychiat|therapy|counsel)\b',
]

PSYCHIATRIC_PAT = regexify_list(PSYCHIATRIC_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=PsychiatricCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=PsychiatricCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, PsychiatricCategory.EXCLUDED),
    (PSYCHIATRIC_PAT, PsychiatricCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
