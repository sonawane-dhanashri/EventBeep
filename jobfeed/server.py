"""GET /jobs?city=Pune&q=analyst -> JSON list of fresher posts, newest first. Standard library only.

Run from the repo root: python -m jobfeed.server  (PORT env var, default 8000)
"""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from jobfeed.feed import load, search

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "jobs.json")

def make_server(host="127.0.0.1", port=8000, jobs=None):
    jobs = load(DATA_PATH) if jobs is None else jobs

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlsplit(self.path)
            if url.path != "/jobs":
                return self.send_json(404, {"error": "not found"})
            params = parse_qs(url.query)
            city = params.get("city", [None])[0]
            q = params.get("q", [None])[0]
            self.send_json(200, search(jobs, city=city, role_contains=q))

        def send_json(self, status, payload):
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return ThreadingHTTPServer((host, port), Handler)

if __name__ == "__main__":
    server = make_server(port=int(os.environ.get("PORT", "8000")))
    print(f"Serving on http://127.0.0.1:{server.server_address[1]}/jobs")
    server.serve_forever()
