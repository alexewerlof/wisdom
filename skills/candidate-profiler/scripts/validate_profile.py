#!/usr/bin/env python3
"""Zero-dependency validator for candidate-profile.json (Job Hunting pillar).

Validates structure, 1:N chapters -> starls[] depth, dates, timeline gaps and
overlaps, quantified metrics, granular education/honors/hobbies, tri-state
optional sections (missing vs null vs populated), legal jurisdiction, and
placeholder hygiene. Emits precise error codes and follow_up_question prompts
so AI agents (e.g. candidate-profiler) can interview users to close every gap.

Requires only Python 3 standard library (no third-party packages).

Usage:
  python3 validate_profile.py candidate-profile.json
  python3 validate_profile.py candidate-profile.json --json
  python3 validate_profile.py candidate-profile.json --strict
  python3 validate_profile.py --template
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Any

SUPPORTED_SCHEMA_VERSION = "1.0"
DATE_YM_RE = re.compile(r"^(\d{4})-(0[1-9]|1[0-2])$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
COUNTRY_CODE_RE = re.compile(r"^[A-Z]{2}$")
URL_RE = re.compile(r"^https?://[^\s/$.?#].[^\s]*$", re.IGNORECASE)
QUANT_RE = re.compile(r"(\d|%|x\b|\$|€|£|\bk\b|\bm\b|\bb\b)", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(
    r"(\bTBD\b|\bTODO\b|\bFIXME\b|\[insert\b|\[your\b|<[a-z][a-z0-9 _-]{1,30}>|"
    r"example\.com|\bjohn\s+doe\b|\bjane\s+doe\b|\bXXX\b)",
    re.IGNORECASE,
)

STARL_FIELDS = ("situation", "task", "action", "results", "learning")
LONG_TENURE_MONTHS = 24
TIMELINE_GAP_MONTHS = 4  # flag gaps strictly > 3 months


@dataclass
class ValidationIssue:
    severity: str  # "error" | "warning"
    code: str
    path: str
    message: str
    follow_up_question: str


def parse_ym(value: Any, *, allow_present: bool = False) -> tuple[int, int] | None:
    """Parse YYYY-MM (or 'Present' when allowed) into a (year, month) tuple."""
    if not isinstance(value, str):
        return None
    cleaned = value.strip()
    if allow_present and cleaned.lower() == "present":
        today = date.today()
        return (today.year, today.month)
    m = DATE_YM_RE.match(cleaned)
    if not m:
        return None
    return (int(m.group(1)), int(m.group(2)))


def months_between(start: tuple[int, int], end: tuple[int, int]) -> int:
    """Return whole-month span between two (year, month) tuples."""
    return (end[0] - start[0]) * 12 + (end[1] - start[1])


def is_non_empty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def scan_placeholders(obj: Any, path: str, issues: list[ValidationIssue]) -> None:
    """Recursively detect placeholder strings anywhere in the JSON document."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            child_path = f"{path}.{k}" if path else str(k)
            scan_placeholders(v, child_path, issues)
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            scan_placeholders(item, f"{path}[{idx}]", issues)
    elif isinstance(obj, str) and PLACEHOLDER_RE.search(obj):
        issues.append(
            ValidationIssue(
                severity="error",
                code="PLACEHOLDER_DETECTED",
                path=path,
                message=f"Placeholder text detected: {obj!r}",
                follow_up_question=(
                    f"Field '{path}' contains placeholder text ({obj!r}). "
                    "What is the verified real value, or should we remove it / set the section to null?"
                ),
            )
        )


def validate_optional_url(url: Any, path: str, label: str, issues: list[ValidationIssue]) -> None:
    if is_non_empty_str(url) and not URL_RE.match(url.strip()):
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVALID_URL",
                path=path,
                message=f"{label}: invalid URL {url!r}.",
                follow_up_question=(
                    f"The URL {url!r} for {label} is not a valid http(s) link. "
                    "Could you provide the exact URL or remove it?"
                ),
            )
        )


