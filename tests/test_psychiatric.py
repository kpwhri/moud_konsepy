import pytest

from moud_konsepy.concepts.psychiatric import PsychiatricCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Major Depressive Disorder diagnosed in 2019; current episode moderate to severe; on sertraline 200 mg; suicidal ideation screened negative today.', PsychiatricCategory.YES),
    ('Bipolar I Disorder with recent manic episode; hospitalized for 5 days; discharged on lithium and olanzapine; psychiatry follow-up scheduled.', PsychiatricCategory.YES),
    ('Generalized Anxiety Disorder; reports panic attacks 3–4x/week; affecting work performance; started on buspirone; CBT referral placed.', PsychiatricCategory.YES),
    ('PTSD from combat exposure; nightmares and hypervigilance; on prazosin for sleep; in trauma-focused therapy; veteran services coordinator involved.', PsychiatricCategory.YES),
    ('Schizophrenia spectrum disorder; on second-generation antipsychotic (aripiprazole); command hallucinations present though denies acting on them.', PsychiatricCategory.YES),
    ('History of three psychiatric hospitalizations; recent medication adjustment due to side effects; compliance counseling provided.', PsychiatricCategory.YES),
    ('Severe depression with suicidal ideation; safety plan completed with patient; psychiatric urgent care referral given; family notified with consent.', PsychiatricCategory.YES),
    ('Adjustment disorder with depressed mood after job loss and divorce; in supportive counseling; functional recovery expected.', PsychiatricCategory.YES),
    ('Schizoaffective disorder; reports auditory hallucinations; risperidone titration underway; care plan updated.', PsychiatricCategory.YES),

    ('Patient denies suicidal and homicidal ideation; SI/HI negative; no hallucinations or delusions reported.', PsychiatricCategory.NO),
    ('No depression or anxiety symptoms today; psychiatric symptoms improved and in remission on current regimen.', PsychiatricCategory.NO),
    ('Psychosis ruled out; no active manic symptoms; continues routine primary care management only.', PsychiatricCategory.NO),
    ('No history of psychiatric hospitalization; screening negative for depression and anxiety.', PsychiatricCategory.NO),

    ('Randomized clinical trial with blinded arms discussed; not related to patient\'s psychiatric diagnosis.', PsychiatricCategory.EXCLUDED),
    ('Behavioral interview for employment screening documented; unrelated to psychiatric symptoms or therapy.', PsychiatricCategory.EXCLUDED),
    ('Patient safety plan for fall prevention completed by nursing; no mental health crisis noted.', PsychiatricCategory.EXCLUDED),
    ('Social media meme about OCD and organizing scanned into chart; not a clinical diagnosis or symptom report.', PsychiatricCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
