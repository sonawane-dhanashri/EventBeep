from jobfeed.feed import fresher_feed

def test_senior_post_listed_first_does_not_hide_fresher_post():
    senior = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "experience": "5+ years", "url": "https://x/1"}
    fresher = {"company": "Acme Labs", "title": "Data Analyst", "city": "pune", "experience": "Fresher", "url": "https://x/2"}
    feed = fresher_feed([senior, fresher])
    assert [j["url"] for j in feed] == ["https://x/2"]