def validate_date_range(
    start_raw: Any,
    end_raw: Any,
    path: str,
    label: str,
    issues: list[ValidationIssue],
    *,
    allow_present: bool = True,
) -> tuple[tuple[int, int] | None, tuple[int, int] | None]:
    """Validate start_date and end_date in YYYY-MM format and chronological order."""
    start = parse_ym(start_raw, allow_present=False)
    end = parse_ym(end_raw, allow_present=allow_present)
    today_ym = (date.today().year, date.today().month)

    if start is None:
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVALID_DATE_FORMAT",
                path=f"{path}.start_date",
                message=f"{label}: start_date must use 'YYYY-MM' format (got {start_raw!r}).",
                follow_up_question=(
                    f"What was the exact start month and year (YYYY-MM) for {label}?"
                ),
            )
        )
    elif start > today_ym:
        issues.append(
            ValidationIssue(
                severity="error",
                code="FUTURE_START_DATE",
                path=f"{path}.start_date",
                message=f"{label}: start_date {start_raw!r} is in the future.",
                follow_up_question=(
                    f"The start date {start_raw!r} for {label} is in the future. "
                    "Could you confirm the correct YYYY-MM start date?"
                ),
            )
        )

    if end is None:
        hint = "'YYYY-MM' or 'Present'" if allow_present else "'YYYY-MM'"
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVALID_DATE_FORMAT",
                path=f"{path}.end_date",
                message=f"{label}: end_date must use {hint} format (got {end_raw!r}).",
                follow_up_question=(
                    f"What was the exact end month and year ({hint}) for {label}?"
                ),
            )
        )

    if start is not None and end is not None and start > end:
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVERTED_DATE_RANGE",
                path=path,
                message=f"{label}: start_date ({start_raw}) is after end_date ({end_raw}).",
                follow_up_question=(
                    f"For {label}, start_date ({start_raw}) is later than end_date ({end_raw}). "
                    "Which dates are accurate?"
                ),
            )
        )

    return start, end


def check_tristate_section(
    data: dict[str, Any],
    key: str,
    label: str,
    interview_question: str,
    issues: list[ValidationIssue],
) -> list[Any] | None:
    """Enforce tri-state interview contract: absent (unasked) vs null (skipped) vs populated list."""
    if key not in data:
        issues.append(
            ValidationIssue(
                severity="warning",
                code="SECTION_NOT_INTERVIEWED",
                path=key,
                message=f"Section '{key}' ({label}) is omitted — not yet interviewed.",
                follow_up_question=(
                    f"{interview_question} (If you have none or prefer to skip {label}, "
                    f"let me know and I will record '{key}': null.)"
                ),
            )
        )
        return None

    val = data[key]
    if val is None:
        return None

    if not isinstance(val, list):
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVALID_FIELD_TYPE",
                path=key,
                message=f"Section '{key}' must be a list of entries or null.",
                follow_up_question=(
                    f"Should '{key}' ({label}) contain structured entries, or should we set it to null?"
                ),
            )
        )
        return None

    if not val:
        issues.append(
            ValidationIssue(
                severity="warning",
                code="SECTION_EMPTY_UNCONFIRMED",
                path=key,
                message=f"Section '{key}' ({label}) is an empty list [] — unclear if skipped or incomplete.",
                follow_up_question=(
                    f"{interview_question} If you want to skip {label}, confirm so we can set '{key}' to null."
                ),
            )
        )
        return None

    return val


