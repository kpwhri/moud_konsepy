import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class FoodInsecurityCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3
# ----------------------------------
# Food Insecurity — POSITIVE patterns
# ----------------------------------
FOOD_INSECURITY_PATTERNS = [
    # Direct terms
    r"\b(food\s+insecurity|food[-\s]?insecure)\b",
    r"\b(not\s+enough\s+to\s+eat|insufficient\s+food|food\s+often\s+runs\s+out)\b",
    r"\b(skipping|skips)\s+meals?\b|\bgo(es|ing)?\s+without\s+eating\b",
    r"\b(prioritiz(?:ing|es)\s+feeding\s+children|children\s+eat\s+first)\b",

    # Assistance programs / usage
    r"\b(SNAP|EBT|CalFresh|WIC|food\s+stamps|TEFAP)\b",
    r"\b(food\s+pantr(?:y|ies)|food\s+bank|community\s+meal\s+programs?)\b",
    r"\b(enrolled|enrolling|receives?|applying|application\s+in\s+process)\s+(?:SNAP|WIC|EBT|CalFresh|food\s+stamps)\b",

    # Access limitations / food desert
    r"\b(food\s+desert)\b|\bnearest\s+grocery\s+store\s+\d+\s+miles?\s+away\b",
    r"\b(relies?\s+on\s+convenience\s+store|limited\s+produce\s+options)\b",

    # Nutrition / health impact from access problems
    r"\b(malnutrition|underweight)\b"
    r"(?:food\s+insecurity|limited\s+food\s+access)\b",
    r"\b(cannot|can\'t|unable\s+to)\s+afford\s+(?:food|groceries|diabetes[-\s]?appropriate\s+foods)\b",
    r"\b(diet\s+primarily\s+(?:processed|low[-\s]?nutrient|energy[-\s]?dense))\b",
    r"\blimited\s+food\s+access\b",
    r"\bfood\s+gaps?\b",

]

# ----------------------------------------
# Food Insecurity — NEGATION / RESOLUTION
# ----------------------------------------
NEGATION_PATTERNS = [
    # Generic negation
    r"\b(denies?|no|not|without|negative\s+for)\b",

    # Adequate access / resolution
    r"\badequate\s+(?:food|groceries)\s+access\b|\bsufficient\s+food\b",
    r"\bSNAP|WIC|EBT\b.{0,20}\b(approved|started|benefits\s+began)\b(?!.*\bfood\s+gaps\b)",
    r"\breceives?\s+regular\s+meals?\b|\bmeals\s+on\s+wheels\b",
    r"\bnot\s+skipping\s+meals\b|\bno\s+concerns\s+about\s+food\b",
]

EXCLUSION_PATTERNS = [
    # Clinical nutrition contexts not about access
    r"\bfood\s+allerg(?:y|ies)\b|\bceliac\b|\bgluten[-\s]?free\b|\blactose\s+intoleran\w+\b",
    r"\bfasting\b.{0,15}\b(labs?|bloodwork)\b|\bNPO\b",  # fasting for labs/procedures
    r"\bdiet(?:ary)?\s+counseling\b.{0,30}\b(weight\s+loss|keto|paleo|vegan|bariatric)\b",

    # Admin/training
    r"\b(SNAP|WIC|CalFresh)\b.{0,15}\b(training|outreach|fair|info\s+session)\b",

    # Events/fundraising not patient-specific
    r"\bfood\s+bank\b.{0,15}\b(fundraiser|donation\s+drive|volunteer)\b",
]

FOOD_INSECURITY_PAT = regexify_list(FOOD_INSECURITY_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=FoodInsecurityCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=FoodInsecurityCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, FoodInsecurityCategory.EXCLUDED),
    (FOOD_INSECURITY_PAT, FoodInsecurityCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
