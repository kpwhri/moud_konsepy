import pytest

from moud_konsepy.concepts.food_insecurity import FoodInsecurityCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Enrolled in SNAP; receives $280/month for family of four; food often runs out before end of month; using food pantry twice per month.', FoodInsecurityCategory.YES),
    ('Lives in a food desert; nearest grocery store 5 miles away; relies on convenience store with limited produce; food insecurity documented.', FoodInsecurityCategory.YES),
    ('Reports food insecurity; some days uncertain if there will be enough to eat; relying on community meal programs and food charities; malnutrition evident on exam.', FoodInsecurityCategory.YES),
    ('SNAP-eligible with application in process; currently skipping meals and prioritizing feeding children; using food bank weekly; nutritional counseling provided.', FoodInsecurityCategory.YES),
    ('Food insecurity worsening with inflation; working full-time but income insufficient; diet primarily processed foods; referral to WIC (two children <5).', FoodInsecurityCategory.YES),
    ('Lives in rural area with limited food access; growing vegetables seasonally; enrolled in SNAP; still experiencing food gaps; food preservation education offered.', FoodInsecurityCategory.YES),
    ('History of food insecurity in childhood; currently housing-insecure with intermittent access to food; hoarding food behaviors; trauma-informed nutrition counseling recommended.', FoodInsecurityCategory.YES),
    ('Food insecurity and diabetes; cannot always afford diabetes-appropriate foods; working with dietitian on food-insecure diabetes management plan.', FoodInsecurityCategory.YES),
    ('Unable to afford groceries this month due to rent increase; community meal program referral placed; short-term assistance requested.', FoodInsecurityCategory.YES),
    ('Uses EBT but benefits run out early; relies on food pantry; reports not enough to eat at the end of most months.', FoodInsecurityCategory.YES),

    ('Patient denies food insecurity; adequate access to groceries; not skipping meals.', FoodInsecurityCategory.NO),
    ('Not skipping meals; sufficient food supply at home for the month.', FoodInsecurityCategory.NO),

    ('Food allergy evaluation for suspected celiac disease; gluten-free diet initiated; not related to access.', FoodInsecurityCategory.EXCLUDED),
    ('Fasting for labs tomorrow morning; NPO after midnight; unrelated to food availability.', FoodInsecurityCategory.EXCLUDED),
    ('SNAP outreach training scheduled for staff; attendance required; not a patient-specific benefit.', FoodInsecurityCategory.EXCLUDED),
    ('Food bank fundraiser flyer scanned into chart; donation drive details only; no patient-level needs documented.', FoodInsecurityCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