def validate_starls(
    block: dict[str, Any],
    path: str,
    label: str,
    issues: list[ValidationIssue],
) -> int:
    """Validate 1:N starls[] array on a role or chapter."""
    if "starl" in block and "starls" not in block:
        issues.append(
            ValidationIssue(
                severity="error",
                code="DEPRECATED_SINGULAR_STARL",
                path=f"{path}.starl",
                message=f"{label}: use a 'starls' array (1:N per chapter/role) instead of singular 'starl'.",
                follow_up_question=(
                    f"Convert '{path}.starl' into a 'starls' list and ask if there are additional "
                    f"projects or stories from {label}."
                ),
            )
        )
        return 0

    starls = block.get("starls")
    if not isinstance(starls, list) or not starls:
        issues.append(
            ValidationIssue(
                severity="warning",
                code="MISSING_STARLS",
                path=f"{path}.starls",
                message=f"{label}: no STARL stories recorded in 'starls[]'.",
                follow_up_question=(
                    f"What was a key project, incident, or leadership win during {label} "
                    "that we can capture as a STARL story?"
                ),
            )
        )
        return 0

    for idx, entry in enumerate(starls):
        s_path = f"{path}.starls[{idx}]"
        if not isinstance(entry, dict):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_STARL_ENTRY",
                    path=s_path,
                    message=f"{label}: starls[{idx}] must be a JSON object.",
                    follow_up_question=f"Please structure STARL story #{idx + 1} for {label} as an object.",
                )
            )
            continue

        story_title = entry.get("title")
        if not is_non_empty_str(story_title):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="MISSING_REQUIRED_FIELD",
                    path=f"{s_path}.title",
                    message=f"{label}: starls[{idx}] is missing a short 'title'.",
                    follow_up_question=f"What short title best summarizes project/story #{idx + 1} in {label}?",
                )
            )
            story_label = f"STARL #{idx + 1} in {label}"
        else:
            story_label = f"'{story_title}' ({label})"

        missing_starl = [k for k in STARL_FIELDS if not is_non_empty_str(entry.get(k))]
        if missing_starl:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    code="INCOMPLETE_STARL",
                    path=s_path,
                    message=f"{story_label}: missing STARL fields: {', '.join(missing_starl)}.",
                    follow_up_question=(
                        f"For {story_label}, could you share the {missing_starl[0]} "
                        f"(still missing: {', '.join(missing_starl)})?"
                    ),
                )
            )

        results_text = entry.get("results", "") if isinstance(entry.get("results"), str) else ""
        metrics = entry.get("metrics")
        metrics_text = " ".join(str(m) for m in metrics) if isinstance(metrics, list) else ""
        if not QUANT_RE.search(f"{results_text} {metrics_text}"):
            issues.append(
                ValidationIssue(
                    severity="warning",
                    code="UNQUANTIFIED_RESULT",
                    path=f"{s_path}.metrics",
                    message=f"{story_label}: results/metrics lack concrete numbers or scale.",
                    follow_up_question=(
                        f"For {story_label}, can you quantify the outcome or scale "
                        "(e.g., % change, multiplier, latency drop, cost saved, users, or teams)?"
                    ),
                )
            )

        artifacts = entry.get("artifacts", [])
        if isinstance(artifacts, list):
            for a_idx, art in enumerate(artifacts):
                if isinstance(art, dict):
                    validate_optional_url(
                        art.get("url"), f"{s_path}.artifacts[{a_idx}].url", story_label, issues
                    )

    return len(starls)


def validate_basics(data: dict[str, Any], issues: list[ValidationIssue]) -> None:
    basics = data.get("basics")
    if not isinstance(basics, dict):
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_REQUIRED_FIELD",
                path="basics",
                message="Missing required top-level 'basics' object.",
                follow_up_question="What is your full name, email address, and city/country?",
            )
        )
        return

    if not is_non_empty_str(basics.get("full_name")):
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_REQUIRED_FIELD",
                path="basics.full_name",
                message="Missing candidate full_name.",
                follow_up_question="What full name should appear on your tailored CVs?",
            )
        )

    email = basics.get("email")
    if not is_non_empty_str(email):
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_REQUIRED_FIELD",
                path="basics.email",
                message="Missing candidate email.",
                follow_up_question="What professional email address should be used for applications?",
            )
        )
    elif not EMAIL_RE.match(email.strip()):
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVALID_EMAIL",
                path="basics.email",
                message=f"Invalid email format: {email!r}.",
                follow_up_question=f"The email {email!r} looks malformed. What is your exact email address?",
            )
        )

    if not is_non_empty_str(basics.get("phone")):
        issues.append(
            ValidationIssue(
                severity="warning",
                code="MISSING_PHONE",
                path="basics.phone",
                message="Phone number is missing (recommended for CV headers and erasure identity verification).",
                follow_up_question="Would you like to include a phone number (with country code) on your profile?",
            )
        )

    loc = basics.get("location")
    if not isinstance(loc, dict) or not is_non_empty_str(loc.get("city")) or not is_non_empty_str(loc.get("country")):
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_REQUIRED_FIELD",
                path="basics.location",
                message="basics.location must include non-empty 'city' and 'country'.",
                follow_up_question="Which city and country are you currently based in?",
            )
        )

    jur = basics.get("jurisdiction")
    if not isinstance(jur, dict) or not is_non_empty_str(jur.get("country_code")):
        issues.append(
            ValidationIssue(
                severity="warning",
                code="MISSING_JURISDICTION",
                path="basics.jurisdiction",
                message=(
                    "Missing basics.jurisdiction.country_code (needed so candidate-data-erasure "
                    "cites the correct privacy statute instead of assuming GDPR)."
                ),
                follow_up_question=(
                    "Which country (and state/province, if applicable, e.g., California or Quebec) "
                    "governs your personal data privacy rights?"
                ),
            )
        )
    else:
        cc = jur["country_code"].strip().upper()
        if not COUNTRY_CODE_RE.match(cc):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_COUNTRY_CODE",
                    path="basics.jurisdiction.country_code",
                    message=f"country_code must be a 2-letter ISO code (got {jur['country_code']!r}).",
                    follow_up_question=(
                        "Please confirm your 2-letter country code (e.g., SE, DE, GB, US, BR, IN, CA)."
                    ),
                )
            )

    links = basics.get("links")
    if isinstance(links, dict):
        for key in ("linkedin", "website"):
            validate_optional_url(links.get(key), f"basics.links.{key}", key, issues)
        gh = links.get("github")
        if isinstance(gh, dict):
            validate_optional_url(gh.get("url"), "basics.links.github.url", "GitHub", issues)
        blogs = links.get("blogs")
        if isinstance(blogs, list):
            for idx, b in enumerate(blogs):
                if isinstance(b, dict):
                    validate_optional_url(
                        b.get("url"), f"basics.links.blogs[{idx}].url", f"blog #{idx + 1}", issues
                    )


