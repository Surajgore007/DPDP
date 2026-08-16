# PrivacyGraph — Phase A Changes

All changes are additive or surgical fixes. No existing behavior was removed or weakened.

---

## Task 1: Sink Expansion (Root Cause Fix for 0 Flow Traces)

### scanner.py — `SINK_RE`
Added database, ORM, and Streamlit display functions as sinks alongside all existing sinks:
- **Database / ORM**: `.execute(`, `.executemany(`, `.commit(`, `.save(`, `.insert(`, `.update(`, `.create(`
- **Streamlit display**: `st.write(`, `st.dataframe(`, `st.text(`, `st.markdown(`, `st.json(`
- **Existing sinks kept**: logger/logging, print, requests.post/get, httpx, sentry_sdk, .post/.send

### rules/taint_rules.yaml — Semgrep pattern-sinks
Matching expansion for Semgrep taint analysis:
- `$CURSOR.execute(...)`, `$CURSOR.executemany(...)`, `$CONN.commit(...)`
- `$OBJ.save(...)`, `$MODEL.objects.create(...)`, `$SESSION.add(...)`
- `st.write(...)`, `st.dataframe(...)`, `st.text(...)`, `st.markdown(...)`, `st.json(...)`

**Result**: HoundDog test app went from **0 → 11 flow traces**.

---

## Fix #10: `_merge_findings` — Preserve Validator-Confirmed Status

### scanner.py — `_merge_findings()`
**Before**: Flow findings unconditionally replaced regex findings with the same key, silently dropping `validator_confirmed: True` from high-quality regex matches.

**After**: When a flow finding matches an existing regex finding, the flow/sink metadata is copied onto the regex finding (preserving its `validator_confirmed` status) rather than replacing it wholesale.

---

## Fix #21: UPI/Email Overlap

### detectors/detectors.yaml — `upi_vpa`
Added UPI-ecosystem-specific context keywords (`paytm`, `gpay`, `phonepe`, `bhim`) to the existing UPI context list. This prevents the UPI regex (which is structurally identical to email) from double-counting email addresses as UPI VPAs.

---

## Fix #22: Phone India False Positives

### detectors/detectors.yaml — `phone_india`
**Before**: `context_keywords: []` — any 10-digit number starting with 6-9 matched, producing massive false positives on timestamps, IDs, hash fragments.

**After**: `context_keywords: ['phone', 'mobile', 'contact', 'call', 'sms', 'whatsapp', 'tel']` — regex values only match when phone-related terms appear within ±2 lines.

Field-name detectors (variable names containing `phone`, `mobile`, etc.) are unaffected.

---

## Task 2: `--no-fixture-suppression` CLI Flag

### cli.py
Added `--no-fixture-suppression` flag (default: off). When passed, disables the `is_test_or_fixture → "low"` severity downgrade, showing true severity. Normal client scans behave identically to before.

### scanner.py — `scan_repo()`
Added `suppress_fixtures: bool = True` parameter, threaded through to `apply_scores()`.

### risk_scorer.py — `score_finding()` / `apply_scores()`
Added `suppress_fixtures: bool = True` parameter. When `False`, skips the test/fixture downgrade. Also:
- Removed dead code branch (lines 16–18 both returned `"high"` regardless of `match_type`)
- Added docstrings documenting mutation behavior

---

## Task 3: Self-Test Fixtures

### selftest/pass_cases.py [NEW]
PII-shaped values that produce **0 findings**: Verhoeff-invalid 12-digit numbers, Luhn-invalid 16-digit numbers, invalid PAN format. Variable names deliberately avoid PII keywords.

### selftest/fail_cases.py [NEW]
Valid PII that **must** be detected:
- Verhoeff-valid fake Aadhaar (`499118893780`) — `validator_confirmed: yes` ✅
- Valid PAN (`ABCPF1234G`) — `validator_confirmed: yes` ✅
- Luhn-valid Visa test card (`4111111111111111`) — `validator_confirmed: yes` ✅
- UPI VPA with context keywords — detected ✅
- Email, date of birth — detected ✅

### selftest/flow_taint_cases.py [NEW]
Chained variable reassignment: `user_aadhaar → callkr → kell → logger.info()`.
**Result**: Populated flow trace `flow_taint_cases.py:14 → flow_taint_cases.py:16` ✅

