import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class LegalProblemsCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


LEGAL_PROBLEMS_PATTERNS = [
    # --- Charges / Court dates / Proceedings ---
    r"\b(pending|active)\s+(?:criminal\s+)?charges?\b",
    r"\bcharged\s+with\b",
    r"\bawaiting\s+trial\b",
    r"\btrial\s+date\b",
    r"\bcourt\s+(?:date|hearing|appearance|case)\b",
    r"\b(arraign(?:ment|ed)|sentenc(?:e|ing)|pre[-\s]?trial\s+hearing)\b",
    r"\b(drug|mental\s+health|veterans?)\s+court\b",

    # --- Incarceration / Confinement / DOC ---
    r"\b(incarcerat(?:ed|ion)|in\s+(?:jail|prison)|jailed|imprisoned)\b",
    r"\b(released\s+from\s+(?:jail|prison|incarceration)|recently\s+released)\b",
    r"\bsolitary\s+confinement\b",
    r"\b(Department|Dept\.?)\s+of\s+Corrections\b",

    # --- Probation / Parole / Supervision ---
    r"\b(?:on|under)\s+(?:felony\s+)?probation\b",
    r"\b(?:on|under)\s+parole\b",
    r"\bprobation\s+officer\b",
    r"\bparole\s+officer\b",
    r"\b(?:probation|parole).{0,40}\b(supervision|reporting)\s+requirements?\b",

    # --- Warrants ---
    r"\b(outstanding|active)\s+(?:arrest|bench)?\s*warrants?\b",
    r"\b(arrest|bench)\s+warrants?\b",

    # --- Convictions / Status ---
    r"\b(felony|misdemeanor)\s+convictions?\b",
    r"\bfelon\b",

    # --- Protective / Restraining / No-contact orders ---
    r"\b(protective\s+order|order\s+of\s+protection|protection\s+order|restraining\s+order|no[-\s]?contact\s+order|DVPO)\b",
    r"\bdomestic\s+violence\s+(?:case|charges?|order|protective\s+order)\b",

    # --- Court-ordered treatment / Legal status / Legal aid ---
    r"\bcourt[-\s]?ordered\s+(?:treatment|therapy|classes?|community\s+service)\b",
    r"\blegal\s+(?:status|issues?|problems?|matters?)\b",
    r"\b(needs?\s+(?:lawyer|attorney|legal\s+representation)|public\s+defender|legal\s+aid\s+referral)\b",

    # --- Spanish (optional) ---
    r"\b(cargos?\s+pendientes|caso\s+penal|fecha\s+de\s+corte|cita\s+en\s+la\s+corte)\b",
    r"\b(orden\s+de\s+(?:arresto|protecci[oó]n|restricci[oó]n)|orden\s+de\s+no\s+contacto)\b",
    r"\b(encarcelad[oa]|prisi[oó]n|c[aá]rcel|liberad[oa]\s+recientemente)\b",
    r"\b(en\s+libertad\s+condicional|en\s+parole)\b",
    r"\b(abogad[oa]|defensor\s+p[úu]blico|asistencia\s+legal)\b",
]

NEGATION_PATTERNS = [
    # Generic negation cues
    r"\b(denies?|no|not|without|negative\s+for)\b",

    # Specific legal resolutions / absence
    r"\bno\s+(?:pending|active)\s+charges?\b",
    r"\bcharges?\s+(?:dropped|dismissed)\b",
    r"\bcase\s+(?:dismissed|closed|resolved|adjudicated)\b",
    r"\bno\s+(?:warrants?|arrest\s+warrants?)\b",
    r"\brecord\s+(?:expunged|sealed)\b",
    r"\bcompleted\s+(?:probation|parole)\b",
    r"\bnot\s+on\s+(?:probation|parole)\b",
    r"\bprotective\s+order\s+(?:expired|lifted|dissolved|quashed)\b",
    r"\bno\s+court\s+(?:date|hearing|appearance)\b",
    r"\bno\s+legal\s+(?:issues?|problems?|matters?)\b",
]

EXCLUSION_PATTERNS = [
    # Clinical trials (avoid false positives on "trial")
    r"\b(randomi[sz]ed|clinical|drug|device|phase\s+[ivx]+)\s+trial\b",
    r"\btrial\b.{0,20}\b(placebo|arm|blinded|mask(?:ed|ing)|enroll(?:ment|ed))\b",

    # Case management (not legal case)
    r"\bcase\s+(?:manager|management)\b",

    # Billing/financial "charges" and charge nurse; device charging
    r"\b(billing|medical|service)\s+charges?\b",
    r"\bcharges?\b.{0,15}\b(billing|copay|insurance|revenue)\b",
    r"\bcharge\s+nurse\b",
    r"\b(charging|charge)\b.{0,20}\b(phone|device|battery|cable)\b",

    # Employment probationary period (not criminal probation)
    r"\bprobationary\s+period\b",

    # Warranty vs arrest warrant
    r"\bwarrant(?:y|ies)\b",

    # Technical/admin noise
    r"\bcase\s+number\b",  # administrative case ref without court/legal context
    r"\bsupport\s+case\b",  # IT support case
]

LEGAL_PROBLEMS_PAT = regexify_list(LEGAL_PROBLEMS_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=LegalProblemsCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=LegalProblemsCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, LegalProblemsCategory.EXCLUDED),
    (LEGAL_PROBLEMS_PAT, LegalProblemsCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
