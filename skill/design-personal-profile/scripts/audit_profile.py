#!/usr/bin/env python3
"""Audit a Markdown personal profile without modifying it."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any


HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
HTML_LINK_RE = re.compile(r"<a\b[^>]*\bhref=[\"']([^\"']+)[\"']", re.IGNORECASE)
HTML_IMAGE_RE = re.compile(
    r"<img\b[^>]*\bsrc=[\"']([^\"']+)[\"'][^>]*>", re.IGNORECASE
)
HTML_ALT_RE = re.compile(r"\balt=[\"']([^\"']*)[\"']", re.IGNORECASE)
HTML_ID_RE = re.compile(r"<(?:a|div|span)\b[^>]*\bid=[\"']([^\"']+)[\"']", re.IGNORECASE)

UNFAMILIAR_SECTION_LABELS = {
    "selected systems",
    "system pulse",
    "capability topology",
    "how these capabilities connect",
}

WIDGET_PATTERNS = {
    "typing animation": r"readme-typing-svg|typing-svg",
    "generic stats card": r"github-readme-stats",
    "streak card": r"streak-stats|github-readme-streak",
    "trophy card": r"github-profile-trophy",
    "visitor counter": r"profile-views|komarev|visitor(?:s)?-(?:badge|count)",
}

PRIVACY_PATTERNS = {
    "Windows local path": r"(?i)(?:[A-Z]:\\|AppData\\|\\Users\\)",
    "Unix home path": r"(?i)(?:/Users/[^/\s]+|/home/[^/\s]+)",
    "GitHub token": r"\bgh[opsu]_[A-Za-z0-9]{20,}\b",
    "generic secret": r"(?i)(?:api[_-]?key|access[_-]?token|client[_-]?secret)\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{12,}",
    "private key": r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----",
}


def read_source(source: str) -> tuple[str, str]:
    if source.startswith(("http://", "https://")):
        request = urllib.request.Request(
            source, headers={"User-Agent": "ProfileCraft/0.1"}
        )
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.read().decode("utf-8"), source
    path = Path(source).resolve()
    return path.read_text(encoding="utf-8"), str(path)


def plain_text(value: str) -> str:
    value = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"<[^>]+>", " ", value)
    value = re.sub(r"[`*_~]", "", value)
    return re.sub(r"\s+", " ", value).strip()


def word_count(value: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9+.#/-]*|[\u3400-\u9fff]", plain_text(value)))


def parse_headings(markdown: str) -> list[dict[str, Any]]:
    return [
        {
            "level": len(match.group(1)),
            "text": plain_text(match.group(2)),
            "line": markdown.count("\n", 0, match.start()) + 1,
        }
        for match in HEADING_RE.finditer(markdown)
    ]


def parse_links(markdown: str) -> list[dict[str, str]]:
    links = [
        {"text": plain_text(text), "url": url, "kind": "markdown"}
        for text, url in MD_LINK_RE.findall(markdown)
    ]
    links.extend(
        {"text": "", "url": url, "kind": "html"}
        for url in HTML_LINK_RE.findall(markdown)
    )
    return links


def parse_images(markdown: str) -> list[dict[str, str]]:
    images = [
        {"alt": alt, "src": src, "kind": "markdown"}
        for alt, src in MD_IMAGE_RE.findall(markdown)
    ]
    for tag_match in HTML_IMAGE_RE.finditer(markdown):
        tag = tag_match.group(0)
        alt_match = HTML_ALT_RE.search(tag)
        images.append(
            {
                "alt": alt_match.group(1) if alt_match else "",
                "src": tag_match.group(1),
                "kind": "html",
            }
        )
    return images


def extract_project_summaries(markdown: str) -> list[dict[str, Any]]:
    lines = markdown.splitlines()
    start = None
    end = len(lines)
    for index, line in enumerate(lines):
        match = re.match(r"^##\s+(.+)$", line)
        if not match:
            continue
        heading = plain_text(match.group(1)).lower()
        if start is None and heading in {"projects", "selected work", "building"}:
            start = index + 1
        elif start is not None:
            end = index
            break
    if start is None:
        return []

    projects: list[dict[str, Any]] = []
    index = start
    while index < end:
        heading = re.match(r"^###\s+(.+)$", lines[index])
        if not heading:
            index += 1
            continue
        name = plain_text(heading.group(1))
        index += 1
        paragraph: list[str] = []
        while index < end and not re.match(r"^#{2,3}\s+", lines[index]):
            stripped = lines[index].strip()
            if stripped and not stripped.startswith(("<", "[!", "---")):
                paragraph.append(stripped)
            elif paragraph:
                break
            index += 1
        summary = plain_text(" ".join(paragraph))
        projects.append(
            {"name": name, "summary": summary, "words": word_count(summary)}
        )
    return projects


def audit(markdown: str, source: str, max_project_words: int = 30) -> dict[str, Any]:
    headings = parse_headings(markdown)
    links = parse_links(markdown)
    images = parse_images(markdown)
    projects = extract_project_summaries(markdown)
    warnings: list[str] = []
    errors: list[str] = []

    h1_count = sum(item["level"] == 1 for item in headings)
    if h1_count == 0:
        warnings.append("No level-one heading found.")
    elif h1_count > 1:
        warnings.append(f"Multiple level-one headings found ({h1_count}).")

    heading_counts = Counter(item["text"].casefold() for item in headings if item["text"])
    duplicates = sorted(text for text, count in heading_counts.items() if count > 1)
    if duplicates:
        warnings.append("Repeated headings: " + ", ".join(duplicates))

    unfamiliar = sorted(
        item["text"]
        for item in headings
        if item["text"].casefold() in UNFAMILIAR_SECTION_LABELS
    )
    if unfamiliar:
        warnings.append(
            "Potentially unfamiliar section labels: " + ", ".join(unfamiliar)
        )

    url_counts = Counter(link["url"] for link in links if not link["url"].startswith("#"))
    repeated_urls = sorted(url for url, count in url_counts.items() if count > 1)
    if repeated_urls:
        warnings.append(f"Repeated destinations found ({len(repeated_urls)}).")

    empty_alt = [image["src"] for image in images if not image["alt"].strip()]
    if empty_alt:
        warnings.append(f"Images with empty alt text: {len(empty_alt)}.")

    external_images = [
        image["src"]
        for image in images
        if image["src"].startswith(("http://", "https://"))
    ]
    if external_images:
        warnings.append(f"Externally hosted images: {len(external_images)}.")

    widgets = [
        name
        for name, pattern in WIDGET_PATTERNS.items()
        if re.search(pattern, markdown, re.IGNORECASE)
    ]
    if widgets:
        warnings.append("Template-style widgets detected: " + ", ".join(widgets))

    long_projects = [item for item in projects if item["words"] > max_project_words]
    if long_projects:
        warnings.append(
            "Long project summaries: "
            + ", ".join(f"{item['name']} ({item['words']})" for item in long_projects)
        )

    if re.search(r"(?i)the (?:panel|pulse|image|section) is (?:generated|built|created)", markdown):
        warnings.append("Visitor-facing implementation rationale may be present.")

    privacy_hits: list[dict[str, str]] = []
    for name, pattern in PRIVACY_PATTERNS.items():
        if re.search(pattern, markdown):
            privacy_hits.append({"type": name})
            errors.append(f"Potential sensitive content: {name}.")

    first_h2 = next((item for item in headings if item["level"] == 2), None)
    opening = markdown if first_h2 is None else "\n".join(markdown.splitlines()[: first_h2["line"] - 1])

    return {
        "source": source,
        "summary": {
            "words": word_count(markdown),
            "opening_words": word_count(opening),
            "headings": len(headings),
            "links": len(links),
            "images": len(images),
            "projects": len(projects),
        },
        "headings": headings,
        "projects": projects,
        "repeated_urls": repeated_urls,
        "images_without_alt": empty_alt,
        "external_images": external_images,
        "explicit_ids": sorted(set(HTML_ID_RE.findall(markdown))),
        "privacy_hits": privacy_hits,
        "warnings": warnings,
        "errors": errors,
    }


def print_text(report: dict[str, Any]) -> None:
    summary = report["summary"]
    print(f"Profile audit: {report['source']}")
    print(
        f"words={summary['words']} opening_words={summary['opening_words']} "
        f"headings={summary['headings']} links={summary['links']} "
        f"images={summary['images']} projects={summary['projects']}"
    )
    if report["projects"]:
        print("Projects:")
        for project in report["projects"]:
            print(f"  - {project['name']}: {project['words']} words")
    if report["warnings"]:
        print("Warnings:")
        for warning in report["warnings"]:
            print(f"  - {warning}")
    if report["errors"]:
        print("Errors:")
        for error in report["errors"]:
            print(f"  - {error}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="Markdown file or raw Markdown URL")
    parser.add_argument("--max-project-words", type=int, default=30)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--output", help="Write the report to this file")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings")
    args = parser.parse_args()

    try:
        markdown, resolved_source = read_source(args.source)
        report = audit(markdown, resolved_source, args.max_project_words)
    except Exception as exc:  # pragma: no cover - CLI boundary
        print(f"audit failed: {exc}", file=sys.stderr)
        return 2

    rendered = (
        json.dumps(report, indent=2, ensure_ascii=False)
        if args.format == "json"
        else None
    )
    if args.output:
        output = rendered if rendered is not None else json.dumps(report, indent=2, ensure_ascii=False)
        Path(args.output).write_text(output + "\n", encoding="utf-8")
    if rendered is not None:
        print(rendered)
    else:
        print_text(report)

    if report["errors"] or (args.strict and report["warnings"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
