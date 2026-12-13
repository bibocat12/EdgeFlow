"""Small, deterministic offline experiment; no remote service is contacted."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import random
from collections import defaultdict
from pathlib import Path

POLICIES = ("local", "remote", "threshold", "adaptive")


def load_requests(path: str | Path, history: int = 4, horizon: int = 3):
    if history < 3 or horizon < 1:
        raise ValueError("history must be at least 3 and horizon at least 1")
    tracks = defaultdict(list)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                scene, agent = row["scene_id"], row["agent_id"]
                t, x, y = int(row["timestamp_ms"]), float(row["x"]), float(row["y"])
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"Invalid observation: {row}") from exc
            if not scene or not agent or not math.isfinite(x) or not math.isfinite(y):
                raise ValueError(f"Invalid observation: {row}")
            tracks[(scene, agent)].append((t, x, y))
    requests = []
    for (scene, agent), observations in sorted(tracks.items()):
        observations.sort()
        if any(b[0] <= a[0] for a, b in zip(observations, observations[1:])):
            raise ValueError(f"Duplicate timestamps in {scene}/{agent}")
        # Models assume a constant sampling interval; do not silently use irregular data.
        intervals = {b[0] - a[0] for a, b in zip(observations, observations[1:])}
        if len(intervals) > 1:
            raise ValueError(f"Irregular sampling in {scene}/{agent}")
        for i in range(history, len(observations) - horizon + 1):
            past = observations[i-history:i]
            future = observations[i:i+horizon]
            requests.append({"id": f"{scene}/{agent}/{past[-1][0]}", "scene": scene,
                             "agent": agent, "history": past, "truth": future})
    if not requests:
        raise ValueError("No complete requests in dataset")
    return requests


def predictors(history, horizon):
    """Constant velocity vs clipped constant acceleration, in input units/step."""
    _, x0, y0 = history[-3]
    _, x1, y1 = history[-2]
    _, x2, y2 = history[-1]
    vx, vy = x2-x1, y2-y1
    ax, ay = vx-(x1-x0), vy-(y1-y0)
    uncertainty = math.hypot(ax, ay)
    # Clipping prevents extreme extrapolations from a single noisy observation.
    ax, ay = max(-1, min(1, ax)), max(-1, min(1, ay))
    local = [(x2 + k*vx, y2 + k*vy) for k in range(1, horizon+1)]
    remote = [(x2 + k*vx + ax*k*(k+1)/2, y2 + k*vy + ay*k*(k+1)/2)
              for k in range(1, horizon+1)]
    return local, remote, uncertainty


def stable_random(seed, request_id):
    digest = hashlib.sha256(f"{seed}:{request_id}".encode()).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


def run_policy(requests, policy, *, budget=0.05, threshold=0.08, deadline_ms=100,
               remote_ms=80, cost=0.001, failure_rate=0.0, seed=42):
    if policy not in POLICIES:
        raise ValueError(f"Unknown policy: {policy}")
    if (not all(math.isfinite(v) for v in (budget, threshold, deadline_ms, remote_ms, cost, failure_rate))
            or min(budget, threshold, deadline_ms, remote_ms, cost) < 0 or not 0 <= failure_rate <= 1):
        raise ValueError("Invalid experiment settings")
    spent, rows = 0.0, []
    for req in requests:
        local, remote, uncertainty = predictors(req["history"], len(req["truth"]))
        wants_remote = policy == "remote" or (policy in ("threshold", "adaptive") and uncertainty > threshold)
        reason, attempted, success = None, False, False
        if wants_remote:
            if spent + cost > budget + 1e-12:
                reason = "budget"
            elif policy == "adaptive" and remote_ms > deadline_ms:
                reason = "predicted_deadline"
            else:
                attempted = True
                spent += cost  # simulated cost includes failed and timed-out requests
                if remote_ms > deadline_ms:
                    reason = "timeout"
                elif stable_random(seed, req["id"]).random() < failure_rate:
                    reason = "remote_error"
                else:
                    success = True
        pred = remote if success else local
        distances = [math.hypot(x-t[1], y-t[2]) for (x, y), t in zip(pred, req["truth"])]
        # This is a synthetic timing model, not a wall-clock measurement.
        latency = min(remote_ms, deadline_ms) if attempted else 0.0
        payload = len(json.dumps({"history": req["history"]}, separators=(",", ":")).encode()) if attempted else 0
        response = len(json.dumps({"prediction": remote}, separators=(",", ":")).encode()) if success else 0
        rows.append({"request_id": req["id"], "scene": req["scene"], "agent": req["agent"],
                     "history": req["history"], "truth": req["truth"], "prediction": pred,
                     "route": "remote" if success else "local", "uncertainty": uncertainty,
                     "remote_attempted": attempted, "fallback_reason": reason,
                     "ade": sum(distances)/len(distances), "fde": distances[-1],
                     "simulated_latency_ms": latency, "estimated_bytes": payload + response,
                     "simulated_cost_usd": cost if attempted else 0.0})
    return rows


def percentile(values, q):
    values = sorted(values)
    return values[math.ceil(q * len(values)) - 1]


def summarize(rows, policy):
    n = len(rows)
    return {"policy": policy, "requests": n, "ade": sum(r["ade"] for r in rows)/n,
            "fde": sum(r["fde"] for r in rows)/n,
            "simulated_p50_ms": percentile([r["simulated_latency_ms"] for r in rows], .5),
            "simulated_p95_ms": percentile([r["simulated_latency_ms"] for r in rows], .95),
            "estimated_bytes": sum(r["estimated_bytes"] for r in rows),
            "simulated_cost_usd": sum(r["simulated_cost_usd"] for r in rows),
            "remote_attempts": sum(r["remote_attempted"] for r in rows),
            "remote_successes": sum(r["route"] == "remote" for r in rows),
            "fallbacks": sum(r["fallback_reason"] is not None for r in rows)}
