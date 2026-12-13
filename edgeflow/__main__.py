from __future__ import annotations

import argparse
import hashlib
import json
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .core import POLICIES, load_requests, run_policy, summarize


class DashboardHandler(SimpleHTTPRequestHandler):
    """Expose only dashboard assets and the default benchmark output."""

    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        if path not in ("/dashboard/", "/dashboard/index.html", "/dashboard/app.js", "/results/benchmark.json"):
            self.send_error(404)
            return
        super().do_GET()

    def do_HEAD(self):
        self.send_error(405)


def main():
    parser = argparse.ArgumentParser(description="EdgeFlow offline routing experiment")
    sub = parser.add_subparsers(dest="command", required=True)
    bench = sub.add_parser("benchmark", help="Run all routing policies")
    bench.add_argument("--data", default="data/synthetic.csv")
    bench.add_argument("--output", default="results/benchmark.json")
    bench.add_argument("--history", type=int, default=4)
    bench.add_argument("--horizon", type=int, default=3)
    bench.add_argument("--budget", type=float, default=0.05)
    bench.add_argument("--cost", type=float, default=0.001)
    bench.add_argument("--threshold", type=float, default=0.08)
    bench.add_argument("--deadline-ms", type=float, default=100)
    bench.add_argument("--remote-ms", type=float, default=80)
    bench.add_argument("--failure-rate", type=float, default=0.0)
    bench.add_argument("--seed", type=int, default=42)
    server = sub.add_parser("serve", help="Serve dashboard and local results")
    server.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.command == "serve":
        print(f"Open http://127.0.0.1:{args.port}/dashboard/", flush=True)
        ThreadingHTTPServer(("127.0.0.1", args.port), DashboardHandler).serve_forever()
        return
    requests = load_requests(args.data, args.history, args.horizon)
    kwargs = {k: getattr(args, k) for k in ("budget", "cost", "threshold", "deadline_ms", "remote_ms", "failure_rate", "seed")}
    runs = {policy: run_policy(requests, policy, **kwargs) for policy in POLICIES}
    result = {"notice": "Synthetic remote, latency and cost; no Nosana job was submitted.",
              "config": vars(args), "dataset_sha256": hashlib.sha256(Path(args.data).read_bytes()).hexdigest(),
              "summary": [summarize(rows, name) for name, rows in runs.items()], "runs": runs}
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, allow_nan=False), encoding="utf-8")
    print(json.dumps(result["summary"], indent=2))
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
