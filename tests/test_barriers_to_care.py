import pytest

from moud_konsepy.concepts.barriers_to_care import BarriersToCareCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('No reliable transportation; lives in rural area; nearest specialist 60 miles away; cannot afford gas; relies on unreliable family for rides.', BarriersToCareCategory.YES),
    ('Uninsured; cannot afford copayments; rationing medications due to cost; delaying preventive care due to financial burden.', BarriersToCareCategory.YES),
    ('Spanish-speaking only; interpreter needs identified; limited health literacy regarding diabetes self-management.', BarriersToCareCategory.YES),
    ('Reported prior discrimination by healthcare providers based on race; hesitant to access care; building trust with current provider.', BarriersToCareCategory.YES),
    ('Works nights; clinic appointments occur during work hours; cannot take time off without losing income; needs evening appointments.', BarriersToCareCategory.YES),
    ('Lacks childcare; unable to attend appointments without bringing 3 children; requests family-friendly scheduling options.', BarriersToCareCategory.YES),
    ('No insurance coverage; cannot afford lab work or imaging; homelessness complicates record continuity; navigation support provided.', BarriersToCareCategory.YES),
    ('Deaf and hard of hearing; video relay services needed; prior providers did not accommodate; communication access plan documented.', BarriersToCareCategory.YES),
    ('Limited primary care availability in county; next appointment in 10 weeks; provider shortage noted; referral to telehealth considered.', BarriersToCareCategory.YES),
    ('Difficulty navigating healthcare system; multiple referrals with unclear instructions; needs care coordinator; missed colonoscopy due to confusion.', BarriersToCareCategory.YES),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
