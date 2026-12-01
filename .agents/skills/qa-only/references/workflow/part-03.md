## Select Surfaces and Isolation

Load the shared preparation gate now (the exploratory STOP just below): complete its scope and selected-method Reads,
await their results, and select the surfaces. Defer charters, clocks and probes to
Run the Selected Checks; its §1 then reuses the REPORT_DIR resolved under Prepare Report Artifacts.

> **STOP.** Before selecting surfaces, then running report-only probes (one Read covers both), Read `sections/exploratory.md` relative to the installed `gstack-qa-only` SKILL.md directory in full and follow it.
> Use this host's installed path, never the product working directory or another host's assets.
> If missing or unreadable, report a QA setup blocker and its affected probes as blocked; continue other safe probes (independent functional/static checks). Missing/unreadable assets block required QA.

Each surface's method defines Full, Quick and Regression. A mode flag applies to all
selected surfaces unless the request names one surface; the others default to Full.
For mixed Regression, the argument is the prior combined report. Resolve its functional
replay evidence and browser baseline links first, then give each method its own baseline.
A missing baseline blocks that surface's regression coverage, not independent checks.
In mixed runs, use the user's surface order, defaulting to functional then browser.
Each surface's clock starts with its probes; finish one surface before starting the
next. A supplied absolute deadline is shared; switching surfaces does not extend it.

## Prepare Report Artifacts

Resolve and preserve supplied prior report/baseline paths and their evidence links
before writing. Select the requested output dir or `.gstack/qa-reports`; create it if absent.
Use that directory as `REPORT_DIR` only when it is empty; otherwise choose a fresh owned run subdirectory.
Use `run-YYYYMMDDTHHMMSSZ` in UTC, adding a suffix on collision.
All local reports, baselines and evidence use this directory.
Never overwrite artifacts from earlier runs. Preserve this run's baselines,
screenshots and exploration notes when finalizing its report.

A caller's fixed artifact paths and permissions take precedence. An existing empty
directory already established as owned by the caller needs no new shell commands
to revalidate it; use the caller's supported interface and fixed destinations.
If safe preservation is impossible within those permissions, report an output blocker;
do not expand write authority or silently redirect required artifacts.

For `{target}`, use the browser hostname, CLI executable basename, or named
API service/job/worker/webhook. Replace characters other than letters, digits and
hyphens with hyphens. For mixed targets, use
`mixed-{project-label}`, sanitizing the repository name the same way; use `mixed-target`
when no repository name is available. List the individual targets in the report.

Set `REPORT_FILE` to the caller's final report filename, otherwise
`$REPORT_DIR/qa-report-{target}-{YYYY-MM-DD}.md`. Charters and final findings use this
same file, not a sidecar.

## Browser Setup (conditional)

**Browser surface only:** load its setup; functional-only runs skip this section.

Read `sections/browser-setup.md` relative to the installed `gstack-qa` SKILL.md directory in full. Find qa/gstack-qa beside this host's installed caller skill. If missing or unreadable, report a QA setup blocker and its affected probes as blocked; continue other safe probes (independent functional/static checks). Missing/unreadable assets block required QA. No product-directory or cross-host substitutes.

---

## Run the Selected Checks

Use the shared section already loaded above; do not restart its preparation.
With its required Reads complete and report ownership resolved, Write the charters
into the owned report and wait for the successful
Write result before starting any probe clock or baseline. Use `REPORT_FILE`. State each expected result,
risk, entrypoint, isolation and exit condition before probing; never invent the plan later.
A failed baseline contract stays failed. Before browser probes, source/diff reads only
map changes to pages and flows; read `TODOS.md` if present to identify known bugs.
During browser discovery, observe behavior without reading source to diagnose it.

---

## Output

### Assemble the report

After probing stops, load the finalization procedure below. Order: exploratory §4 annotations and materialize, then this procedure, then the final report Write. Use retained evidence;
this step does not authorize more probes or restart an expired clock.
Do not preload reporting. To recover from an accidental early Read:
If already read, issue another Read now and await its
acknowledgement, even if the tool reports unchanged content.
The no-repeat rule covers preparation Reads, not this finalization Read.

> **STOP.** Before finalizing the report after probing stops, Read `sections/reporting.md` relative to the installed `gstack-qa-only` SKILL.md directory in full and follow it.
> Use this host's installed path, never the product working directory or another host's assets.
> If missing or unreadable, report a QA setup blocker and its affected probes as blocked; continue other safe probes (independent functional/static checks). Missing/unreadable assets block required QA.

