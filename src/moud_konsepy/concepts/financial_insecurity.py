import enum

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class FinancialInsecurityCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


FINANCIAL_INSECURITY_PATTERNS = [
    # Poverty line / FPL
    r'\b(\d{1,3}%\s+of\s+(?:the\s+)?federal\s+poverty\s+line|FPL)\b',
    r'\b(income\s+(?:below|at|near)\s+(?:the\s+)?(?:poverty\s+(?:line|level)|FPL))\b',
    r'\b(low\s+income|no\s+income)\b',

    # Inability to pay for essentials
    r'\b(cannot|can\'t|unable\s+to)\s+afford\s+(?:rent|mortgage|utilities|electric(?:ity)?|heat|water|gas|medications?|prescriptions?|copays?|copayments?|transportation|child\s*care|food|groceries)\b',
    r'\b(behind|late)\s+on\s+(?:rent|utilities|bills?|payments?)\b',
    r'\b(utility|utilities)\s+(?:shut[-\s]?off|disconnection)\s+notice\b',
    r'\b(ration(?:ing|ed)|skipping)\s+(?:medications?|insulin|meals?)\b',

    # Debt burdens
    r'\b(medical\s+debt|hospital\s+bills?)\b',
    r'\b(hospital\s+bills?\s+total\s+\$?\d[\d,]*(?:\.\d{2})?)\b',
    r'\b(credit\s+card\s+debt|student\s+loan\s+debt|in\s+collections|sent\s+to\s+collections)\b',
    r'\b(debt[-\s]?to[-\s]?income\s+ratio\s+\d+%?)\b',
    r'\b(payment\s+plan\s+(?:being\s+negotiated|set\s+up|requested))\b',

    # Assistance programs (enrolled / applying / receiving)
    r'\b(enrolled|receiving|appl(?:ied|ying)|on)\s+(?:SNAP|food\s+stamps|EBT|TANF|LIHEAP|WIC|Medicaid|CHIP)\b',
    r'\b(eligible\s+for)\s+(?:SNAP|TANF|LIHEAP|WIC|Medicaid|CHIP)\b',

    # Affording meds / care (explicit)
    r'\b(cannot|can\'t|unable\s+to)\s+afford\s+(?:medications?|medication\s+copay(?:s|ments)?)\b',
    r'\b(delay(?:ing|ed)\s+(?:care|preventive\s+care)\s+(?:due\s+to|because\s+of)\s+(?:cost|financial\s+burden))\b',

    # Employment instability affecting income
    r'\b(unemployed|laid\s+off|underemployed|hours\s+reduced|gig\s+work)\b',
    r'\b(unemployment\s+benefits?\s+(?:exhausted|ended|pending|appl(?:ied|ying)))\b',

    # Savings / emergency funds
    r'\b(no\s+savings|no\s+emergency\s+funds?)\b',

    # Financial literacy / counseling
    r'\b(limited|low)\s+financial\s+literacy\b',
    r'\b(linked|referred)\s+to\s+financial\s+counsel(?:ing|or|ing\s+services?)\b',

    # Amount cues from examples
    r'\b\$\d[\d,]*(?:\.\d{2})?\b(?=.*\b(debt|bills?|income|wages?)\b)',
    r'\blow\s*wages\b',
    r'\bno\s*income\b',
]

NEGATION_PATTERNS = [
    # Generic negation cues (apply ≤6 tokens before a positive)
    r'\b(denie[sd]|deny|not|without|negative\s+for)\b',

    # Stability / resolution phrases near a target
    r'\b(?:no|denie[sd])\s+financial\s+(?:concerns?|stress|strain|insecurity|barriers?)\b',
    r'\bbills?\s+(?:paid\s+up[-\s]?to[-\s]?date|current)\b|\butilities\s+current\b|\brent\s+current\b',
    r'\b(insurance\s+active|coverage\s+restored)\b',
    r'\b(financial\s+assistance|charity\s+care)\s+(?:approved|granted)\b',
    r'\b(payment\s+plan\s+in\s+place\s+and\s+affordable)\b',
    r'\b(stable|full[-\s]?time)\s+employment\b|\bhours\s+restored\b',
    r'\b(adequate\s+savings|emergency\s+fund\s+available)\b',
    r'\bdeclined\s+financial\s+assistance\s+due\s+to\s+adequate\s+income\b',
]

EXCLUSION_PATTERNS = [
    # Admin/finance operations not indicating insecurity
    r'\brevenue\s+cycle\b|\bfinancial\s+clearance\b|\bfinancial\s+counseling\s+appointment\s+scheduled\b(?!.*\bfor\s+debt|inability\s+to\s+pay\b)',
    r'\bbilling\s+(?:policy|policies|memo|update)\b|\bpolicy\s+memo\b',
    r'\bprice\s+(?:estimate|estimator|transparency)\b',
    r'\bpayment\s+posted\b|\bbalance\s+zero\b|\brefund\s+issued\b',
    r'\bno\s*debt\b',

    # Payment instruments / devices (non‑signal)
    r'\b(credit|debit)\s+card\s+(?:on\s+file|terminal|machine|reader)\b',

    # Non‑patient program mentions (events/training)
    r'\b(training|outreach|fair|info\s+session)\b.{0,12}\b(SNAP|TANF|LIHEAP|WIC|Medicaid|CHIP)\b',

    # Technical/business contexts
    r'\bfinancial\s+model(?:ing)?\b|\bbudget\s+meeting\b|\bgrant\s+funding\b',

    # PII/admin numbers (not insecurity)
    r'\b(account\s+number|routing\s+number|bank\s+account|SSN)\b',
]

FINANCIAL_INSECURITY_PAT = regexify_list(FINANCIAL_INSECURITY_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=FinancialInsecurityCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=FinancialInsecurityCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, FinancialInsecurityCategory.EXCLUDED),
    (FINANCIAL_INSECURITY_PAT, FinancialInsecurityCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
