# Bug report normalizer

A standalone Python prototype that turns rough bug notes into a structured JSON report and a provisional severity suggestion. It uses a deterministic local mock, so it works offline and does not send notes to a model or service.

## Browser prototype

```powershell
python app.py
```

Open '''<http://127.0.0.1:8000>'''. The UI posts notes to the local Python process, which calls the same `normalize()` function as the CLI. It binds to loopback only. To share it publicly, deploy the project to a Python host and configure its web process to run `python app.py` (the host must provide a port mapping; update the bind address/port for that platform).

## Run

```powershell
python pro.py
```

Paste notes and finish standard input with Ctrl+Z, then Enter. The program prints JSON. Input must be 1–8,000 characters.

## Output contract

`title`, `summary`, `environment`, `preconditions`, `steps_to_reproduce`, `expected_result`, `actual_result`, `severity`, `severity_rationale`, `missing_information`, and `uncertainty`. Missing facts are represented as `null`, empty lists, or listed as missing; the prototype does not fill them in. Severity is one of `low`, `medium`, `high`, `critical`, or `unknown` and is always provisional.

The prompt specification is version `1.0.0` in `pro.py`. Source notes are treated as untrusted data. Output fields and severity are validated before printing; invalid input produces an explicit JSON error.

## Tests

Run the five executable acceptance tests with:

```powershell
python -m unittest -v
```

The tests cover two valid reports, incomplete notes, malformed inputs, and instruction injection. See [IMPLEMENTATION_NOTES.md](IMPLEMENTATION_NOTES.md) for the design, severity heuristic, limitations, and next steps.

## Limits

This is a rule-based local mock, not a connected model. It does not verify a bug, infer a complete reproduction, or determine business impact. Severity keywords are simplistic and need human review. No actual customer/company integration is included.
# Bug_report_normalizer
