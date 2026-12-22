#!/usr/bin/env python3
"""Trigger-routing and A/B output-quality evaluation harness for wisdom skills.

Follows the Verifier Box Hierarchy from skills/multi-agent-reliability:
  1. Deterministic / offline checks first (lexical routing, description collisions,
     regex/structural behavioral assertions).
  2. Live LLM skill-routing evaluation (catalog-only discovery).
  3. A/B Treatment (with skill) vs. Baseline (no skill) evaluation graded by
     deterministic assertions + Cross-Model LLM-as-a-Judge using references/rubric.md.

Zero external dependencies beyond Python 3 stdlib + PyYAML.

Examples:
  ./evals/run_evals.py collisions
  ./evals/run_evals.py trigger --mode lexical
  ./evals/run_evals.py trigger --mode llm --provider openai --model gpt-4.1-mini
  ./evals/run_evals.py quality --dry-run
  ./evals/run_evals.py quality --provider openai --model gpt-4.1-mini \\
      --judge-provider anthropic --judge-model claude-sonnet-4-20250514 --skill decision-record
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print("Error: PyYAML is required (python3 -m pip install pyyaml).", file=sys.stderr)
    sys.exit(2)


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
EVALS_DIR = REPO_ROOT / "evals"
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", re.DOTALL)

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "before", "but", "by", "can",
    "do", "does", "for", "from", "get", "has", "have", "help", "how", "i", "if",
    "in", "into", "is", "it", "its", "just", "me", "my", "no", "not", "of",
    "on", "or", "our", "out", "over", "right", "should", "so", "that", "the",
    "their", "them", "then", "there", "these", "they", "this", "to", "up",
    "us", "use", "using", "vs", "want", "we", "what", "when", "whether",
    "which", "while", "who", "why", "will", "with", "without", "you", "your",
    "skill", "distilled", "alex", "ewerlof", "ewerlöf", "essays", "essay",
}


@dataclass
class SkillMeta:
    name: str
    description: str
    skill_dir: Path
    body: str


def load_skill_catalog() -> dict[str, SkillMeta]:
    catalog: dict[str, SkillMeta] = {}
    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        text = skill_md.read_text(encoding="utf-8")
        m = FRONTMATTER_RE.match(text)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1))
        name = str(fm["name"]).strip()
        desc = str(fm["description"]).strip()
        body = text[m.end() :].strip()
        catalog[name] = SkillMeta(name=name, description=desc, skill_dir=skill_dir, body=body)
    return catalog


# =============================================================================
# Offline TF-IDF Lexical Scorer (for routing smoke test & description collisions)
# =============================================================================


def tokenize(text: str) -> list[str]:
    cleaned = text.lower().replace("×", "x").replace("→", " ")
    raw_tokens = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", cleaned)
    tokens: list[str] = []
    for tok in raw_tokens:
        if len(tok) < 2:
            continue
        parts = tok.split("-") if "-" in tok else [tok]
        if tok not in STOPWORDS:
            tokens.append(tok)
        if len(parts) > 1:
            for p in parts:
                if len(p) >= 2 and p not in STOPWORDS:
                    tokens.append(p)
    # Add light unigram stems (plural/gerund normalization) + bigrams
    normalized: list[str] = []
    for t in tokens:
        if len(t) > 4 and t.endswith("ies"):
            stem = t[:-3] + "y"
        elif len(t) > 4 and t.endswith("ing"):
            stem = t[:-3]
        elif len(t) > 3 and t.endswith("s") and not t.endswith(("ss", "us", "is", "ops")):
            stem = t[:-1]
        else:
            stem = t
        normalized.append(stem)

    bigrams = [
        f"{normalized[i]}_{normalized[i + 1]}"
        for i in range(len(normalized) - 1)
    ]
    return normalized + bigrams


class TfidfIndex:
    def __init__(self, docs: dict[str, list[str]]) -> None:
        self.doc_names = sorted(docs.keys())
        n_docs = len(docs)
        df: Counter[str] = Counter()
        for toks in docs.values():
            df.update(set(toks))
        self.idf = {
            tok: math.log((n_docs + 1) / (freq + 1)) + 1.0
            for tok, freq in df.items()
        }
        self.oov_idf = math.log(n_docs + 1) + 1.0
        self.vectors: dict[str, dict[str, float]] = {}
        self.norms: dict[str, float] = {}
        for name, toks in docs.items():
            vec, norm = self._vectorize(toks)
            self.vectors[name] = vec
            self.norms[name] = norm

    def _vectorize(self, toks: list[str]) -> tuple[dict[str, float], float]:
        tf = Counter(toks)
        vec: dict[str, float] = {}
        sq_sum = 0.0
        for tok, count in tf.items():
            w = (1.0 + math.log(count)) * self.idf.get(tok, self.oov_idf)
            sq_sum += w * w
            if tok in self.idf:
                vec[tok] = w
        return vec, math.sqrt(sq_sum) or 1.0

    def score_query(self, query_text: str) -> list[tuple[str, float]]:
        q_vec, q_norm = self._vectorize(tokenize(query_text))
        scores: list[tuple[str, float]] = []
        for name in self.doc_names:
            d_vec = self.vectors[name]
            dot = sum(val * d_vec.get(tok, 0.0) for tok, val in q_vec.items())
            sim = dot / (q_norm * self.norms[name])
            scores.append((name, sim))
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores

    def pairwise_collisions(self) -> list[tuple[float, str, str]]:
        pairs: list[tuple[float, str, str]] = []
        for i, a in enumerate(self.doc_names):
            va = self.vectors[a]
            na = self.norms[a]
            for b in self.doc_names[i + 1 :]:
                vb = self.vectors[b]
                nb = self.norms[b]
                dot = sum(val * vb.get(tok, 0.0) for tok, val in va.items())
                pairs.append((dot / (na * nb), a, b))
        pairs.sort(reverse=True)
        return pairs


def build_catalog_index(catalog: dict[str, SkillMeta]) -> TfidfIndex:
    docs: dict[str, list[str]] = {}
    for name, meta in catalog.items():
        # Repeat skill name tokens lightly to reflect name + description catalog presentation
        name_toks = tokenize(name.replace("-", " "))
        desc_toks = tokenize(meta.description)
        docs[name] = name_toks * 2 + desc_toks
    return TfidfIndex(docs)


# =============================================================================
# Provider-Agnostic LLM Client (Pure stdlib urllib — no pip installs required)
# =============================================================================


class LLMClient:
    def __init__(
        self,
        provider: str,
        model: str,
        base_url: str | None = None,
        timeout: int = 120,
    ) -> None:
        self.provider = provider.lower()
        self.model = model
        self.base_url = base_url
        self.timeout = timeout

    def _http_post_json(
        self, url: str, headers: dict[str, str], payload: dict[str, Any]
    ) -> dict[str, Any]:
        body = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(
                f"HTTP {exc.code} from {self.provider} ({url}): {err_body[:600]}"
            ) from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(
                f"Network error calling {self.provider} ({url}): {exc}"
            ) from exc

    def complete(
        self,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.0,
        max_tokens: int = 2048,
        json_mode: bool = False,
    ) -> str:
        if self.provider == "mock":
            return self._mock_complete(system_prompt, user_prompt, json_mode)

        if self.provider == "openai":
            api_key = os.environ.get("OPENAI_API_KEY", "")
            if not api_key and not self.base_url:
                raise RuntimeError("OPENAI_API_KEY environment variable is not set.")
            base = (self.base_url or "https://api.openai.com/v1").rstrip("/")
            url = f"{base}/chat/completions"
            headers = {"Content-Type": "application/json"}
            if api_key:
                headers["Authorization"] = f"Bearer {api_key}"
            payload: dict[str, Any] = {
                "model": self.model,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            }
            if json_mode:
                payload["response_format"] = {"type": "json_object"}
            data = self._http_post_json(url, headers, payload)
            return data["choices"][0]["message"]["content"]

        if self.provider == "anthropic":
            api_key = os.environ.get("ANTHROPIC_API_KEY", "")
            if not api_key:
                raise RuntimeError("ANTHROPIC_API_KEY environment variable is not set.")
            base = (self.base_url or "https://api.anthropic.com/v1").rstrip("/")
            url = f"{base}/messages"
            headers = {
                "Content-Type": "application/json",
                "x-api-key": api_key,
                "anthropic-version": "2023-06-01",
            }
            payload = {
                "model": self.model,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "system": system_prompt,
                "messages": [{"role": "user", "content": user_prompt}],
            }
            data = self._http_post_json(url, headers, payload)
            parts = [
                blk.get("text", "")
                for blk in data.get("content", [])
                if blk.get("type") == "text"
            ]
            return "".join(parts)

        if self.provider == "gemini":
            api_key = os.environ.get("GEMINI_API_KEY", "")
            if not api_key:
                raise RuntimeError("GEMINI_API_KEY environment variable is not set.")
            base = (
                self.base_url
                or "https://generativelanguage.googleapis.com/v1beta"
            ).rstrip("/")
            url = f"{base}/models/{self.model}:generateContent?key={api_key}"
            headers = {"Content-Type": "application/json"}
            gen_cfg: dict[str, Any] = {
                "temperature": temperature,
                "maxOutputTokens": max_tokens,
            }
            if json_mode:
                gen_cfg["responseMimeType"] = "application/json"
            payload = {
                "systemInstruction": {"parts": [{"text": system_prompt}]},
                "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                "generationConfig": gen_cfg,
            }
            data = self._http_post_json(url, headers, payload)
            cands = data.get("candidates", [])
            if not cands:
                raise RuntimeError(f"Empty Gemini response: {data}")
            parts = cands[0].get("content", {}).get("parts", [])
            return "".join(p.get("text", "") for p in parts)

        if self.provider == "ollama":
            base = (self.base_url or "http://localhost:11434").rstrip("/")
            url = f"{base}/api/chat"
            headers = {"Content-Type": "application/json"}
            payload = {
                "model": self.model,
                "stream": False,
                "options": {"temperature": temperature, "num_predict": max_tokens},
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            }
            if json_mode:
                payload["format"] = "json"
            data = self._http_post_json(url, headers, payload)
            return data["message"]["content"]

        raise RuntimeError(
            f"Unsupported provider '{self.provider}'. "
            "Use one of: openai, anthropic, gemini, ollama, mock."
        )

    def _mock_complete(
        self, system_prompt: str, user_prompt: str, json_mode: bool
    ) -> str:
        if json_mode and '"winner"' in system_prompt:
            return json.dumps(
                {
                    "winner": "A",
                    "scores": {
                        "A": {
                            "domain_rigor": 4,
                            "anti_slop": 4,
                            "actionability": 4,
                            "rubric_adherence": 4,
                        },
                        "B": {
                            "domain_rigor": 3,
                            "anti_slop": 3,
                            "actionability": 3,
                            "rubric_adherence": 2,
                        },
                    },
                    "criteria_met": {"A": [True], "B": [False]},
                    "rationale": "Mock judge response for offline pipeline smoke testing.",
                }
            )
        if json_mode and '"skill"' in system_prompt:
            return json.dumps(
                {"skill": "none", "confidence": 0.5, "reason": "Mock router output."}
            )
        # Differentiate baseline vs treatment slightly for offline smoke tests
        if "ACTIVE SKILL PLAYBOOK" in system_prompt:
            excerpt = system_prompt[:1200]
            return (
                "[MOCK TREATMENT RESPONSE]\n"
                "Applied loaded skill playbook and rubric.\n"
                f"Context snippet: {excerpt[:300]}"
            )
        return "[MOCK BASELINE RESPONSE]\nGeneric engineering advice without loaded skill."


def extract_json_object(raw_text: str) -> dict[str, Any]:
    text = raw_text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, re.DOTALL)
        if not m:
            raise
        return json.loads(m.group(0))


# =============================================================================
# Subcommand 1: Description Collisions Diagnostic
# =============================================================================


def cmd_collisions(args: argparse.Namespace) -> int:
    catalog = load_skill_catalog()
    index = build_catalog_index(catalog)
    pairs = index.pairwise_collisions()

    print(
        f"Computed pairwise TF-IDF cosine similarity across {len(catalog)} skill descriptions "
        f"({len(pairs)} pairs).\n"
    )
    print(f"Top {args.top} most similar skill description pairs (flag threshold >= {args.threshold:.2f}):")
    flagged = 0
    for sim, a, b in pairs[: args.top]:
        flag = " [HIGH OVERLAP]" if sim >= args.threshold else ""
        if sim >= args.threshold:
            flagged += 1
        print(f"  {sim:0.3f}  {a:<34} <->  {b}{flag}")

    if args.fail_on_high and flagged > 0:
        print(f"\nFAILED: {flagged} pair(s) exceeded similarity threshold {args.threshold:.2f}.")
        return 1
    return 0


# =============================================================================
# Subcommand 2: Trigger / Routing Evaluation
# =============================================================================


def build_router_system_prompt(catalog: dict[str, SkillMeta]) -> str:
    lines = [
        "You are an Agent Skill router evaluating which single skill (if any) should be activated for a user's request.",
        "Below is the complete catalog of available skills (name + description ONLY).",
        "Rules:",
        "- Pick the SINGLE sharpest matching skill name from the catalog below.",
        '- If the user request is general coding/debugging/unrelated and does NOT fit any skill, return "none".',
        '- Respond ONLY with valid JSON: {"skill": "<exact-skill-name-or-none>", "confidence": 0.0, "reason": "<one sentence>"}',
        "",
        "Available Skills:",
    ]
    for name, meta in catalog.items():
        lines.append(f"- {name}: {meta.description}")
    return "\n".join(lines)


def cmd_trigger(args: argparse.Namespace) -> int:
    catalog = load_skill_catalog()
    data = yaml.safe_load((EVALS_DIR / "trigger_cases.yaml").read_text(encoding="utf-8"))
    cases: list[dict[str, Any]] = data["cases"]

    if args.category:
        cases = [c for c in cases if c.get("category") == args.category]
    if args.skill:
        wanted = set(args.skill)
        cases = [c for c in cases if c["expected"] in wanted]
    if args.limit:
        cases = cases[: args.limit]

    if not cases:
        print("No trigger cases matched the given filters.")
        return 1

    results: list[dict[str, Any]] = []

    if args.mode == "lexical":
        index = build_catalog_index(catalog)
        for c in cases:
            ranked = index.score_query(c["prompt"])
            top_name, top_score = ranked[0]
            predicted = top_name if top_score >= args.none_threshold else "none"
            top3 = [n for n, s in ranked[:3] if s >= args.none_threshold] or ["none"]
            results.append(
                {
                    "id": c["id"],
                    "category": c["category"],
                    "expected": c["expected"],
                    "acceptable": c.get("acceptable", []),
                    "predicted": predicted,
                    "top_score": round(top_score, 4),
                    "top3": [(n, round(s, 4)) for n, s in ranked[:3]],
                    "top3_names": top3,
                    "prompt": c["prompt"],
                }
            )
    else:
        if not args.provider or not args.model:
            print(
                "Error: --mode llm requires --provider and --model.",
                file=sys.stderr,
            )
            return 2
        client = LLMClient(args.provider, args.model, base_url=args.base_url)
        sys_prompt = build_router_system_prompt(catalog)

        def eval_one(c: dict[str, Any]) -> dict[str, Any]:
            raw = client.complete(
                sys_prompt,
                c["prompt"],
                temperature=0.0,
                max_tokens=256,
                json_mode=True,
            )
            parsed = extract_json_object(raw)
            pred = str(parsed.get("skill", "none")).strip()
            if pred != "none" and pred not in catalog:
                pred = f"INVALID:{pred}"
            return {
                "id": c["id"],
                "category": c["category"],
                "expected": c["expected"],
                "acceptable": c.get("acceptable", []),
                "predicted": pred,
                "confidence": parsed.get("confidence"),
                "reason": parsed.get("reason", ""),
                "top3_names": [pred],
                "prompt": c["prompt"],
            }

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
            results = list(pool.map(eval_one, cases))

    # Score results
    pos_bound = [r for r in results if r["expected"] != "none"]
    negatives = [r for r in results if r["expected"] == "none"]

    exact_hits = sum(1 for r in results if r["predicted"] == r["expected"])
    acceptable_hits = sum(
        1
        for r in results
        if r["predicted"] == r["expected"] or r["predicted"] in r["acceptable"]
    )
    pb_exact = sum(1 for r in pos_bound if r["predicted"] == r["expected"])
    pb_accept = sum(
        1
        for r in pos_bound
        if r["predicted"] == r["expected"] or r["predicted"] in r["acceptable"]
    )
    pb_top3 = sum(
        1
        for r in pos_bound
        if r["expected"] in r["top3_names"]
        or any(a in r["top3_names"] for a in r["acceptable"])
    )
    neg_true_neg = sum(1 for r in negatives if r["predicted"] == "none")

    total = len(results)
    overall_acc = acceptable_hits / total
    exact_acc = exact_hits / total

    print(f"Trigger Routing Eval ({args.mode} mode) — {total} cases")
    print("=" * 68)
    print(f"  Overall Exact Accuracy:       {exact_hits:3d}/{total:<3d} ({exact_acc * 100:5.1f}%)")
    print(f"  Overall Acceptable Accuracy:  {acceptable_hits:3d}/{total:<3d} ({overall_acc * 100:5.1f}%)")
    if pos_bound:
        print(
            f"  Skill Cases Exact / Accept:   {pb_exact:3d}/{len(pos_bound):<3d} "
            f"({pb_exact / len(pos_bound) * 100:5.1f}%) | "
            f"{pb_accept:3d}/{len(pos_bound):<3d} ({pb_accept / len(pos_bound) * 100:5.1f}%)"
        )
        if args.mode == "lexical":
            print(
                f"  Skill Cases Top-3 Recall:     {pb_top3:3d}/{len(pos_bound):<3d} "
                f"({pb_top3 / len(pos_bound) * 100:5.1f}%)"
            )
    if negatives:
        fp = len(negatives) - neg_true_neg
        print(
            f"  Negative Specificity (none):  {neg_true_neg:3d}/{len(negatives):<3d} "
            f"({neg_true_neg / len(negatives) * 100:5.1f}%) | False Positives: {fp}"
        )

    misses = [
        r
        for r in results
        if r["predicted"] != r["expected"] and r["predicted"] not in r["acceptable"]
    ]
    if misses:
        print(f"\nMisses ({len(misses)}):")
        confusion: Counter[tuple[str, str]] = Counter()
        for r in misses:
            confusion[(r["expected"], r["predicted"])] += 1
            extra = (
                f" top3={r['top3']}"
                if "top3" in r
                else f" reason={r.get('reason', '')[:80]}"
            )
            print(
                f"  [{r['category']:<8}] {r['id']:<20} expected={r['expected']:<30} "
                f"got={r['predicted']:<30}{extra}"
            )
        print("\nTop Confusion Pairs (expected -> predicted):")
        for (exp, pred), cnt in confusion.most_common(10):
            print(f"  {cnt}x  {exp} -> {pred}")
    else:
        print("\nZero misses!")

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(
                {
                    "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
                    "mode": args.mode,
                    "provider": args.provider,
                    "model": args.model,
                    "summary": {
                        "total": total,
                        "exact_accuracy": round(exact_acc, 4),
                        "acceptable_accuracy": round(overall_acc, 4),
                        "negative_specificity": (
                            round(neg_true_neg / len(negatives), 4)
                            if negatives
                            else None
                        ),
                    },
                    "results": results,
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        print(f"\nSaved detailed report to {out_path}")

    if args.fail_under is not None and overall_acc < args.fail_under:
        print(
            f"\nFAILED: Acceptable accuracy {overall_acc:.3f} < threshold {args.fail_under:.3f}."
        )
        return 1
    return 0


# =============================================================================
# Subcommand 3: Quality & A/B Effectiveness Evaluation
# =============================================================================


def evaluate_deterministic_checks(
    text: str, checks: dict[str, Any]
) -> dict[str, Any]:
    groups = checks.get("must_match_groups", [])
    group_results: list[dict[str, Any]] = []
    for grp in groups:
        patterns = grp.get("patterns", [])
        mode = grp.get("mode", "any")
        min_hits = grp.get("min_hits", len(patterns) if mode == "all" else 1)
        matched = [p for p in patterns if re.search(p, text, re.IGNORECASE)]
        passed = len(matched) >= min_hits
        group_results.append(
            {
                "name": grp["name"],
                "passed": passed,
                "matched_count": len(matched),
                "required": min_hits,
            }
        )

    forbidden_hits: list[str] = []
    for pat in checks.get("must_not_match", []):
        if re.search(pat, text, re.IGNORECASE):
            forbidden_hits.append(pat)

    words = len(text.split())
    min_words = checks.get("min_words")
    max_words = checks.get("max_words")
    length_ok = True
    if min_words is not None and words < min_words:
        length_ok = False
    if max_words is not None and words > max_words:
        length_ok = False

    passed_groups = sum(1 for g in group_results if g["passed"])
    total_groups = len(group_results)
    score = (passed_groups / total_groups) if total_groups else 1.0
    if forbidden_hits or not length_ok:
        score = max(0.0, score - 0.25)

    return {
        "score": round(score, 4),
        "passed_groups": passed_groups,
        "total_groups": total_groups,
        "groups": group_results,
        "forbidden_hits": forbidden_hits,
        "word_count": words,
        "length_ok": length_ok,
    }


def build_treatment_system_prompt(skill_meta: SkillMeta, ref_paths: list[str]) -> str:
    sections = [
        "You are an expert software engineering advisor operating strictly according to the ACTIVE SKILL PLAYBOOK below.",
        "Be concise, opinionated, concrete, and anti-slop. Never invent facts not in the user's prompt.",
        "",
        f"=== ACTIVE SKILL PLAYBOOK: {skill_meta.name} (SKILL.md) ===",
        skill_meta.body,
    ]
    for rel in ref_paths:
        ref_file = skill_meta.skill_dir / rel
        if ref_file.is_file():
            sections.append(f"\n=== REFERENCE: {rel} ===")
            sections.append(ref_file.read_text(encoding="utf-8").strip())
    return "\n".join(sections)


BASELINE_SYSTEM_PROMPT = (
    "You are a senior software engineering advisor. "
    "Answer the user's request clearly, concisely, and practically."
)


def build_judge_prompts(
    case: dict[str, Any],
    rubric_text: str,
    response_a: str,
    response_b: str,
) -> tuple[str, str]:
    criteria_lines = "\n".join(
        f"{i + 1}. {c}" for i, c in enumerate(case.get("judge_criteria", []))
    )
    sys_prompt = (
        "You are an impartial, strict software-engineering evaluator conducting a blind "
        "side-by-side (Arena) comparison between Response A and Response B.\n"
        "Grade BOTH responses strictly against the Skill Rubric and Case Criteria below.\n"
        "Penalize AI slop, filler, polite hedging, missing trade-offs, and hallucinated facts.\n"
        "Respond ONLY with valid JSON matching this schema:\n"
        '{\n'
        '  "winner": "A" | "B" | "tie",\n'
        '  "scores": {\n'
        '    "A": {"domain_rigor": 1-5, "anti_slop": 1-5, "actionability": 1-5, "rubric_adherence": 1-5},\n'
        '    "B": {"domain_rigor": 1-5, "anti_slop": 1-5, "actionability": 1-5, "rubric_adherence": 1-5}\n'
        '  },\n'
        '  "criteria_met": {"A": [true/false...], "B": [true/false...]},\n'
        '  "rationale": "<2 concise sentences explaining why the winner beat the other>"\n'
        '}'
    )
    user_prompt = (
        f"## User Prompt\n{case['prompt']}\n\n"
        f"## Case-Specific Grading Criteria\n{criteria_lines}\n\n"
        f"## Official Skill Rubric (references/rubric.md)\n{rubric_text}\n\n"
        f"## Response A\n{response_a}\n\n"
        f"## Response B\n{response_b}\n"
    )
    return sys_prompt, user_prompt


def deterministic_swap(case_id: str) -> bool:
    """Deterministically randomize A/B order per case to mitigate judge position bias."""
    digest = hashlib.sha256(case_id.encode("utf-8")).digest()
    return (digest[0] % 2) == 1


def summarize_quality_results(results: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(results)
    base_det = sum(r["baseline_deterministic"]["score"] for r in results) / n
    treat_det = sum(r["treatment_deterministic"]["score"] for r in results) / n
    lift = treat_det - base_det

    judged = [r for r in results if r.get("judge")]
    judge_summary: dict[str, Any] | None = None
    if judged:
        wins = sum(1 for r in judged if r["judge"]["unblinded_winner"] == "treatment")
        ties = sum(1 for r in judged if r["judge"]["unblinded_winner"] == "tie")
        losses = sum(1 for r in judged if r["judge"]["unblinded_winner"] == "baseline")
        dims = ("domain_rigor", "anti_slop", "actionability", "rubric_adherence")
        dim_deltas: dict[str, float] = {}
        for d in dims:
            t_avg = sum(r["judge"]["treatment_scores"].get(d, 0) for r in judged) / len(judged)
            b_avg = sum(r["judge"]["baseline_scores"].get(d, 0) for r in judged) / len(judged)
            dim_deltas[d] = round(t_avg - b_avg, 2)
        judge_summary = {
            "judged_cases": len(judged),
            "treatment_wins": wins,
            "ties": ties,
            "baseline_wins": losses,
            "treatment_win_rate": round(wins / len(judged), 4),
            "mean_score_delta": dim_deltas,
        }

    return {
        "cases": n,
        "baseline_deterministic_avg": round(base_det, 4),
        "treatment_deterministic_avg": round(treat_det, 4),
        "deterministic_lift": round(lift, 4),
        "judge": judge_summary,
    }


def print_quality_summary(results: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    print(f"\nQuality A/B Eval Summary ({summary['cases']} cases)")
    print("=" * 78)
    print(
        f"  Stage 1 Deterministic Verifier — "
        f"Baseline: {summary['baseline_deterministic_avg'] * 100:5.1f}% | "
        f"Treatment: {summary['treatment_deterministic_avg'] * 100:5.1f}% | "
        f"Lift: {summary['deterministic_lift'] * 100:+5.1f} pp"
    )
    if summary.get("judge"):
        j = summary["judge"]
        print(
            f"  Stage 2 Blind Arena Judge      — "
            f"Treatment Wins: {j['treatment_wins']}/{j['judged_cases']} "
            f"({j['treatment_win_rate'] * 100:5.1f}%) | "
            f"Ties: {j['ties']} | Baseline Wins: {j['baseline_wins']}"
        )
        deltas = ", ".join(f"{k}: {v:+.2f}" for k, v in j["mean_score_delta"].items())
        print(f"  Mean Score Delta (1-5 scale)   — {deltas}")

    print("\nPer-Skill Breakdown:")
    for r in results:
        b = r["baseline_deterministic"]
        t = r["treatment_deterministic"]
        j_str = ""
        if r.get("judge"):
            j_str = f" | judge={r['judge']['unblinded_winner']:<9}"
        print(
            f"  {r['skill']:<33} det: base {b['passed_groups']}/{b['total_groups']} "
            f"({b['score'] * 100:4.0f}%) -> skill {t['passed_groups']}/{t['total_groups']} "
            f"({t['score'] * 100:4.0f}%){j_str}"
        )


def cmd_quality(args: argparse.Namespace) -> int:
    catalog = load_skill_catalog()
    data = yaml.safe_load((EVALS_DIR / "quality_cases.yaml").read_text(encoding="utf-8"))
    cases: list[dict[str, Any]] = data["cases"]

    if args.skill:
        wanted = set(args.skill)
        cases = [c for c in cases if c["skill"] in wanted]
    if args.pillar:
        wanted_p = set(args.pillar)
        cases = [c for c in cases if c.get("pillar") in wanted_p]
    if args.limit:
        cases = cases[: args.limit]

    if not cases:
        print("No quality eval cases matched the given filters.")
        return 1

    if args.dry_run:
        total_est_tokens = 0
        print(f"Dry-run inspection of {len(cases)} quality eval case(s):\n")
        for c in cases:
            meta = catalog[c["skill"]]
            treat_sys = build_treatment_system_prompt(meta, c.get("references", []))
            est_tokens = (len(treat_sys) + len(c["prompt"])) // 4
            total_est_tokens += est_tokens
            n_groups = len(c.get("deterministic_checks", {}).get("must_match_groups", []))
            n_crit = len(c.get("judge_criteria", []))
            print(
                f"  {c['id']:<38} refs={len(c.get('references', []))} "
                f"det_groups={n_groups} judge_criteria={n_crit} ~{est_tokens} input tok"
            )
        print(
            f"\nDry-run OK: {len(cases)} case(s) wired cleanly (~{total_est_tokens:,} total treatment input tokens)."
        )
        return 0

    if not args.provider or not args.model:
        print(
            "Error: quality eval requires --provider and --model (or pass --dry-run).",
            file=sys.stderr,
        )
        return 2

    sys_client = LLMClient(args.provider, args.model, base_url=args.base_url)
    judge_client: LLMClient | None = None
    if args.judge_provider and args.judge_model:
        if (
            args.judge_provider.lower() == args.provider.lower()
            and args.judge_model == args.model
            and args.provider.lower() != "mock"
        ):
            print(
                "[WARN] Judge uses the same provider & model as the system under test. "
                "Per Pattern 24 (multi-agent-reliability), prefer a distinct model family for the Judge.\n",
                file=sys.stderr,
            )
        judge_client = LLMClient(
            args.judge_provider, args.judge_model, base_url=args.judge_base_url
        )

    def run_case(c: dict[str, Any]) -> dict[str, Any]:
        meta = catalog[c["skill"]]
        treat_sys = build_treatment_system_prompt(meta, c.get("references", []))
        t0 = time.monotonic()
        base_out = sys_client.complete(
            BASELINE_SYSTEM_PROMPT,
            c["prompt"],
            temperature=args.temperature,
            max_tokens=args.max_tokens,
        )
        treat_out = sys_client.complete(
            treat_sys,
            c["prompt"],
            temperature=args.temperature,
            max_tokens=args.max_tokens,
        )
        elapsed = round(time.monotonic() - t0, 2)

        base_det = evaluate_deterministic_checks(base_out, c.get("deterministic_checks", {}))
        treat_det = evaluate_deterministic_checks(treat_out, c.get("deterministic_checks", {}))

        judge_out: dict[str, Any] | None = None
        if judge_client is not None:
            rubric_file = meta.skill_dir / "references" / "rubric.md"
            rubric_text = rubric_file.read_text(encoding="utf-8") if rubric_file.is_file() else ""
            swapped = deterministic_swap(c["id"])
            resp_a, resp_b = (treat_out, base_out) if not swapped else (base_out, treat_out)
            j_sys, j_user = build_judge_prompts(c, rubric_text, resp_a, resp_b)
            j_raw = judge_client.complete(
                j_sys, j_user, temperature=0.0, max_tokens=768, json_mode=True
            )
            parsed = extract_json_object(j_raw)
            raw_win = str(parsed.get("winner", "tie")).strip().upper()
            if raw_win == "A":
                unblinded = "treatment" if not swapped else "baseline"
            elif raw_win == "B":
                unblinded = "baseline" if not swapped else "treatment"
            else:
                unblinded = "tie"
            scores = parsed.get("scores", {})
            t_scores = scores.get("A" if not swapped else "B", {})
            b_scores = scores.get("B" if not swapped else "A", {})
            judge_out = {
                "swapped_ab": swapped,
                "unblinded_winner": unblinded,
                "treatment_scores": t_scores,
                "baseline_scores": b_scores,
                "criteria_met": parsed.get("criteria_met", {}),
                "rationale": parsed.get("rationale", ""),
            }

        return {
            "id": c["id"],
            "skill": c["skill"],
            "pillar": c.get("pillar"),
            "title": c.get("title"),
            "elapsed_sec": elapsed,
            "prompt": c["prompt"],
            "baseline_output": base_out,
            "treatment_output": treat_out,
            "baseline_deterministic": base_det,
            "treatment_deterministic": treat_det,
            "judge": judge_out,
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        results = list(pool.map(run_case, cases))

    summary = summarize_quality_results(results)
    print_quality_summary(results, summary)

    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_path = (
        Path(args.output)
        if args.output
        else EVALS_DIR / "results" / f"{ts}-quality.json"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(
            {
                "timestamp": dt.datetime.now(dt.timezone.utc).isoformat(),
                "system": {"provider": args.provider, "model": args.model},
                "judge": (
                    {"provider": args.judge_provider, "model": args.judge_model}
                    if judge_client
                    else None
                ),
                "summary": summary,
                "results": results,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"\nSaved full transcripts & scorecard to {out_path}")

    if args.fail_under is not None and summary["treatment_deterministic_avg"] < args.fail_under:
        print(
            f"\nFAILED: Treatment deterministic score {summary['treatment_deterministic_avg']:.3f} "
            f"< threshold {args.fail_under:.3f}."
        )
        return 1
    return 0


# =============================================================================
# Subcommand 4: Re-grade Saved Transcripts Offline
# =============================================================================


def cmd_grade_saved(args: argparse.Namespace) -> int:
    saved_path = Path(args.results_file)
    saved = json.loads(saved_path.read_text(encoding="utf-8"))
    cases_by_id = {
        c["id"]: c
        for c in yaml.safe_load(
            (EVALS_DIR / "quality_cases.yaml").read_text(encoding="utf-8")
        )["cases"]
    }

    updated_results: list[dict[str, Any]] = []
    for r in saved["results"]:
        c = cases_by_id.get(r["id"])
        if not c:
            continue
        r["baseline_deterministic"] = evaluate_deterministic_checks(
            r["baseline_output"], c.get("deterministic_checks", {})
        )
        r["treatment_deterministic"] = evaluate_deterministic_checks(
            r["treatment_output"], c.get("deterministic_checks", {})
        )
        updated_results.append(r)

    summary = summarize_quality_results(updated_results)
    print_quality_summary(updated_results, summary)
    return 0


# =============================================================================
# CLI Entrypoint
# =============================================================================


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Trigger-routing and output-quality evaluation harness for wisdom skills."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # collisions
    p_col = sub.add_parser(
        "collisions",
        help="Detect high lexical overlap across all SKILL.md frontmatter descriptions.",
    )
    p_col.add_argument("--top", type=int, default=15)
    p_col.add_argument("--threshold", type=float, default=0.25)
    p_col.add_argument("--fail-on-high", action="store_true")
    p_col.set_defaults(func=cmd_collisions)

    # trigger
    p_trig = sub.add_parser(
        "trigger",
        help="Run skill trigger/routing evals (offline lexical or live LLM router).",
    )
    p_trig.add_argument("--mode", choices=["lexical", "llm"], default="lexical")
    p_trig.add_argument("--provider", help="LLM provider: openai, anthropic, gemini, ollama, mock")
    p_trig.add_argument("--model", help="LLM model identifier for --mode llm")
    p_trig.add_argument("--base-url", help="Optional OpenAI-compatible or custom base URL")
    p_trig.add_argument("--category", choices=["positive", "boundary", "negative"])
    p_trig.add_argument("--skill", action="append", help="Filter to specific expected skill(s)")
    p_trig.add_argument("--limit", type=int)
    p_trig.add_argument("--concurrency", type=int, default=4)
    p_trig.add_argument("--none-threshold", type=float, default=0.04)
    p_trig.add_argument("--fail-under", type=float, help="Fail if acceptable accuracy < threshold (0.0-1.0)")
    p_trig.add_argument("--output", help="Save JSON report to this path")
    p_trig.set_defaults(func=cmd_trigger)

    # quality
    p_qual = sub.add_parser(
        "quality",
        help="Run A/B Baseline vs. Treatment effectiveness evals across skills.",
    )
    p_qual.add_argument("--dry-run", action="store_true", help="Validate wiring & estimate token cost without calling an LLM")
    p_qual.add_argument("--provider", help="System provider: openai, anthropic, gemini, ollama, mock")
    p_qual.add_argument("--model", help="System model identifier")
    p_qual.add_argument("--base-url", help="Optional base URL for system provider")
    p_qual.add_argument("--judge-provider", help="Optional cross-model judge provider")
    p_qual.add_argument("--judge-model", help="Optional cross-model judge model")
    p_qual.add_argument("--judge-base-url", help="Optional base URL for judge provider")
    p_qual.add_argument("--skill", action="append", help="Filter to specific skill(s)")
    p_qual.add_argument("--pillar", action="append", help="Filter to specific pillar(s)")
    p_qual.add_argument("--limit", type=int)
    p_qual.add_argument("--concurrency", type=int, default=3)
    p_qual.add_argument("--temperature", type=float, default=0.2)
    p_qual.add_argument("--max-tokens", type=int, default=2048)
    p_qual.add_argument("--fail-under", type=float, help="Fail if treatment deterministic score < threshold")
    p_qual.add_argument("--output", help="Path to write JSON results & transcripts")
    p_qual.set_defaults(func=cmd_quality)

    # grade-saved
    p_grade = sub.add_parser(
        "grade-saved",
        help="Re-run deterministic quality checks offline on a saved results JSON file.",
    )
    p_grade.add_argument("results_file", help="Path to saved quality eval JSON file")
    p_grade.set_defaults(func=cmd_grade_saved)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
