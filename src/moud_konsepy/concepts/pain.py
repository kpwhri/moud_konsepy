import enum
import re

from konsepy.rxsearch import search_all_regex_func
from konsepy.context.contexts import check_if_pattern_around

from moud_konsepy.utils import regexify_list


class PainCategory(enum.Enum):
    YES = 1
    NO = 0
    EXCLUDED = 2
    RESOLVED = 3


# -----------------------
# Pain — POSITIVE patterns
# -----------------------
PAIN_PATTERNS = [
    # General / acute / chronic pain mentions
    r"\b(chronic|recurrent|persistent)\s+pain\b",
    r"\bacute\s+(?:post[-\s]?surgical|postoperative|injur(?:y|ies))\s+pain\b",
    r"\b(\d{1,2}(?:[-–]\d{1,2})?/10)\b\s*(?:pain|severity)?",  # NRS pain score like 6-7/10 or 8/10
    r"\bpain\s+(?:score|severity)\s+\d{1,2}/10\b",
    r"\b(fibromyalgia|migraine(?:s)?|headaches?|osteoarthritis|CRPS|complex\s+regional\s+pain\s+syndrome|post[-\s]?herpetic\s+neuralgia|sciatica)\b",

    # Neuropathic pain descriptors
    r"\b(neuropathic\s+pain|diabetic\s+peripheral\s+neuropathy|radiculopathy)\b",
    r"\b(burning|shooting|tingling|electric|stabbing)\s+pain\b",
    r"\b(allodynia|hyperalgesia)\b",

    # Nociceptive/musculoskeletal/visceral
    r"\b(musculoskeletal|visceral)\s+pain\b",
    r"\b(lower\s+back|lumbar|cervical|knee|shoulder|hip|thoracic)\s+pain\b",

    # Impact on function / life
    r"\b(pain)\s+(?:interferes?\s+with|limiting|limits?|affecting)\s+(?:work|ADLs?|sleep|mood|social|function(?:ing)?)\b",
    r"\b(significantly|severely)\s+impacting\s+(?:function|activities)\b",

    # Medications / management (analgesics, neuropathic agents)
    r"\b(on|started|trial(?:ed|ing)|titrating)\s+(?:acetaminophen|ibuprofen|naproxen|NSAIDs?|tramadol|oxycodone|hydrocodone|morphine|hydromorphone|fentanyl)\b",
    r"\b(on|started|trial(?:ed|ing)|titrating)\s+(?:gabapentin|pregabalin|duloxetine|amitriptyline|nortriptyline|topiramate|botox)\b",
    r"\b(pain\s+management|pain\s+clinic|nerve\s+block|epidural\s+injection|pain\s+psychology)\b",

    # Post‑op pain
    r"\bpost[-\s]?surgical\s+pain\b|\b\d+\s+days?\s+post[-\s]?(?:op|operative|appendectomy|surgery)\b.*\bpain\b",
]

# -------------------------------------
# Pain — NEGATION / RESOLUTION patterns
# -------------------------------------
NEGATION_PATTERNS = [
    # Generic negation
    r"\b(denies?|no|not|without|negative\s+for)\b",

    # Resolved / controlled
    r"\bpain\s+(?:resolved|improved|controlled|well[-\s]?controlled|at\s+baseline)\b",
    r"\bNRS\s*0/10\b|\bpain\s+score\s+0/10\b|\bno\s+pain\s+today\b",
    r"\bcomfortable\b|\bno\s+longer\s+painful\b",
    r"\bno\s+(?:tenderness|allodynia|hyperalgesia)\b",
]

# ----------------------------------------------------
# Financial Insecurity — EXCLUSIONS (non‑patient/admin)
#   (Drop when these contexts are present near a hit)
# ----------------------------------------------------
# -----------------------------
# Pain — EXCLUSION patterns (noise)
# -----------------------------
EXCLUSION_PATTERNS = [
    # Business/tech idioms
    r"\bpain\s+points?\b",
    r"\bno\s+pain,\s*no\s+gain\b",

    # Admin-only policies unrelated to a patient’s condition
    r"\bpain\s+management\s+(?:policy|policy\s+memo|training)\b",

    # Non-clinical content
    r"\bpaint\b",  # guard against OCR errors; 'paint' is common false read
]

PAIN_PAT = regexify_list(PAIN_PATTERNS)
NEGATION_PAT = regexify_list(NEGATION_PATTERNS)
EXCLUSION_PAT = regexify_list(EXCLUSION_PATTERNS)

is_negated = lambda **x: check_if_pattern_around(NEGATION_PAT, **x, return_concept=PainCategory.NO)
is_excluded = lambda **x: check_if_pattern_around(EXCLUSION_PAT, **dict(x, window=50),
                                                 return_concept=PainCategory.EXCLUDED)

REGEXES = [
    (EXCLUSION_PAT, PainCategory.EXCLUDED),
    (PAIN_PAT, PainCategory.YES, [is_negated, is_excluded]),
]

RUN_REGEXES_FUNC = search_all_regex_func(REGEXES)