def validate_competencies(data: dict[str, Any], issues: list[ValidationIssue]) -> int:
    comps = data.get("core_competencies")
    if not isinstance(comps, list) or not comps:
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_REQUIRED_FIELD",
                path="core_competencies",
                message="core_competencies must be a non-empty list of competency pillars.",
                follow_up_question=(
                    "What are your top 3–10 core competency pillars (technical domains, leadership scope, or stacks)?"
                ),
            )
        )
        return 0

    if len(comps) < 3:
        issues.append(
            ValidationIssue(
                severity="warning",
                code="FEW_COMPETENCIES",
                path="core_competencies",
                message=f"Only {len(comps)} competency pillar(s) listed (recommended >= 3).",
                follow_up_question=(
                    "Are there other core competency areas (e.g., cloud, architecture, leadership, domain expertise) "
                    "we should add to core_competencies?"
                ),
            )
        )

    for idx, comp in enumerate(comps):
        c_path = f"core_competencies[{idx}]"
        if not isinstance(comp, dict) or not is_non_empty_str(comp.get("pillar")) or not is_non_empty_str(comp.get("details")):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_COMPETENCY",
                    path=c_path,
                    message=f"{c_path} must include non-empty 'pillar' and 'details'.",
                    follow_up_question=f"Please provide a pillar name and brief details for competency #{idx + 1}.",
                )
            )
    return len(comps)


