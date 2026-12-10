from jobfeed.feed import search

JOBS = [
    {"company": "A", "title": "Data Analyst", "city": "bangalore", "experience": "Fresher", "posted_on": "2026-11-01", "url": "u1"},
    {"company": "B", "title": "Business Analyst Intern", "city": "Bengaluru", "experience": "0-2 yrs", "posted_on": "2026-11-20", "url": "u2"},
    {"company": "C", "title": "Senior Analyst", "city": "Bengaluru", "experience": "5+ years", "posted_on": "2026-11-25", "url": "u3"},
    {"company": "D", "title": "Frontend Developer", "city": "PUNE", "experience": "Internship", "posted_on": "2026-11-10", "url": "u4"},
]

def urls(rows):
    return [j["url"] for j in rows]

def test_defaults_give_fresher_feed_newest_first():
    assert urls(search(JOBS)) == ["u2", "u4", "u1"]

def test_city_matches_aliases_and_any_case():
    assert urls(search(JOBS, city="Bangalore")) == ["u2", "u1"]
    assert urls(search(JOBS, city="pune")) == ["u4"]

def test_role_contains_is_case_insensitive():
    assert urls(search(JOBS, role_contains="ANALYST")) == ["u2", "u1"]

def test_fresher_only_false_includes_senior_posts():
    assert urls(search(JOBS, city="bengaluru", role_contains="analyst", fresher_only=False)) == ["u3", "u2", "u1"]

def test_empty_filters_are_ignored():
    assert urls(search(JOBS, city="", role_contains="")) == ["u2", "u4", "u1"]
