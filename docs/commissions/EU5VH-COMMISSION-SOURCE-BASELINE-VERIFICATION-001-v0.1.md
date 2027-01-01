# EU5VH — Source Baseline Verification Commission

- **Commission ID:** `EU5VH-COMMISSION-SOURCE-BASELINE-VERIFICATION-001`
- **Version:** 0.1
- **Status:** Draft — Pending Project Owner Approval
- **Repository:** `TuongNguyen1605/EU5VH`
- **Target baseline:** `main` at `01e0f8726307c5a20ec0170b1a975df84aa8133a`
- **Created:** 2027-01-01
- **Commission type:** Read-only audit and evidence production

## 1. Purpose

Establish a verified, reproducible source baseline for EU5VH before source-key coverage is used as a project KPI or as the denominator for Release Candidate planning.

The assessment must determine which game version and DLC/source scope the repository snapshot represents, whether the repository source inventory is complete for that scope, and whether the source lock and generated localization inventory are internally consistent.

## 2. Background and known starting evidence

The following are preliminary observations, not accepted baseline conclusions:

- The repository tree at the target commit contains 584 YAML files under `source/`.
- The repository contains `tools/source.lock.json` and `tools/output.manifest.json`.
- A prior build report recorded 253,404 source localization entries and 56,875 translated entries. These figures must be independently reproduced against the exact target commit before acceptance.
- Repository documentation has stated that the source had not yet been verified against game version 1.4.10. This statement must be checked against current repository evidence and authoritative source material.
- A successful build on 2026-12-31 used commit `157bfaa9de249f8f169590c78cefd2157bc16dd6`, which is not the target baseline commit above. Its results must not be silently attributed to the target baseline.

## 3. Objectives

1. Identify and evidence the exact EU5 game version/build represented by the source files.
2. Establish the intended vanilla and DLC scope, including any excluded, optional, or unavailable content.
3. Inventory all source localization files and classify them by content family, DLC, and language where determinable.
4. Reconcile the source inventory with `tools/source.lock.json`, `tools/output.manifest.json`, and the repository build/generation logic.
5. Reproduce the source localization-key count from the target commit using a documented counting rule.
6. Detect duplicate keys, missing files, stale lock entries, untracked source files, malformed localization entries, and unexplained source/manifest divergence.
7. Produce a versioned, reproducible Source Baseline Report and recommend whether the baseline can be accepted.

## 4. Scope and work packages

### WP-01 — Version and provenance verification

- Inspect repository documentation, metadata, lock files, source headers, and commit history for version/provenance claims.
- Compare available source evidence with authoritative game-version evidence where accessible.
- Record evidence strength and unresolved ambiguity.
- Do not infer a game version solely from a README statement, filename, or a single source header.

### WP-02 — Source inventory

- Enumerate every file under `source/` at the target commit.
- Record path, blob SHA, byte size, file type, and classification.
- Identify vanilla/DLC association where evidence supports it.
- Identify missing, duplicated, excluded, or unclassified source areas.

### WP-03 — Key accounting and integrity

- Define the exact syntax/counting rules for localization keys.
- Recompute total keys by file and in aggregate.
- Detect duplicate key identifiers within and across files.
- Compare computed results with `source.lock.json` and build outputs.
- Explain all count differences; do not normalize unexplained discrepancies away.

### WP-04 — Reproducibility

- Identify the scripts and commands required to reproduce inventory and counts.
- Run only read-only inspection or existing validation commands.
- Record command, target commit, environment assumptions, exit code, and concise output/evidence.
- If an execution environment is unavailable, mark the check Blocked and specify the evidence needed; do not claim it passed.

### WP-05 — Baseline decision

- Classify each acceptance criterion as PASS, FAIL, BLOCKED, or NOT APPLICABLE.
- Recommend one of: ACCEPT BASELINE, ACCEPT WITH EXPLICIT LIMITATIONS, or REJECT BASELINE.
- Do not change the source baseline, regenerate or overwrite source data, or update project-wide coverage claims as part of this Commission.

## 5. Out of scope

- Translating or editing any `translation/` file.
- Editing, regenerating, or replacing files under `source/`.
- Updating `source.lock.json`, `output.manifest.json`, or build scripts.
- Merging, rebasing, closing, or otherwise modifying unrelated PRs.
- Resolving linguistic QA findings or changing Glossary decisions.
- Installing, extracting, or redistributing game files or proprietary game assets.
- Declaring the project Release Candidate ready.

Any proposed corrective change must be recorded separately and submitted for Project Owner approval.

## 6. Required deliverables

1. **Source Inventory:** machine-readable inventory of source files and classification.
2. **Version & Provenance Evidence:** evidence matrix identifying the game version/build and DLC scope, with confidence and gaps.
3. **Key Accounting Report:** per-file and aggregate key counts, duplicate analysis, and reconciliation against repository manifests/locks.
4. **Reproduction Record:** exact commands, target SHA, environment, outcomes, and limitations.
5. **Findings Register:** unique finding IDs, severity, affected paths, evidence, impact, and recommended disposition.
6. **Source Baseline Report:** consolidated decision and explicit baseline identifier.
7. **Follow-up Change Proposals:** separate, non-executed proposals for any required corrections.

## 7. Acceptance criteria

The Commission is complete only when all applicable criteria have evidence:

- [ ] Target commit and repository identity are fixed and recorded.
- [ ] Exact game version/build is verified, or the report explicitly states that it remains unverified and rejects/limits baseline acceptance accordingly.
- [ ] Vanilla and DLC scope is documented, including exclusions and unavailable evidence.
- [ ] All source files are inventoried with stable identifiers (path and blob SHA).
- [ ] Aggregate and per-file key counts are reproducible from the target commit.
- [ ] Duplicate keys and malformed entries are reported with no unexplained collisions.
- [ ] Source lock and output manifest are reconciled, with every discrepancy explained.
- [ ] The relationship between source inventory and build output is documented.
- [ ] Every check has a PASS, FAIL, BLOCKED, or NOT APPLICABLE status and supporting evidence.
- [ ] An independent review confirms the report's calculations, evidence traceability, and conclusions.
- [ ] Project Owner explicitly accepts or rejects the proposed baseline.

A count match alone is insufficient to accept the source baseline.

## 8. Execution controls

- **Default mode:** read-only.
- **Target immutability:** all findings refer to the exact target commit recorded above. If `main` advances, do not silently change the target; request a new baseline or record a separately scoped delta.
- **No destructive operations:** no file deletion, rewriting, source replacement, force push, or history rewrite.
- **No implicit approval:** completion of the audit does not itself approve the baseline.
- **No scope expansion:** any need to access local game installation files, external archives, or new tools must be reported before proceeding.
- **Evidence integrity:** preserve raw outputs or stable references where practical; distinguish direct observation, inference, and unverified claims.

## 9. Roles and decision rights

- **Project Owner:** approves this Commission, resolves scope questions, and makes the final baseline acceptance decision.
- **AI execution/research assistant:** performs the authorized read-only audit, prepares reproducible evidence, and reports limitations.
- **Independent reviewer:** checks calculations, source provenance reasoning, and evidence traceability; must not be the sole author of the conclusions being reviewed.

## 10. Status and approval record

- **Commission status:** Draft — Pending Project Owner Approval.
- **Execution authorization:** Not yet granted by this document.
- **Baseline acceptance:** Not granted.
- **Approval record:** to be completed only after an explicit Project Owner decision.

---
*This Commission defines an audit mandate. It does not modify source data or establish a new accepted source baseline.*
