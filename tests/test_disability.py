import pytest

from moud_konsepy.concepts.disability import DisabilityCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Patient has spinal cord injury resulting in paraplegia; uses wheelchair; requires home accessibility modifications', DisabilityCategory.YES),
    ('Diagnosed with intellectual disability (IQ 55); requires supervised living arrangement; guardian makes medical decisions', DisabilityCategory.YES),
    ('Severe hearing loss; uses hearing aids bilaterally; communicates via interpreter during appointments', DisabilityCategory.YES),
    ('Developmental disability; functional limitations in self-care activities; working with job coach on employment goals', DisabilityCategory.YES),
    ('Blind from retinopathy; uses assistive technology for communication; requires accessible medical record format/week', DisabilityCategory.YES),
    ('Autism spectrum disorder (ASD); nonverbal communication; requires quiet, low-stimulation environment during appointments', DisabilityCategory.YES),
    ('denies visual impairment', DisabilityCategory.NO),
    ('visual impairment', DisabilityCategory.YES),
    ('court hearing loss', DisabilityCategory.EXCLUDED),
    ('Legally blind from retinopathy; uses braille and screen reader; needs accessible record format.', DisabilityCategory.YES),
    ('Cerebral palsy affecting mobility; ambulates with walker; balance impairment noted; high fall risk.', DisabilityCategory.YES),
    ('Spinal cord injury with T6 paraplegia; uses wheelchair; needs ramp installation at home', DisabilityCategory.YES),
    ('Severe bilateral hearing loss; uses hearing aids; ASL interpreter requested for all visits', DisabilityCategory.YES),
    ('Diagnosed with intellectual disability; requires supervised living; difficulty with ADLs including bathing and dressing', DisabilityCategory.YES),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