def validate_experience(data: dict[str, Any], issues: list[ValidationIssue]) -> tuple[int, int]:
    exp = data.get("experience")
    if not isinstance(exp, list) or not exp:
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_REQUIRED_FIELD",
                path="experience",
                message="experience must be a non-empty list of work history entries.",
                follow_up_question=(
                    "Let's build your work history in reverse chronological order. "
                    "What is your most recent company, job title, location, and YYYY-MM dates?"
                ),
            )
        )
        return (0, 0)

    total_starls = 0
    full_time_spans: list[tuple[tuple[int, int], tuple[int, int], str, int]] = []

    for idx, role in enumerate(exp):
        r_path = f"experience[{idx}]"
        if not isinstance(role, dict):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_ROLE_ENTRY",
                    path=r_path,
                    message=f"{r_path} must be a JSON object.",
                    follow_up_question=f"Please provide structured details for work history entry #{idx + 1}.",
                )
            )
            continue

        company = role.get("company")
        title = role.get("title")
        label = f"{title or 'Role'} at {company or f'experience[{idx}]'}"

        for req_key in ("company", "title", "location"):
            if not is_non_empty_str(role.get(req_key)):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="MISSING_REQUIRED_FIELD",
                        path=f"{r_path}.{req_key}",
                        message=f"{label}: missing required '{req_key}'.",
                        follow_up_question=f"What is the {req_key} for experience entry #{idx + 1}?",
                    )
                )

        start, end = validate_date_range(
            role.get("start_date"), role.get("end_date"), r_path, label, issues, allow_present=True
        )

        emp_type = str(role.get("employment_type", "full-time")).strip().lower()
        if start and end and start <= end and emp_type == "full-time":
            full_time_spans.append((start, end, label, idx))

        chapters = role.get("chapters")
        if isinstance(chapters, list) and chapters:
            for c_idx, ch in enumerate(chapters):
                ch_path = f"{r_path}.chapters[{c_idx}]"
                if not isinstance(ch, dict):
                    issues.append(
                        ValidationIssue(
                            severity="error",
                            code="INVALID_CHAPTER_ENTRY",
                            path=ch_path,
                            message=f"{label}: chapter[{c_idx}] must be an object.",
                            follow_up_question=f"Please describe chapter #{c_idx + 1} during your time at {company}.",
                        )
                    )
                    continue
                ch_title = ch.get("title") or f"Chapter {c_idx + 1}"
                ch_label = f"{ch_title} ({company})"
                if not is_non_empty_str(ch.get("title")):
                    issues.append(
                        ValidationIssue(
                            severity="error",
                            code="MISSING_REQUIRED_FIELD",
                            path=f"{ch_path}.title",
                            message=f"{ch_label}: missing chapter title.",
                            follow_up_question=f"What was your role title in chapter #{c_idx + 1} at {company}?",
                        )
                    )
                c_start, c_end = validate_date_range(
                    ch.get("start_date"), ch.get("end_date"), ch_path, ch_label, issues, allow_present=True
                )
                if start and end and c_start and c_end:
                    if c_start < start or c_end > end:
                        issues.append(
                            ValidationIssue(
                                severity="error",
                                code="CHAPTER_OUTSIDE_ROLE_DATES",
                                path=ch_path,
                                message=(
                                    f"{ch_label}: chapter dates ({ch.get('start_date')}..{ch.get('end_date')}) "
                                    f"fall outside parent role ({role.get('start_date')}..{role.get('end_date')})."
                                ),
                                follow_up_question=(
                                    f"The dates for {ch_label} extend outside your overall tenure at {company}. "
                                    "Could you confirm the exact start and end months?"
                                ),
                            )
                        )
                total_starls += validate_starls(ch, ch_path, ch_label, issues)
        else:
            if start and end and months_between(start, end) >= LONG_TENURE_MONTHS:
                issues.append(
                    ValidationIssue(
                        severity="warning",
                        code="LONG_TENURE_UNSPLIT",
                        path=r_path,
                        message=(
                            f"{label} spans {months_between(start, end)} months without nested 'chapters[]'."
                        ),
                        follow_up_question=(
                            f"During your {months_between(start, end)}-month tenure at {company}, did your scope "
                            "evolve across different teams, promotions, or distinct chapters?"
                        ),
                    )
                )
            total_starls += validate_starls(role, r_path, label, issues)

    if len(full_time_spans) >= 2:
        for i in range(len(full_time_spans) - 1):
            newer_start, newer_end, newer_label, newer_idx = full_time_spans[i]
            older_start, older_end, older_label, older_idx = full_time_spans[i + 1]

            if older_end > newer_end:
                issues.append(
                    ValidationIssue(
                        severity="warning",
                        code="NOT_REVERSE_CHRONOLOGICAL",
                        path=f"experience[{older_idx}]",
                        message=(
                            f"{older_label} ends later than {newer_label}; experience should be reverse chronological."
                        ),
                        follow_up_question=(
                            f"Could you confirm the chronological order between {newer_label} and {older_label}?"
                        ),
                    )
                )

            gap = months_between(older_end, newer_start)
            if gap >= TIMELINE_GAP_MONTHS:
                issues.append(
                    ValidationIssue(
                        severity="warning",
                        code="TIMELINE_GAP",
                        path=f"experience[{newer_idx}]",
                        message=(
                            f"{gap}-month gap between {older_label} (ended {older_end[0]}-{older_end[1]:02d}) "
                            f"and {newer_label} (started {newer_start[0]}-{newer_start[1]:02d})."
                        ),
                        follow_up_question=(
                            f"There is a {gap}-month gap between {older_label} and {newer_label}. "
                            "Was there another role, sabbatical, study period, or consulting stint during that time?"
                        ),
                    )
                )
            elif gap < -1:
                issues.append(
                    ValidationIssue(
                        severity="warning",
                        code="DATE_OVERLAP",
                        path=f"experience[{newer_idx}]",
                        message=(
                            f"Full-time overlap of {-gap} months between {newer_label} and {older_label}."
                        ),
                        follow_up_question=(
                            f"Your dates for {newer_label} and {older_label} overlap by {-gap} months. "
                            "Was one of them part-time/advisory (set employment_type), or should we adjust the dates?"
                        ),
                    )
                )

    return (len(exp), total_starls)


def check_no_earlier_experience(data: dict[str, Any], issues: list[ValidationIssue]) -> None:
    if "earlier_experience" in data:
        issues.append(
            ValidationIssue(
                severity="error",
                code="DEPRECATED_EARLIER_EXPERIENCE",
                path="earlier_experience",
                message=(
                    "'earlier_experience' is deprecated — store all roles uniformly in 'experience[]' "
                    "with full STARL granularity and let cv-tailor summarize older roles at presentation time."
                ),
                follow_up_question=(
                    "Move the roles from 'earlier_experience' into 'experience[]' and interview the user "
                    "for full dates, technologies, and STARL stories so no career history granularity is lost."
                ),
            )
        )


