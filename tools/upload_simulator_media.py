#!/usr/bin/env python3
"""Upload generated simulator media to the current GitHub branch via the Contents API."""
from __future__ import annotations

import base64
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
MEDIA_DIR = ROOT / "media" / "simulator"


def api_request(url: str, method: str = "GET", payload: dict | None = None):
    token = os.environ.get("GITHUB_TOKEN")
    repository = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repository:
        raise RuntimeError("GITHUB_TOKEN and GITHUB_REPOSITORY must be set.")

    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = Request(url, data=body, method=method)
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("Authorization", f"Bearer {token}")
    request.add_header("X-GitHub-Api-Version", "2022-11-28")
    request.add_header("User-Agent", "T2-simulator-media-capture")
    if body is not None:
        request.add_header("Content-Type", "application/json")

    try:
        with urlopen(request, timeout=30) as response:
            raw = response.read()
            return response.status, json.loads(raw.decode("utf-8")) if raw else {}
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        if exc.code == 404:
            return exc.code, {}
        raise RuntimeError(f"GitHub API {method} {url} failed ({exc.code}): {detail}") from exc


def main() -> int:
    repository = os.environ.get("GITHUB_REPOSITORY")
    branch = os.environ.get("GITHUB_REF_NAME")
    if not repository or not branch:
        raise RuntimeError("GITHUB_REPOSITORY and GITHUB_REF_NAME must be set.")

    api_root = f"https://api.github.com/repos/{repository}/contents"
    files = sorted(path for path in MEDIA_DIR.glob("*") if path.is_file())
    if not files:
        raise RuntimeError(f"No simulator media found in {MEDIA_DIR}")

    for path in files:
        relative = path.relative_to(ROOT).as_posix()
        endpoint = f"{api_root}/{quote(relative, safe='/')}?ref={quote(branch, safe='')}"
        status, existing = api_request(endpoint)
        payload = {
            "message": f"Add V23 simulator evidence: {path.name}",
            "content": base64.b64encode(path.read_bytes()).decode("ascii"),
            "branch": branch,
        }
        if status == 200 and existing.get("sha"):
            payload["sha"] = existing["sha"]

        write_endpoint = f"{api_root}/{quote(relative, safe='/')}"
        _, result = api_request(write_endpoint, method="PUT", payload=payload)
        commit = (result.get("commit") or {}).get("sha", "unknown")
        print(f"Uploaded {relative} ({path.stat().st_size:,} bytes), commit {commit}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
