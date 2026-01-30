import pytest

from moud_konsepy.concepts.legal_problems import LegalProblemsCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Currently on felony probation; reports high stress related to supervision requirements; probation officer contact on file.', LegalProblemsCategory.YES),
    ('Awaiting trial for felony assault; court date set for March 15, 2026; anxious about potential incarceration.', LegalProblemsCategory.YES),
    ('Recently released from incarceration two months ago; on 3-year probation; limited employment options noted.', LegalProblemsCategory.YES),
    ('Outstanding arrest warrant; hesitant to seek care due to legal status; counseled on access rights.', LegalProblemsCategory.YES),
    ('Active protective order case; domestic violence victim; legal proceedings ongoing; safety planning completed.', LegalProblemsCategory.YES),
    ('In drug court program; compliant with treatment and random drug screens; court-ordered therapy weekly.', LegalProblemsCategory.YES),
    ('Recently completed solitary confinement; trauma symptoms reported; PTSD screening completed.', LegalProblemsCategory.YES),
    ('History of multiple felony convictions; struggling with reentry barriers; limited housing and employment options.', LegalProblemsCategory.YES),
    ('Needs legal representation; public defender referral placed; court appearance scheduled next week.', LegalProblemsCategory.YES),
    ('On parole with reporting requirements; parole officer meeting monthly; supervision conditions reviewed.', LegalProblemsCategory.YES),

    ('Patient denies legal issues; no pending charges or court dates at this time.', LegalProblemsCategory.NO),
    ('Completed probation two years ago and is not on parole; no warrants.', LegalProblemsCategory.NO),
    ('Protective order expired and was lifted; no current legal matters reported.', LegalProblemsCategory.NO),
    ('No legal problems affecting care; no active cases or hearings scheduled.', LegalProblemsCategory.NO),

    ('Patient enrolled in a randomized clinical trial; blinded arm assigned; no legal involvement discussed.', LegalProblemsCategory.EXCLUDED),
    ('Charge nurse notified of room assignment; patient stable and resting comfortably.', LegalProblemsCategory.EXCLUDED),
    ('Billing charges corrected by revenue cycle; insurance appeal submitted; not a legal case.', LegalProblemsCategory.EXCLUDED),
    ('Case management following for discharge planning; support case opened in portal.', LegalProblemsCategory.EXCLUDED),
    ('Phone battery charging cable requested at bedside; no court dates or warrants mentioned.', LegalProblemsCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