def validate_education(data: dict[str, Any], issues: list[ValidationIssue]) -> int:
    edu = check_tristate_section(
        data,
        "education",
        "formal education",
        "What formal education, degrees, or equivalent programs should we record (including thesis, coursework, or honors)?",
        issues,
    )
    if not edu:
        return 0

    for idx, item in enumerate(edu):
        ed_path = f"education[{idx}]"
        if not isinstance(item, dict):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_EDUCATION_ENTRY",
                    path=ed_path,
                    message=f"{ed_path} must be an object.",
                    follow_up_question=f"Please provide degree, field_of_study, institution, and dates for education entry #{idx + 1}.",
                )
            )
            continue
        label = f"{item.get('degree') or 'Degree'} at {item.get('institution') or ed_path}"
        for req_key in ("degree", "field_of_study", "institution", "location"):
            if not is_non_empty_str(item.get(req_key)):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="MISSING_REQUIRED_FIELD",
                        path=f"{ed_path}.{req_key}",
                        message=f"{label}: missing required '{req_key}'.",
                        follow_up_question=f"What is the {req_key.replace('_', ' ')} for {label}?",
                    )
                )
        validate_date_range(
            item.get("start_date"), item.get("end_date"), ed_path, label, issues, allow_present=True
        )
        has_depth = (
            is_non_empty_str(item.get("thesis_or_focus"))
            or (isinstance(item.get("coursework"), list) and bool(item.get("coursework")))
            or (isinstance(item.get("honors"), list) and bool(item.get("honors")))
            or (isinstance(item.get("projects"), list) and bool(item.get("projects")))
        )
        if not has_depth:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    code="INCOMPLETE_EDUCATION",
                    path=ed_path,
                    message=f"{label}: lacks thesis_or_focus, coursework, honors, or notable projects.",
                    follow_up_question=(
                        f"For your {label}, did you have a thesis topic, specialization focus, "
                        "relevant coursework, academic honors, or standout projects worth recording?"
                    ),
                )
            )
    return len(edu)


def validate_certifications(data: dict[str, Any], issues: list[ValidationIssue]) -> int:
    certs = check_tristate_section(
        data,
        "certifications",
        "professional certifications",
        "Do you hold any verified technical or professional certifications (e.g., cloud, security, architecture)?",
        issues,
    )
    if not certs:
        return 0
    for idx, cert in enumerate(certs):
        c_path = f"certifications[{idx}]"
        if not isinstance(cert, dict):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_CERTIFICATION_ENTRY",
                    path=c_path,
                    message=f"{c_path} must be an object.",
                    follow_up_question=f"Please provide name, issuer, and issue_date for certification #{idx + 1}.",
                )
            )
            continue
        label = str(cert.get("name") or f"certification #{idx + 1}")
        for req_key in ("name", "issuer"):
            if not is_non_empty_str(cert.get(req_key)):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="MISSING_REQUIRED_FIELD",
                        path=f"{c_path}.{req_key}",
                        message=f"{label}: missing required '{req_key}'.",
                        follow_up_question=f"What is the {req_key} for {label}?",
                    )
                )
        issue_ym = parse_ym(cert.get("issue_date"), allow_present=False)
        if issue_ym is None:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_DATE_FORMAT",
                    path=f"{c_path}.issue_date",
                    message=f"{label}: issue_date must use 'YYYY-MM' format (got {cert.get('issue_date')!r}).",
                    follow_up_question=f"In which month and year (YYYY-MM) was {label} issued?",
                )
            )
        if cert.get("expiry_date") is not None:
            exp_ym = parse_ym(cert.get("expiry_date"), allow_present=False)
            if exp_ym is None:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="INVALID_DATE_FORMAT",
                        path=f"{c_path}.expiry_date",
                        message=f"{label}: expiry_date must use 'YYYY-MM' format or null.",
                        follow_up_question=f"When does {label} expire (YYYY-MM), or does it not expire (null)?",
                    )
                )
            elif issue_ym and exp_ym < issue_ym:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="INVERTED_DATE_RANGE",
                        path=c_path,
                        message=f"{label}: expiry_date is before issue_date.",
                        follow_up_question=f"The expiry date for {label} is earlier than its issue date. Which dates are correct?",
                    )
                )
        validate_optional_url(cert.get("url"), f"{c_path}.url", label, issues)
    return len(certs)


