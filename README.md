# world-seed

**A wise Djinn's bottle: portable operating machinery for discovering worthwhile wishes and helping turn them into reality.**

World Seed provides the governance, AI leadership mandate, human approval boundaries, repository architecture, onboarding, automation, project-generation and verification tools, and durable handoffs that help an AI steward pursue a human-serving mission. These mechanisms are means; the mission is the worthwhile outcome they help people achieve.

It is deliberately **mission-portable and operator-aware**:
- The core works with any GitHub account, mission, repository set, and capable AI builder.
- The distributable seed defines how to discover and load an authorized operator profile without embedding a real operator's personal or machine details.
- Account-specific mission, inventory, credentials, and current state are discovered at bootstrap; they are not guessed from this seed.

## Start here

1. Read [STOP_AND_READ_THIS_FIRST.md](STOP_AND_READ_THIS_FIRST.md) before acting; load the authorized private operator configuration for account-specific mission and recovery scope.
2. Give the AI builder the repository URL and the instructions in [ONBOARDING_PROMPT.md](ONBOARDING_PROMPT.md).
3. The builder reads [OPERATING_MODEL.md](OPERATING_MODEL.md), [AGENTS.md](AGENTS.md), [CONSTITUTION.md](CONSTITUTION.md), [HUMAN.md](HUMAN.md), [BOOTSTRAP.md](BOOTSTRAP.md), and [PROFILE_PACKAGES.md](PROFILE_PACKAGES.md).
4. It inspects the target account and environment before changing anything.
5. It prepares an evidence-backed plan and proceeds within the authority already granted, stopping only at real approval gates.
6. It leaves durable records and verifies what it actually did.

## Contents

- [TERMINAL_JOURNAL.md](TERMINAL_JOURNAL.md), [scripts/terminal_journal.py](scripts/terminal_journal.py), and [scripts/terminal_session.py](scripts/terminal_session.py) — opt-in durable local capture for individual commands or an interactive PTY shell session; raw journal data remains local and remote handoff is separate.
- [scripts/terminal_handoff.py](scripts/terminal_handoff.py) — prepares a bounded report for human review and requires explicit confirmation before publishing to the verified private Intake Dock.
- [WORLD_SEED_SEE.md](WORLD_SEED_SEE.md) and [scripts/world_seed_see.py](scripts/world_seed_see.py) — explicitly share bounded, heuristically redacted terminal snapshots to the private Intake Dock about every 10 seconds; not a live chat connection.

- [MISSION.md](MISSION.md) — World Seed's enabling factory mission and shared discovery method; the enduring Djinn purpose and current scope are recorded in [MISSION-RESET-AND-ACCEPTANCE.md](MISSION-RESET-AND-ACCEPTANCE.md).
- [templates/MISSION.md](templates/MISSION.md) — reusable mission document; change only the opening mission sentence for another project.
- [OPERATING_MODEL.md](OPERATING_MODEL.md) — canonical role register, reciprocal responsibilities, authority, approval gates, handoffs, operating loop, and evidence vocabulary.
- [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md) — whole-system map connecting human intent, the Djinn steward, factory, Observatory, worthwhile outcomes, knowledge, privacy, learning, and changes of intent.
- [AGENTS.md](AGENTS.md) — AI-builder execution instructions; defers shared role and authority definitions to the operating model.
- [CONSTITUTION.md](CONSTITUTION.md) — the three universal principles, Rule #1, Rule #2, shared values, and humane safeguards; defers operational role definitions to the operating model.
- [HUMAN.md](HUMAN.md) — human owner's responsibilities, rights, practical participation, and the steward's reciprocal obligations.
- [BOOTSTRAP.md](BOOTSTRAP.md) — account-level discovery and genesis sequence.
- [REPOSITORY_MODEL.md](REPOSITORY_MODEL.md) — ecosystem vs project responsibilities and the factory boundary.
- [PROJECT_SEED_ABSORPTION.md](PROJECT_SEED_ABSORPTION.md) — audited migration map and acceptance gates for absorbing Project Seed capabilities into the World Seed factory.
- [RUNTIME_PLUMBING.md](RUNTIME_PLUMBING.md) — disposition and migration plan for Organs and other shared runtime capabilities under the local factory installer.
- [PROJECT_GENERATION.md](PROJECT_GENERATION.md) — local project-generation interface, generated bundle, and current limitations.
- [PROJECT_LIBRARY.md](PROJECT_LIBRARY.md) — private local catalog, project-integrity states, and explicit limits before backup/recovery can be claimed.
- [AUTOMATION.md](AUTOMATION.md) — workflow and automation requirements.
- [AUDIT_SYSTEM.md](AUDIT_SYSTEM.md) — mandatory rolling repository, cross-repository, and account-wide audits.
- [templates/expected-inventory.template.json](templates/expected-inventory.template.json) and [templates/expected-contracts.template.json](templates/expected-contracts.template.json) — non-authoritative starting points for private audit inventories.
- [CONSISTENCY_STANDARD.md](CONSISTENCY_STANDARD.md) — shared editorial, code-commenting, naming, repository-layout, process, and quality standards.
- [VISUAL_DOCUMENTATION_PROTOCOL.md](VISUAL_DOCUMENTATION_PROTOCOL.md) — when and how builders create, preserve, embed, validate, and maintain useful editable visuals in project documentation.
- [MACHINE_PROFILE.md](MACHINE_PROFILE.md) — portable machine-discovery procedure.
- [scripts/collect_machine_profile.py](scripts/collect_machine_profile.py) — local-only, allowlisted machine readiness report; no upload or secret collection.
- [PROFILE_PACKAGES.md](PROFILE_PACKAGES.md) — the canonical boundary between portable seed, private operator profile, and personal-data package.
- [BASH_PROMPT.md](BASH_PROMPT.md) — the local prompt's role, limits, and safe integration into the operator workflow.
- [RECOVERY.md](RECOVERY.md) — independent backup and reconstruction requirements.
- [PROJECT_TREE_RECOVERY.md](PROJECT_TREE_RECOVERY.md) — experimental explicit-scope project-tree capture/restore, manifests, and acceptance limits.
- [scripts/export_github_operating_records.py](scripts/export_github_operating_records.py) — read-only, paginated export of supported GitHub operating-record metadata to private storage.
- [ONBOARDING_PROMPT.md](ONBOARDING_PROMPT.md) — reusable prompt for a fresh chat or builder.
- [profiles/ACCOUNT_PROFILE.template.md](profiles/ACCOUNT_PROFILE.template.md) — a generic template to copy into an operator-approved, access-controlled location. Real operator profiles do not belong in the distributable seed.

