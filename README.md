# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. All tests pass. See `ISSUE.md` for the task and `NOTES.md` for what changed.

Run the server (standard library only) from the repo root: `python -m jobfeed.server` (set `PORT` to change the default 8000).
Then `GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst` returns fresher posts as JSON, newest first. `city` and `q` are optional; other paths return 404.