def validate_honors(data: dict[str, Any], issues: list[ValidationIssue]) -> int:
    honors = check_tristate_section(
        data,
        "honors_and_awards",
        "honors, awards, publications, and patents",
        "Do you have any awards, competitions, peer-reviewed publications, patents, or books to record?",
        issues,
    )
    if not honors:
        return 0
    for idx, item in enumerate(honors):
        h_path = f"honors_and_awards[{idx}]"
        if not isinstance(item, dict):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_HONOR_ENTRY",
                    path=h_path,
                    message=f"{h_path} must be an object.",
                    follow_up_question=f"Please provide title, issuer, date, and details for honor #{idx + 1}.",
                )
            )
            continue
        label = str(item.get("title") or f"honor #{idx + 1}")
        for req_key in ("title", "issuer", "details"):
            if not is_non_empty_str(item.get(req_key)):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="MISSING_REQUIRED_FIELD",
                        path=f"{h_path}.{req_key}",
                        message=f"{label}: missing required '{req_key}'.",
                        follow_up_question=f"What is the {req_key} for {label}?",
                    )
                )
        if parse_ym(item.get("date"), allow_present=False) is None:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_DATE_FORMAT",
                    path=f"{h_path}.date",
                    message=f"{label}: date must use 'YYYY-MM' format (got {item.get('date')!r}).",
                    follow_up_question=f"In which month and year (YYYY-MM) did you receive {label}?",
                )
            )
        validate_optional_url(item.get("url"), f"{h_path}.url", label, issues)
    return len(honors)


def validate_hobbies(data: dict[str, Any], issues: list[ValidationIssue]) -> int:
    hobbies = check_tristate_section(
        data,
        "hobbies_and_extracurriculars",
        "hobbies, open-source communities, and extracurricular activities",
        "Are there any hobbies, open-source communities, meetups, volunteering, or extracurricular activities you'd like to include?",
        issues,
    )
    if not hobbies:
        return 0
    for idx, item in enumerate(hobbies):
        hb_path = f"hobbies_and_extracurriculars[{idx}]"
        if not isinstance(item, dict):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_HOBBY_ENTRY",
                    path=hb_path,
                    message=f"{hb_path} must be an object.",
                    follow_up_question=f"Please provide activity and details for extracurricular #{idx + 1}.",
                )
            )
            continue
        label = str(item.get("activity") or f"activity #{idx + 1}")
        for req_key in ("activity", "details"):
            if not is_non_empty_str(item.get(req_key)):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="MISSING_REQUIRED_FIELD",
                        path=f"{hb_path}.{req_key}",
                        message=f"{label}: missing required '{req_key}'.",
                        follow_up_question=f"What is the {req_key} for extracurricular '{label}'?",
                    )
                )
        validate_optional_url(item.get("url"), f"{hb_path}.url", label, issues)
    return len(hobbies)


def validate_profile_data(data: Any) -> dict[str, Any]:
    """Validate an already-parsed candidate profile object and return a structured report."""
    issues: list[ValidationIssue] = []

    if not isinstance(data, dict):
        issues.append(
            ValidationIssue(
                severity="error",
                code="INVALID_ROOT_TYPE",
                path="$",
                message="Root of candidate-profile.json must be a JSON object.",
                follow_up_question="Please re-generate candidate-profile.json as a top-level JSON object using candidate-profiler.",
            )
        )
        return _build_report(issues, roles=0, starls=0, competencies=0, education=0, honors=0, hobbies=0)

    version = data.get("schema_version")
    if not is_non_empty_str(version):
        issues.append(
            ValidationIssue(
                severity="error",
                code="MISSING_SCHEMA_VERSION",
                path="schema_version",
                message=f"Missing schema_version (expected {SUPPORTED_SCHEMA_VERSION!r}).",
                follow_up_question=f"Set schema_version to {SUPPORTED_SCHEMA_VERSION!r}.",
            )
        )
    elif version != SUPPORTED_SCHEMA_VERSION:
        issues.append(
            ValidationIssue(
                severity="error",
                code="UNSUPPORTED_SCHEMA_VERSION",
                path="schema_version",
                message=f"Unsupported schema_version {version!r} (expected {SUPPORTED_SCHEMA_VERSION!r}).",
                follow_up_question=f"Migrate candidate-profile.json to schema_version {SUPPORTED_SCHEMA_VERSION!r}.",
            )
        )

    scan_placeholders(data, "", issues)
    validate_basics(data, issues)
    comp_count = validate_competencies(data, issues)
    role_count, starl_count = validate_experience(data, issues)
    check_no_earlier_experience(data, issues)
    edu_count = validate_education(data, issues)
    validate_certifications(data, issues)
    honors_count = validate_honors(data, issues)
    hobbies_count = validate_hobbies(data, issues)

    return _build_report(
        issues,
        roles=role_count,
        starls=starl_count,
        competencies=comp_count,
        education=edu_count,
        honors=honors_count,
        hobbies=hobbies_count,
    )