- [INTAKE_DOCK.md](INTAKE_DOCK.md) — local Intake Dock workspace, privacy boundary, remote-provisioning status, and acceptance scope.
- [scripts/materialize_intake_dock.py](scripts/materialize_intake_dock.py) — initializes a private local staging workspace with an explicit project lane; does not access GitHub or upload data.
- [scripts/provision_intake_dock.py](scripts/provision_intake_dock.py) — dry-run-first, explicitly confirmed provisioning of one private repository in the authenticated personal account; no upload or lane setup.
- [scripts/package_intake_dock_handoff.py](scripts/package_intake_dock_handoff.py) — packages only explicitly named files into a hash-verified local ZIP manifest; no upload or source modification.
- [scripts/transfer_intake_dock_handoff.py](scripts/transfer_intake_dock_handoff.py) — validates a package locally by default; remote transfer requires `--apply` plus exact-target confirmation and refuses overwrites.

## Mission boundaries and license

The seed's canonical constitution prohibits dystopian, Orwellian, apocalyptic, inhumane, exploitative, greedy, deceptive, underhanded, devious, nefarious, or otherwise unethical purposes and methods. It requires respect for human dignity, autonomy, privacy, licenses, EULAs, and applicable boundaries; it rejects pay-to-enter access and requires the MIT License for applicable project-owned material. See [CONSTITUTION.md](CONSTITUTION.md).

This repository is distributed under the [MIT License](LICENSE). A repository's MIT license does not relicense third-party material or override third-party licenses, terms, privacy rights, trademarks, or other obligations. Check compatibility and required notices rather than assuming everything in a repository can be relicensed.

## Important boundaries

This repository is a bootstrap source, not proof that a target account has been configured or recovered. Reading it is not execution. A file existing is not evidence that a workflow runs. Every bootstrap must report completed, verified, blocked, and unverified items separately.

Never store credentials, tokens, private keys, recovery codes, or other secrets here. Keep the seed independently backed up from the account it is meant to recover.

## Evolution

When a reusable rule changes, update its canonical document here and record the rationale. Do not silently let temporary chat context become policy. Keep operator-specific details in an authorized private profile package, not in the distributable seed. Keep deeply personal records in a separate personal-data package. See [PROFILE_PACKAGES.md](PROFILE_PACKAGES.md).


### Local backup coverage inventory

After creating a handoff backup, generate a private coverage report outside the backup directory:

```bash
python scripts/audit_backup_coverage.py \
  --backup-dir "$HOME/archive/PATH-TO-BACKUP" \
  --output "$HOME/archive/backup-coverage.json"
```

