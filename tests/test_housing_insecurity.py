import pytest

from moud_konsepy.concepts.housing_insecurity import HousingInsecurityCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('currently homeless; sleeping in car ... using shelter', HousingInsecurityCategory.YES),
    ('Living in emergency shelter; ... permanent supportive housing waitlist', HousingInsecurityCategory.YES),
    ('Eviction notice received; behind on rent ... couch surfing', HousingInsecurityCategory.YES),
    ('Living in motel room week-to-week; ... financial strain', HousingInsecurityCategory.YES),
    ('Frequent housing changes ... landlord disputes', HousingInsecurityCategory.YES),
    ('At risk of homelessness; facing eviction ... unable to pay utilities', HousingInsecurityCategory.YES),
    ('Patient currently homeless; sleeping in car for past 3 months; using shelter 2x/week', HousingInsecurityCategory.YES),
    ('Living in emergency shelter; waiting list for permanent supportive housing; no ETA for placement', HousingInsecurityCategory.YES),
    ('Eviction notice received; behind on rent by 2 months; family of 4 currently couch surfing with relatives', HousingInsecurityCategory.YES),
    ('Living in motel room week-to-week; seeking permanent housing assistance; financial strain limiting options', HousingInsecurityCategory.YES),
    ('Frequent housing changes (5 moves in 2 years); current housing unstable due to landlord disputes', HousingInsecurityCategory.YES),
    ('At risk of homelessness; facing eviction due to inability to pay utilities; case manager engaged', HousingInsecurityCategory.YES),
    ('Living in overcrowded apartment (8 people, 2 bedrooms); inadequate sanitation; health risks noted', HousingInsecurityCategory.YES),
    ('works at an animal shelter', HousingInsecurityCategory.EXCLUDE),
    ('no concern for homelessness', HousingInsecurityCategory.NO),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