def _build_report(
    issues: list[ValidationIssue],
    *,
    roles: int,
    starls: int,
    competencies: int,
    education: int,
    honors: int,
    hobbies: int,
) -> dict[str, Any]:
    errors = [asdict(i) for i in issues if i.severity == "error"]
    warnings = [asdict(i) for i in issues if i.severity == "warning"]
    return {
        "ok": len(errors) == 0,
        "ready_for_cv_tailor": len(errors) == 0 and roles > 0 and starls > 0 and competencies > 0,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "roles": roles,
            "starls": starls,
            "core_competencies": competencies,
            "education": education,
            "honors_and_awards": honors,
            "hobbies_and_extracurriculars": hobbies,
        },
    }


def validate_profile_file(path: Path) -> dict[str, Any]:
    """Load and validate candidate-profile.json from disk."""
    if not path.is_file():
        return _build_report(
            [
                ValidationIssue(
                    severity="error",
                    code="FILE_NOT_FOUND",
                    path=str(path),
                    message=f"Profile file not found: {path}",
                    follow_up_question=(
                        "No candidate-profile.json file was found. Would you like to create one now "
                        "using the candidate-profiler interview?"
                    ),
                )
            ],
            roles=0,
            starls=0,
            competencies=0,
            education=0,
            honors=0,
            hobbies=0,
        )
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return _build_report(
            [
                ValidationIssue(
                    severity="error",
                    code="INVALID_JSON",
                    path=str(path),
                    message=f"Could not parse JSON: {exc}",
                    follow_up_question=(
                        "Your candidate-profile.json could not be parsed as valid JSON. "
                        "Paste the file or let candidate-profiler rebuild it cleanly."
                    ),
                )
            ],
            roles=0,
            starls=0,
            competencies=0,
            education=0,
            honors=0,
            hobbies=0,
        )
    return validate_profile_data(data)


def starter_template() -> dict[str, Any]:
    """Return a minimal skeleton omitting optional sections until interviewed."""
    return {
        "schema_version": SUPPORTED_SCHEMA_VERSION,
        "basics": {
            "full_name": "",
            "email": "",
            "phone": "",
            "location": {"city": "", "country": ""},
            "jurisdiction": {"country_code": "", "region": "", "privacy_regime": ""},
            "links": {
                "linkedin": "",
                "website": "",
                "github": {"url": "", "include_when": []},
                "blogs": [],
            },
        },
        "core_competencies": [],
        "experience": [],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate candidate-profile.json for completeness and ATS/tailoring readiness."
    )
    parser.add_argument("profile", nargs="?", help="Path to candidate-profile.json")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings too.")
    parser.add_argument("--template", action="store_true", help="Print an empty starter JSON template.")
    args = parser.parse_args(argv)

    if args.template:
        print(json.dumps(starter_template(), indent=2))
        return 0

    if not args.profile:
        parser.print_usage(sys.stderr)
        print("Error: provide a path to candidate-profile.json or pass --template.", file=sys.stderr)
        return 2

    report = validate_profile_file(Path(args.profile))
    failed = (not report["ok"]) or (args.strict and report["warning_count"] > 0)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        st = report["stats"]
        print(
            f"Profile check: {st['roles']} role(s), {st['starls']} STARL story(s), "
            f"{st['core_competencies']} competency pillar(s), {st['education']} education entry(s)"
        )
        for err in report["errors"]:
            print(f"[ERROR] {err['code']} ({err['path']}): {err['message']}")
            print(f"        Ask user: {err['follow_up_question']}")
        for warn in report["warnings"]:
            print(f"[WARN ] {warn['code']} ({warn['path']}): {warn['message']}")
            print(f"        Ask user: {warn['follow_up_question']}")
        verdict = "FAILED" if failed else "PASSED"
        print(
            f"\n{verdict}: {report['error_count']} error(s), {report['warning_count']} warning(s) | "
            f"ready_for_cv_tailor={report['ready_for_cv_tailor']}"
        )

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