Use templates from this host's installed QA directory. For mixed runs, use separate browser and functional sections in this same report.
Keep common metadata once: date, branch/revision, caller/authority, mode, scope and timing/stop reason.
Preserve the initial charters under **Charters** after that metadata, before findings.

- **Browser:** `templates/qa-report-template.md`: targets, URL, framework,
  page/screenshot counts, findings, health/category scores and regression comparison.
- **Functional:** `templates/functional-report-template.md`: native tools/runtime,
  fixture ownership, contracts, findings, discoveries/proposed tests and cleanup.

Each proposed test carries a value card; propose it only when it passes this bar:

**Test value bar.** Before writing or proposing a test, the reproduced bug already answers what it protects and what makes it fail; also answer:

1. Why does existing coverage not already catch that? Prefer adding a row to an existing table-driven test or shared fixture over a near-duplicate.
2. Does it need a production seam (export, flag, wrapper, injection hook) that no production caller needs? If yes, test at the real boundary instead.

Value card: `Value: protects=<...>; fails_when=<...>; why_new=<...>; seam=none` (seam: `none` or its name); each field at most 160 UTF-8 bytes here (clamp to 157 plus `...`; written JSON keeps full values). Put it under each proposed test. A missing upstream card never blocks: derive it; ignore unknown fields.

Example: Value: protects=refundPayment rejects an empty reason; fails_when=the reason guard is removed or inverted; why_new=billing.test.ts covers processPayment only; seam=none
Rejected (covered_elsewhere): "checkout renders"; checkout.e2e.ts:15 covers it, so extend that test.

Nest remaining headings per surface, without duplicating the shared title or metadata.
Preserve surface-specific scope, timing and coverage limits.
Browser scores apply only to browser coverage; never combine them with functional
outcomes. In each section link the current baseline or replay evidence and checkpoints;
for functional regression the report plus replay evidence is the baseline. Regression
also links the prior input baseline/report; missing required replay inputs block affected
coverage. Prior baselines are not applicable to Full/Quick. Report-only
repair/test fields contain proposals or not-run status, never claims of edits.

### Write the checked report

After the reporting procedure's consistency check, write `REPORT_FILE` and the
project copy below. These are the default report destinations; a caller's narrower
permissions or fixed paths override them. Do not create a forbidden second copy.

Use this session's existing project slug and state directory for the project copy.
If unknown or not writable within the supplied permissions, report that copy as
blocked; still write the permitted local report. Do not run state-setup helpers.
Write identical content to `$GSTACK_STATE_ROOT/projects/{slug}/{user}-{branch}-test-outcome-{datetime}.md` (the state root this session resolved).
Get `{user}`/`{branch}` from `git config user.name`/`git branch --show-current`
(fallbacks: `unknown-user`/`detached`); sanitize like `{target}`. Use UTC `YYYYMMDDTHHMMSSZ`.
If that destination exists, choose a fresh suffixed filename; never replace a prior report.

### Output Structure

`REPORT_DIR` stays the report root throughout the run. For browser-only and mixed
runs, keep screenshots in `$REPORT_DIR/screenshots/` and the browser baseline in
`$REPORT_DIR/baseline.json`.
The shared loop's mixed-surface split applies only to clocks and checkpoints:

| Run | Clock/checkpoint directory |
|-----|----------------------------|
| One surface (browser or functional) | `$REPORT_DIR` |
| Mixed: browser probes | `$REPORT_DIR/browser` |
| Mixed: functional probes | `$REPORT_DIR/functional` |

Each probe directory holds its own `exploration-NNN.json` sequence, `annotations.json`
and materialize step, and, only when timed, `deadline.json`. Caller-fixed paths override this layout. Do not reassign
`REPORT_DIR` to a surface directory or move the shared browser artifact paths.

## Additional Rules (qa-only specific)

1. **Never fix bugs or write product tests.** Find and document only. Necessary read-only
    source discovery is allowed for functional targets, while browser discovery stays
    black-box. Do not edit product code, tests, dependencies, config or tracked state
    through any tool, including shell writes, renames, deletions and edit-then-restore.
    Never commit, stash or bootstrap. Proposed regressions belong in report artifacts.
2. **During preflight, check documented native commands and test infrastructure.** For browser targets, inspect documentation only for this framework check, before discovery. If absent,
    report missing coverage and proposed cases without installing anything. An unavailable
    command/service is not a product defect. Never invoke /qa or another skill from this report-only run.
    When the browser app's repository is available and no framework is documented, say
    "No test framework detected. Run `/qa` to bootstrap in a separate, user-authorized repair session."
    Functional targets keep the gap without a new framework.
