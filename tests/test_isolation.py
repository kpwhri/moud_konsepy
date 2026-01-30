import pytest

from moud_konsepy.concepts.isolation import IsolationCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Recently widowed; reports feeling isolated and depressed; limited local support system.', IsolationCategory.YES),
    ('Recently separated; lost custody of children; feeling deeply lonely; suicidal ideation screened.', IsolationCategory.YES),
    ('Lives alone; daughter moved out of state; reports increased loneliness and low mood.', IsolationCategory.YES),
    ('Lost best friend and primary support person to suicide 3 months ago; complicated grief; in grief counseling.', IsolationCategory.YES),
    ('Estranged from family of origin; limited social relationships; describes feeling deeply alone./week', IsolationCategory.YES),
    ('Moved to new city 6 months ago; no established social network; withdrawn from activities.', IsolationCategory.YES),
    ('Bereavement after death of spouse; ongoing grief symptoms; limited social supports.', IsolationCategory.YES),
    ('Reports social isolation and loneliness since divorce; few friends; rarely leaves home.', IsolationCategory.YES),
    ('Widower with minimal support; adult children live out of state; feels very alone.', IsolationCategory.YES),
    ('Grieving loss of partner; engaged in grief counseling; limited local support network.', IsolationCategory.YES),
    
    ('Patient denies loneliness and reports strong support system through church and community groups.', IsolationCategory.NO),
    ('Isolation precautions discontinued; no longer in isolation room after negative infectious workup.', IsolationCategory.NO),
    ('Active social network; engaged in regular community activities; not feeling lonely.', IsolationCategory.NO),
    ('Legal custody hearing scheduled next month; patient denies separation or divorce.', IsolationCategory.NO),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
