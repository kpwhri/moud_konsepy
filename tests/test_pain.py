import pytest

from moud_konsepy.concepts.pain import PainCategory, RUN_REGEXES_FUNC


@pytest.mark.parametrize('text, exp', [
    ('Chronic lower back pain for over 10 years; neuropathic component; interferes with work as a carpenter; pain 6–7/10 most days; trialing gabapentin and physical therapy.', PainCategory.YES),
    ('Acute post-surgical pain 4 days post-appendectomy; pain 4/10 today improved from 7/10; on acetaminophen and ibuprofen; pain controlled.', PainCategory.YES),
    ('Fibromyalgia with widespread chronic pain; baseline 5–6/10; fatigue and sleep disturbance present; referred to pain management specialist.', PainCategory.YES),
    ('Neuropathic pain from diabetic peripheral neuropathy; burning and tingling in both feet; affecting sleep; trial of pregabalin with inadequate relief; next trial duloxetine.', PainCategory.YES),
    ('Severe bilateral knee osteoarthritis; pain limiting mobility; uses cane; quality of life affected; discussing total knee replacement.', PainCategory.YES),
    ('Chronic migraine headaches; severity 8–10/10, occurring 2–3x/week; impacting function; considering onabotulinumtoxinA injections.', PainCategory.YES),
    ('Post-herpetic neuralgia with severe burning pain in thoracic dermatomes; affecting sleep and mood; on neuropathic pain regimen; pain psychology referral offered.', PainCategory.YES),
    ('Complex regional pain syndrome of right hand; severe pain with swelling and temperature changes; limited by pain; in intensive physical therapy.', PainCategory.YES),
    ('Lumbar radiculopathy with shooting pain down left leg; sleep disturbance; starting gabapentin and naproxen; work restrictions provided.', PainCategory.YES),
    ('Musculoskeletal low back pain with significant interference in ADLs; nerve block planned; follow-up in pain clinic next month.', PainCategory.YES),

    ('Patient denies pain today; NRS 0/10 at rest and with ambulation.', PainCategory.NO),

    ('Team reviewed workflow pain points in clinic scheduling; not related to patient symptoms.', PainCategory.EXCLUDED),
    ('"No pain, no gain" noted in PT motivation handout; not documenting a pain condition.', PainCategory.EXCLUDED),
    ('Pain management policy memo distributed to staff; administrative update only.', PainCategory.EXCLUDED),
    ('Paint color selection documented for room remodel; unrelated to clinical pain.', PainCategory.EXCLUDED),
    ('Department training on opioid stewardship; agenda item titled "Pain Management Policy".', PainCategory.EXCLUDED),
])
def test_run_regexes(text, exp):
    results = set(RUN_REGEXES_FUNC(text))
    assert exp in results
