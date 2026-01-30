import pytest

from moud_konsepy.concepts.financial_insecurity import FinancialInsecurityCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Family of four at 85% of the federal poverty line; enrolled in SNAP and Medicaid; cannot afford medication copayments.', FinancialInsecurityCategory.YES),
    ('Significant medical debt from prior hospitalization; hospital bills total $45,000; no insurance at time of admission; payment plan being negotiated.', FinancialInsecurityCategory.YES),
    ('Receiving TANF benefits ($400/month); required work program; struggling to meet child care costs while working part-time.', FinancialInsecurityCategory.YES),
    ('Unemployed for 8 months; unemployment benefits exhausted; no savings remaining; borrowing from family; financial stress affecting health.', FinancialInsecurityCategory.YES),
    ('Enrolled in LIHEAP for heating assistance; behind on utilities; cannot afford both rent and medications; social work referral placed.', FinancialInsecurityCategory.YES),
    ('Debt-to-income ratio 52%; credit card debt $15,000; difficulty meeting financial obligations; linked to financial counseling services.', FinancialInsecurityCategory.YES),
    ('No income after recent disability; awaiting SSDI determination; applying for emergency financial assistance.', FinancialInsecurityCategory.YES),
    ('Working full-time but low wages ($28,000/year); over half of income goes to rent; rationing food and medications; eligible for additional benefits.', FinancialInsecurityCategory.YES),
    ('Behind on rent and electric bills; utility shut-off notice received; unable to afford transportation to work.', FinancialInsecurityCategory.YES),

    ('No income loss reported this year; no debt or collections; financial stress denied today.', FinancialInsecurityCategory.EXCLUDED),
    ('Revenue cycle note: payment posted and balance zero; refund issued per policy; not related to inability to pay.', FinancialInsecurityCategory.EXCLUDED),
    ('Finance department policy memo on copay collection procedures uploaded to chart.', FinancialInsecurityCategory.EXCLUDED),
    ('Credit card terminal replacement requested by front desk; reader malfunctioning; no patient financial hardship mentioned.', FinancialInsecurityCategory.EXCLUDED),
    ('Budget meeting minutes scanned; grant funding model discussed; no patient-level financial needs documented.', FinancialInsecurityCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