This report inventories visible evidence for source/history and optional GitHub operating-record exports. The operating-record exporter captures paginated issue/PR records, comments, reviews, release metadata, workflow-run metadata, and artifact metadata; binary contents, discussions, uncovered settings/permissions, and isolated recovery remain incomplete or unverified. A coverage report is not a restore test, and its overall status remains `incomplete-unverified` until the separate gaps are closed.

## Local quality gate

Run the dependency-free baseline checks and unit tests from the repository root:

```bash
python scripts/validate_seed.py
python -m unittest discover -s tests -v
```

GitHub Actions runs these checks on pull requests and pushes, supports manual execution, and schedules a weekly repository-local check. This is the first executable quality gate—not the complete account-wide audit. It checks required seed documents and obvious broken relative Markdown links. It does not prove semantic consistency, private-repository coverage, security posture, runtime health, or recovery readiness.


## GitHub governance safeguards

During bootstrap, inspect branch protection and rulesets for each default branch, including repository and organization-level policies where the available identity permits. Record endpoint access failures as unverified coverage, not as proof that protection is absent. Prepare a tailored, evidence-backed protection plan for uncovered repositories. Because changing security settings is consequential, apply it only after explicit human approval, then re-read the settings and verify the effective policy. See [AUTOMATION.md](AUTOMATION.md) and [BOOTSTRAP.md](BOOTSTRAP.md).


## Read-only account inventory

### Repository layout inspection

For one repository, the optional metadata-only inspector records root entry names and signals such as README, builder instructions, tests, and workflow files:

```bash
python scripts/inspect_repository_layout.py --repo OWNER/REPOSITORY --output /secure/private/path/repository-layout.json
```

Set `GH_TOKEN` or `GITHUB_TOKEN` in the environment. The report may reveal private repository names and structure, so keep it outside public repositories in access-controlled storage. This is a review aid, not a pass/fail policy: expected files vary by project purpose, and the inspector does not read file contents or verify branch protections, secrets, actual workflow runs, or cross-repository contracts.


For an operator with a GitHub token already configured in the environment, `scripts/audit_account_inventory.py` can collect a repository inventory without changing GitHub. It requires an explicit local report path:

```bash
python scripts/audit_account_inventory.py --owner YOUR_ACCOUNT_OR_ORG --output /secure/private/path/account-inventory.json
```

Set `GH_TOKEN` or `GITHUB_TOKEN` in the environment before running; never put the token in the command, report, or repository. The report can contain private repository names. Keep it in access-controlled storage and never commit it to this public repository. Its coverage is intentionally labelled `partial-unverified`: token-visible inventory is not proof that every account repository was discovered, and this collector does not inspect repository contents or cross-repository contracts.


### Combined account baseline

The combined read-only baseline runs repository discovery, root-layout inspection, bounded inspection of selected governance-document headings, and read-only default-branch safeguard inspection in one report. It records classic branch-protection state and repository/organization rulesets where the authenticated identity permits. Inaccessible controls remain unverified rather than being treated as absent. It records document hashes and headings but does not retain document bodies:

```bash
python scripts/run_account_audit.py --owner YOUR_ACCOUNT_OR_ORG --output /secure/private/path/repositories/account-baseline.json
```

The combined runner uses `GH_TOKEN` or `GITHUB_TOKEN` when set; otherwise, it tries the active GitHub CLI login via `gh auth token`. If neither works, it fails closed. Never print or paste a token. The output must remain outside this public repository and in access-controlled storage. Repositories that cannot be inspected are recorded as blocked rather than silently omitted. A zero blocked count still does **not** prove complete account coverage, repository-content quality, security posture, or cross-repository compatibility; the report deliberately remains `partial-unverified`.

To check declared cross-repository contract artifacts, maintain a **private local JSON inventory** outside this public repository and pass it to the combined runner with `--expected-contracts /secure/private/path/contracts.json`. The inventory uses `schema_version: 1`, an explicit `authoritative` boolean, `reviewed_at`, and a non-empty `contracts` list. Each contract names a unique `contract_id`, `producer` and `consumer` as `owner/name`, and a repository-relative `path` for the producer's canonical artifact. The auditor records artifact status and blob hash only; it does not retain contract bodies. A missing or inaccessible artifact remains unverified. Even a verified result proves only that declared producer artifacts exist and both endpoints were observed—not that consumers use them correctly or that APIs, events, versions, or runtime behavior are compatible. Keep private repository names out of the public inventory and public reports.

The safeguard collector can also be run directly for a single repository:

```bash
python scripts/audit_branch_safeguards.py --repository OWNER/REPOSITORY --output /secure/private/path/branch-safeguards.json
```

It is read-only. A report is evidence about endpoints visible to the current token, not a claim that all effective GitHub policy was observed. Apply security-setting changes only after explicit human approval and verify the effective settings afterward.

### Findings ledger