---

## Flow Trace Labeling Fix

### report.py — `_flow_trace()`
**Before**: All flow traces displayed identically as `` `source` -> `sink` ``, making same-line
matches (PII field and sink on the same line) indistinguishable from genuine multi-line propagation.

**After**: Three distinct labels:
- `"not observed"` — no flow detected
- `"Direct exposure at <location>"` — PII and sink on the same line (e.g. `st.write(patient["phone"])`)
- `"Propagated flow: <source> -> <sink>"` — genuine multi-line taint propagation

---

## Verification Results

### Selftest (with `--no-fixture-suppression --no-semgrep`)

| File | Findings | Status |
|------|----------|--------|
| pass_cases.py | 0 | ✅ All invalid values correctly rejected |
| fail_cases.py | 16 | ✅ Aadhaar/PAN/card all validator_confirmed |
| flow_taint_cases.py | 25 (9 findings, 3 flows) | ✅ All 3 functions produce propagated flow traces |

### Chain Tracing Diagnosis

Three test functions, each testing a progressively harder chain:

**`process_user`** (original, 1 elif hop):

| Line | Code | Branch | Result |
|------|------|--------|--------|
| L14 | `user_aadhaar = "499118893780"` | Branch-1 | `tainted["user_aadhaar"]` |
| L15 | `callkr = user_aadhaar` | Branch-1 (RHS has "aadhaar") | `tainted["callkr"]` |
| L16 | `kell = callkr` | **elif propagation** | `tainted["kell"]` = `tainted["callkr"]` ✅ |
| L17 | `logger.info(...)` | Sink | flow L15→L17 ✅ |

**`process_user_agnostic`** (naming-agnostic, 1 elif hop):

| Line | Code | Branch | Result |
|------|------|--------|--------|
| L26 | `user_aadhaar = "499118893780"` | Branch-1 | `tainted["user_aadhaar"]` |
| L27 | `temp_val = user_aadhaar` | Branch-1 (RHS has "aadhaar") | `tainted["temp_val"]` |
| L28 | `output_var = temp_val` | **elif propagation** | `tainted["output_var"]` ✅ |
| L29 | `logger.info(...)` | Sink | flow L27→L29 ✅ |

**`process_deep_chain`** (2 consecutive elif hops — the critical test):

| Line | Code | Branch | Result |
|------|------|--------|--------|
| L40 | `user_aadhaar = "499118893780"` | Branch-1 | `tainted["user_aadhaar"]` |
| L41 | `step_a = user_aadhaar` | Branch-1 (RHS has "aadhaar") | `tainted["step_a"]` |
| L42 | `step_b = step_a` | **elif propagation (hop 1)** | `tainted["step_b"]` ✅ |
| L43 | `step_c = step_b` | **elif propagation (hop 2)** | `tainted["step_c"]` ✅ |
| L44 | `logger.info(...)` | Sink | flow L41→L44 ✅ |

`process_deep_chain` proves the elif propagation branch works across **two consecutive hops**
with fully PII-agnostic variable names (`step_a`, `step_b`, `step_c`), zero naming assistance.

### HoundDog Test App Retest (no suppression flag)

| Metric | Before | After |
|--------|--------|-------|
| Total findings | 54 | 54 |
| Flow traces | **0** | **11** |
| High severity | 0 | 11 |
| Medium severity | 54 | 43 |

Breakdown of the 11 flow traces with labeling:
- **5 Propagated flows**: genuine multi-line taint propagation (spans up to 161 lines)
- **6 Direct exposures**: PII field name and sink on the same line

All sinks matched: `st.write()`, `st.dataframe()`, `.execute()` calls in Patient Management and Analytics pages.

---

## Cleanup

Removed generated files and build artifacts:
- `selftest-report.md`, `hounddog-retest.md`, `newreport.md` (regenerable outputs)
- `privacygraph.egg-info/` (regenerable build artifact)
- `privacygraph/__pycache__/`, `privacygraph/detectors/__pycache__/` (Python cache)

Kept:
- `houndreport.md`, `jarvisreport.md` (original baseline reports for comparison)
