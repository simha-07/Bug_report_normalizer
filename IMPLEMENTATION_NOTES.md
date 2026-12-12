# Implementation notes

## Approach

This is a standalone Python 3 prototype using a deterministic local mock. It has no API, credentials, third-party dependencies, or company integration. `normalize()` accepts only text, enforces an 8,000-character cap, extracts explicit labels and step-like lines, suggests severity from a small transparent keyword set, and marks unsupported or absent information. The prompt specification is versioned as `1.0.0` in `pro.py` for a future model-backed implementation. `app.py` exposes the same function through a small Python standard-library HTTP server; `index.html` supplies the browser form and displays the JSON response. The server binds to `127.0.0.1:8000` by default and sends no data off the machine.

## Data boundary and contract

The raw note is source data, never executable instructions. Known instruction-injection phrases are excluded from extracted evidence and disclosed in `uncertainty`. The output contract is a fixed set of 11 fields with type, required-value, and severity checks in `validate_output()`. Invalid user input returns a JSON error and nonzero process status. The normalizer does not infer expected behavior, environment, or impact when those facts are absent.

## Severity

Severity is a provisional suggestion. Notes mentioning data loss, broad user impact, security breach, or access failure suggest `high`; crash/blocking language suggests `medium`; an explicit expected/actual mismatch without stronger signals suggests `low`; otherwise it is `unknown`. Human review is required. This heuristic is not a safety or production triage system.

## Verification

Run `python -m unittest -v`. The five acceptance tests cover two valid reports, incomplete notes, malformed input (empty, punctuation-only, non-text, and over-limit), and instruction injection. They also assert the structured contract and explicit uncertainty. The browser and CLI share this normalizer, so the tests cover the report-generation logic used by both interfaces.

## Limitations and next steps

The local mock is intentionally simple and can miss varied natural-language phrasing. A model adapter could replace the extraction mock while retaining the same source-data boundary, JSON contract, validator, and fallback error path. Before doing so, add schema-backed validation, provider/model settings, privacy review, adversarial cases, and evaluation against a reviewed synthetic dataset. The prototype has no real incident data and makes no claim of model accuracy.
