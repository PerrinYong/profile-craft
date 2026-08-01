#!/usr/bin/env python3
"""Verify local files, Markdown anchors, and optionally external links."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any


MD_LINK_RE = re.compile(r"!?\[([^\]]*)\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
HTML_URL_RE = re.compile(r"<(?:a|img|source)\b[^>]*\b(?:href|src|srcset)=[\"']([^\"']+)[\"']", re.IGNORECASE)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
EXPLICIT_ID_RE = re.compile(r"\bid=[\"']([^\"']+)[\"']", re.IGNORECASE)
FENCED_CODE_RE = re.compile(r"^(?:```|~~~).*?^(?:```|~~~)\s*$", re.MULTILINE | re.DOTALL)


def plain_heading(value: str) -> str:
    value = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"<[^>]+>", "", value)
    return re.sub(r"[`*_~]", "", value).strip()


def github_slug(value: str) -> str:
    value = plain_heading(value).casefold()
    value = re.sub(r"[^\w\-\s]", "", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "-", value.strip())
    return value


def anchors(markdown: str) -> set[str]:
    result = set(EXPLICIT_ID_RE.findall(markdown))
    seen: Counter[str] = Counter()
    for match in HEADING_RE.finditer(markdown):
        base = github_slug(match.group(2))
        if not base:
            continue
        suffix = seen[base]
        result.add(base if suffix == 0 else f"{base}-{suffix}")
        seen[base] += 1
    return result


def urls(markdown: str) -> list[str]:
    values = [url for _, url in MD_LINK_RE.findall(markdown)]
    values.extend(HTML_URL_RE.findall(markdown))
    result: list[str] = []
    for value in values:
        if "," in value and " " in value:  # srcset
            result.extend(item.strip().split()[0] for item in value.split(",") if item.strip())
        else:
            result.append(value)
    return result


def check_external(url: str, timeout: float) -> tuple[bool, str]:
    request = urllib.request.Request(
        url,
        method="HEAD",
        headers={"User-Agent": "ProfileCraft/0.1"},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status < 400, str(response.status)
    except urllib.error.HTTPError as exc:
        if exc.code in {403, 405, 429}:
            request = urllib.request.Request(
                url,
                method="GET",
                headers={"User-Agent": "ProfileCraft/0.1", "Range": "bytes=0-0"},
            )
            try:
                with urllib.request.urlopen(request, timeout=timeout) as response:
                    return response.status < 400, str(response.status)
            except Exception as retry_exc:  # pragma: no cover - network variability
                return False, str(retry_exc)
        return False, str(exc.code)
    except Exception as exc:  # pragma: no cover - network variability
        return False, str(exc)


def verify(path: Path, check_http: bool = False, timeout: float = 8.0) -> dict[str, Any]:
    markdown = path.read_text(encoding="utf-8")
    known_anchors = anchors(markdown)
    link_source = FENCED_CODE_RE.sub("", markdown)
    failures: list[dict[str, str]] = []
    skipped: list[str] = []
    checked: list[dict[str, str]] = []

    for raw_url in urls(link_source):
        url = raw_url.strip()
        if not url or url.startswith(("mailto:", "tel:", "javascript:")):
            skipped.append(url)
            continue
        if url.startswith("#"):
            target = urllib.parse.unquote(url[1:])
            ok = target in known_anchors or target.removeprefix("user-content-") in known_anchors
            item = {"url": url, "type": "anchor", "status": "ok" if ok else "missing"}
            checked.append(item)
            if not ok:
                failures.append(item)
            continue
        if url.startswith(("http://", "https://")):
            if not check_http:
                skipped.append(url)
                continue
            ok, status = check_external(url, timeout)
            item = {"url": url, "type": "external", "status": status}
            checked.append(item)
            if not ok:
                failures.append(item)
            continue
        if url.startswith(("git@", "ssh://")):
            skipped.append(url)
            continue

        parsed = urllib.parse.urlsplit(url)
        decoded_path = urllib.parse.unquote(parsed.path)
        candidate = (path.parent / decoded_path).resolve()
        ok = candidate.exists()
        item = {
            "url": url,
            "type": "local",
            "status": "ok" if ok else "missing",
            "path": str(candidate),
        }
        checked.append(item)
        if not ok:
            failures.append(item)

    return {
        "source": str(path),
        "anchors": sorted(known_anchors),
        "checked": checked,
        "skipped": sorted(set(skipped)),
        "failures": failures,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--external", action="store_true")
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--output")
    args = parser.parse_args()

    try:
        report = verify(args.source.resolve(), args.external, args.timeout)
    except Exception as exc:  # pragma: no cover - CLI boundary
        print(f"verification failed: {exc}", file=sys.stderr)
        return 2

    json_text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(json_text + "\n", encoding="utf-8")
    if args.format == "json":
        print(json_text)
    else:
        print(f"Link verification: {report['source']}")
        print(
            f"checked={len(report['checked'])} skipped={len(report['skipped'])} "
            f"failures={len(report['failures'])}"
        )
        for item in report["failures"]:
            print(f"  - {item['type']}: {item['url']} ({item['status']})")
    return 1 if report["failures"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
