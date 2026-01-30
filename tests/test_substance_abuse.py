import pytest

from moud_konsepy.concepts.substance_abuse import SubstanceAbuseCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Active alcohol dependence; drinks 10–12 beers daily; monitoring for alcohol withdrawal risk.', SubstanceAbuseCategory.YES),
    ('Opioid use disorder; on buprenorphine maintenance (12 mg daily); compliant with urine drug screens.', SubstanceAbuseCategory.YES),
    ('Recent cocaine use (admits 2x in past month); cravings increasing; NA sponsorship; relapse risk assessed.', SubstanceAbuseCategory.YES),
    ('History of methamphetamine abuse; 8 months sober; in intensive outpatient treatment; high relapse risk.', SubstanceAbuseCategory.YES),
    ('Prescription opioid misuse; taking more than prescribed; requesting early refills; PDMP reviewed.', SubstanceAbuseCategory.YES),
    ('Cannabis dependence; using daily; cannot sleep without marijuana; work performance declining.', SubstanceAbuseCategory.YES),
    ('Benzodiazepine dependence; prescribed previously; attempting taper; anxiety during weaning.', SubstanceAbuseCategory.YES),
    ('Alcohol use disorder; prior detox; CIWA monitoring planned due to withdrawal risk.', SubstanceAbuseCategory.YES),
    ('Polysubstance use disorder (cocaine, heroin); ED visit last week for overdose; naloxone administered.', SubstanceAbuseCategory.YES),
    ('SUD in sustained recovery; abstinent 2 years; attending AA 3x/week; active sponsor; relapse triggers reviewed.', SubstanceAbuseCategory.YES),

    ('Denies alcohol or drug use; urine drug screen negative; drinks socially on holidays only.', SubstanceAbuseCategory.NO),
    ('OD noted as right eye exam abbreviation; vision corrected with glasses; no overdose history.', SubstanceAbuseCategory.NO),
    ('AA batteries needed for home BP cuff; patient does not attend Alcoholics Anonymous.', SubstanceAbuseCategory.NO),
    ('NA value not available in lab report; no mention of Narcotics Anonymous or substance use.', SubstanceAbuseCategory.NO),
    ('Withdrawal of care discussed with family regarding goals of care; no substance withdrawal symptoms.', SubstanceAbuseCategory.NO),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