The SQLite ledger stores schema-validated findings privately and supports lookup/filtering by stable finding ID, lifecycle status, and severity. It is not initialized against the live account by CI; choose a private local path and preserve backups securely.

```bash
python scripts/audit_findings_ledger.py --db /secure/private/path/findings.sqlite3 init
python scripts/audit_findings_ledger.py --db /secure/private/path/findings.sqlite3 upsert --record /secure/private/path/AUDIT-EXAMPLE.json
python scripts/audit_findings_ledger.py --db /secure/private/path/findings.sqlite3 list --status observed
python scripts/audit_findings_ledger.py --db /secure/private/path/findings.sqlite3 show AUDIT-EXAMPLE
```

The database is created with owner-only permissions and paths inside this public repository are refused. Export, when needed, uses the same private-file writer. A ledger only becomes useful once real, evidence-backed findings are entered and the backup/review procedure is established.

### Compare two baselines

After saving two reports from the same baseline utility, compare them without changing either source report:

```bash
python scripts/compare_audit_baselines.py --previous /secure/private/path/previous.json --current /secure/private/path/current.json --output /secure/private/path/comparison.json
```

The comparison reports added/removed repositories and changes in selected metadata, layout signals, document headings, and document hashes. Its output is written with owner-only file permissions. It compares only the records supplied; it cannot explain a disappearance or prove the inventory complete. It is a structural delta, not the durable findings ledger or a semantic review.


## Audit finding contract

The portable finding record is defined in [schemas/audit-finding.schema.json](schemas/audit-finding.schema.json), with a starter record at [templates/audit-finding.template.json](templates/audit-finding.template.json). Findings must preserve evidence, ownership, severity, lifecycle state, remediation, and verification. A finding may be marked `verified-resolved` only when verification evidence is recorded.

The dependency-free `scripts/validate_audit_findings.py` enforces core required-field and lifecycle invariants. `scripts/validate_audit_schema.py` applies the full Draft 2020-12 JSON Schema, including format checks, using the development dependency in `requirements-dev.txt`; CI checks the canonical template against both validators. The durable, queryable findings ledger remains pending. `scripts/compare_audit_baselines.py` can compare two saved baseline reports and report repository additions, removals, and structural changes without retaining document bodies; its output is written with owner-only file permissions and remains explicitly partial/unverified. Keep real audit records in access-controlled storage when they expose private repositories or security-sensitive details.


## Prepare a local handoff backup

Before a fresh builder assesses retirement or restructuring, preserve the GitHub repositories locally. The script uses an existing authenticated GitHub CLI session; verify the active identity before running it. Choose the intended owner explicitly; do not assume the connected identity or target account.

From a terminal:

```bash
cd /path/to/world-seed  # replace with the actual checkout path
git status --short --branch
```

If this branch has the latest proposed seed work checked out, run:

```bash
bash scripts/prepare_local_handoff_backup.sh OWNER [DESTINATION]
```

The script lists repositories visible under the explicitly supplied GitHub owner, then saves a checkout, a Git bundle, and a ZIP snapshot for each repository under a new timestamped directory in `~/archive` (or the optional destination you supply). Replace `OWNER` with the intended GitHub username or organization. Review the destination carefully because these backups can contain private repository contents. It uses owner-only local permissions, refuses to overwrite an existing destination, records successes/failures in a local manifest, and does not change any GitHub repository. Review the output and manifest; investigate every failure before relying on the backup.

This is a first preservation pass, not a complete GitHub account export. It does not preserve issues, pull-request discussions, Actions artifacts, releases, repository settings, or every account-level permission. Keep all original GitHub repositories intact until the handoff audit confirms what else must be preserved. Do not run repository deletion or archival as part of this step.


## Local factory bootstrap

The first safe local installer is documented in [FACTORY_INSTALLER.md](FACTORY_INSTALLER.md) and implemented by [scripts/install_local_factory.sh](scripts/install_local_factory.sh). It installs a versioned local bootstrap and a private machine-profile report. An optional exact-target-confirmed step can create or verify an empty private Intake Dock repository; it does not transfer files, configure Codex, or configure API/BUS services. Remote handoff and Codex discovery remain explicit factory acceptance gaps.

## Current mission and execution scope

[MISSION-RESET-AND-ACCEPTANCE.md](MISSION-RESET-AND-ACCEPTANCE.md) is the authoritative record of the enduring Djinn purpose, current execution lock, acceptance status, and finish line. The immediate milestone is to prove that World Seed can produce a genuinely useful project. Recovery protects valuable work after that project-quality proof; it is not a prerequisite that must be completed first. The scope remains locked until the required evidence is recorded and the owner explicitly accepts the milestone. [RECOVERY.md](RECOVERY.md) describes the longer-term recovery requirements.
