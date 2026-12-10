import json, threading, urllib.error, urllib.request
import pytest
from jobfeed.feed import load, search
from jobfeed.server import DATA_PATH, make_server

JOBS = [
    {"id": "J1", "company": "A", "title": "Data Analyst", "city": "PUNE", "experience": "Fresher", "posted_on": "2026-11-01", "url": "u1"},
    {"id": "J2", "company": "B", "title": "Business Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-20", "url": "u2"},
    {"id": "J3", "company": "C", "title": "Frontend Developer", "city": "Pune", "experience": "Internship", "posted_on": "2026-11-25", "url": "u3"},
    {"id": "J4", "company": "D", "title": "Data Analyst", "city": "Mumbai", "experience": "Fresher", "posted_on": "2026-11-28", "url": "u4"},
    {"id": "J5", "company": "E", "title": "Senior Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-29", "url": "u5"},
]

def start(jobs=None):
    server = make_server(port=0, jobs=jobs)
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"

@pytest.fixture
def base():
    server, url = start(JOBS)
    yield url
    server.shutdown()
    server.server_close()

def get(url):
    with urllib.request.urlopen(url) as r:
        return r.status, r.headers["Content-Type"], json.loads(r.read())

def test_jobs_filters_by_city_and_q_newest_first(base):
    status, ctype, body = get(base + "/jobs?city=pune&q=analyst")
    assert status == 200
    assert ctype.startswith("application/json")
    assert [j["url"] for j in body] == ["u2", "u1"]

def test_jobs_without_params_is_whole_fresher_feed(base):
    _, _, body = get(base + "/jobs")
    assert [j["url"] for j in body] == ["u4", "u3", "u2", "u1"]

def test_blank_params_are_ignored(base):
    _, _, body = get(base + "/jobs?city=&q=%20")
    assert len(body) == 4

@pytest.mark.parametrize("path", ["/", "/jobs/", "/jobsx", "/api/jobs", "/favicon.ico"])
def test_other_paths_are_404(base, path):
    with pytest.raises(urllib.error.HTTPError) as e:
        urllib.request.urlopen(base + path)
    assert e.value.code == 404
    assert json.loads(e.value.read()) == {"error": "not found"}

def test_default_server_serves_data_file():
    server, url = start()
    try:
        _, _, body = get(url + "/jobs?city=Pune&q=analyst")
        assert body == search(load(DATA_PATH), city="Pune", role_contains="analyst")
    finally:
        server.shutdown()
        server.server_close()
