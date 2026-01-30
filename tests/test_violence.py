import pytest

from moud_konsepy.concepts.violence import ViolenceCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Victim of intimate partner violence; reports physical abuse by spouse; bruising on arms; safety assessment completed; domestic violence shelter referral provided.', ViolenceCategory.YES),
    ('History of childhood sexual abuse with PTSD symptoms including nightmares and hypervigilance; engaged in trauma-focused CBT.', ViolenceCategory.YES),
    ('Current intimate partner violence; controlling partner monitors all activities; safety planning initiated; aware of shelter resources.', ViolenceCategory.YES),
    ('Combat exposure during military service; diagnosed with MST; experiencing nightmares and flashbacks; receiving VA mental health services.', ViolenceCategory.YES),
    ('Bullied and assaulted at school; reports fear of going to school; anxiety symptoms present; mental health referral provided.', ViolenceCategory.YES),
    ('History of childhood neglect and emotional abuse; dissociative symptoms; self-harm behaviors; psychiatric hospitalization x2; in trauma-informed therapy.', ViolenceCategory.YES),
    ('Witnessed domestic violence between parents as a child; currently in healthy relationship; anxiety triggered by conflict; benefits from trauma-informed care.', ViolenceCategory.YES),
    ('Community violence exposure in high-crime neighborhood; witnessed a shooting; anxiety and sleep disturbance; referral to intervention program.', ViolenceCategory.YES),
    ('Protective order in place; safety plan updated; law enforcement notified of violations; follow-up scheduled with advocacy services.', ViolenceCategory.YES),
    ('Police report filed after sexual assault; SANE exam completed; referral to counseling and victim support resources.', ViolenceCategory.YES),

    ('Patient denies IPV, abuse, or threats; feels safe at home; no safety concerns today.', ViolenceCategory.NO),
    ('No history of trauma or domestic violence; screens negative this visit.', ViolenceCategory.NO),
    ('Protective order expired; no current restraining order or safety issues reported.', ViolenceCategory.NO),
    ('Denies stalking or harassment; not experiencing bullying at work or school.', ViolenceCategory.NO),

    ('Domestic violence prevention training scheduled for staff next month; attendance required.', ViolenceCategory.EXCLUDED),
    ('Visited the animal shelter on weekend; unrelated to safety or IPV concerns.', ViolenceCategory.EXCLUDED),
    ('Discussion of video game violence in media studies class scanned into chart.', ViolenceCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
