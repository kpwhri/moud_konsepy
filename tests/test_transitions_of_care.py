import pytest

from moud_konsepy.concepts.transitions_of_care import TransitionsCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Discharged from inpatient psychiatric hospitalization yesterday; follow-up with psychiatry scheduled in 2 weeks; new medication regimen started.', TransitionsCategory.YES),
    ('Transferred care from rural clinic to urban medical center; previous records requested; medication list needs reconciliation due to discrepancies.', TransitionsCategory.YES),
    ('Loss of insurance coverage after job change; applying for Medicaid; gap in coverage for medications; bridge prescriptions provided.', TransitionsCategory.YES),
    ('Referred to nephrology for declining kidney function; new specialist unfamiliar with full history; comprehensive care summary sent.', TransitionsCategory.YES),
    ('Changed insurance plans; previously seen at integrated clinic; new plan requires separate appointments; fragmented care risk noted.', TransitionsCategory.YES),
    ('Recently moved to our region; established in our clinic; outside records from Portland are pending; interim care plan created.', TransitionsCategory.YES),
    ('Complex care coordination required; cardiology, oncology, and endocrinology involved; care coordinator assigned; care plan shared.', TransitionsCategory.YES),
    ('Post-ED discharge last night for dehydration; TOC call completed today; primary care follow-up arranged within 7 days.', TransitionsCategory.YES),
    ('Handoff from hospitalist to primary care completed; medication reconciliation pending; discrepancies expected from inpatient changes.', TransitionsCategory.YES),

    ('Medication reconciliation completed without discrepancies; records are already up-to-date in the chart.', TransitionsCategory.NO),
    ('Records available from prior system; not awaiting any outside records; no care coordination gaps identified.', TransitionsCategory.NO),

    ('File transfer to PACS completed by IT; data migration for the EHR transition project scheduled this weekend.', TransitionsCategory.EXCLUDED),
    ('Patient performed sit-to-stand and stand-pivot transfers with PT; transfer training documented; no changes in providers discussed.', TransitionsCategory.EXCLUDED),
    ('Gender transition support group flyer scanned into chart; unrelated to care transitions or provider changes.', TransitionsCategory.EXCLUDED),
    ('Insurance policy bulletin posted to the portal; plan transition training for staff next quarter; not patient-specific.', TransitionsCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
