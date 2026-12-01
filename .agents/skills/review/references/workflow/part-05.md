## Confidence Calibration

Verify evidence first, then score every finding (1-10) and apply its display rule.

### Pre-emit verification gate

1. **Quote the specific code line:** file:line and verbatim text. For a missing field,
   quote its class definition; for a nullable value, its initialization; for a race, both sides.
2. For framework-generated symbols, read and quote their generating metaclass,
   descriptor, ORM Meta block, migration, decorator or schema. Missing literal
   names in the class body or grep results do not prove absence.
3. **If you cannot quote the motivating line(s), the finding is unverified.**
   Force its confidence to 4-5: use 4 for appendix-only reporting, or 5 only when
   the finding belongs in the main report with the medium-confidence caveat below.
   Never invent speculative confidence 7+.

| Score | Meaning | Display rule |
|-------|---------|-------------|
| 9-10 | Specific code verifies a concrete bug or exploit. | Show normally |
| 7-8 | High-confidence pattern match; very likely correct. | Show normally |
| 5-6 | Moderate; could be a false positive. | Show with caveat: "Medium confidence, verify this is actually an issue" |
| 3-4 | Suspicious but may be fine. | Suppress from main report. Include in appendix only. |
| 1-2 | Speculation. | Only report a suspected release-blocking catastrophe (widespread data loss, total outage or system-wide compromise); label it CRITICAL and explicitly speculative. |

**Finding format:**

`[CRITICAL|INFORMATIONAL] (confidence: N/10) file:line — description`

Example:
`[CRITICAL] (confidence: 9/10) user.rb:42 — SQL injection via string interpolation`

**Calibration learning:** If the user confirms a reported finding scored < 7 is
real, log the corrected pattern as a learning.

### TODOS cross-reference

If root `TODOS.md` exists, report closed items as "This PR addresses TODO: <title>".
Flag new TODOs as informational and cite related items. Otherwise skip silently.

### Documentation staleness check

Read root `.md` files. When changed code affects a documented feature or workflow
but its doc was not updated, flag an INFORMATIONAL finding naming the file and
affected behavior. Propose `/document-release` for the parent's decision, never a
critical finding or another writer during collection. Skip silently if no docs exist.

---



---

### Step 4.7: Exploratory QA (before Fix-First)

Only the parent runs report-only discovery.
Never overwrite another run's reports. Batch only independent Reads.

**1. Set the charter and isolation.**
Reuse Step 4's surfaces and completed Reads. Finish any missing scope/method Reads before charters, setup or probes; do not repeat completed Reads.
Write the Charter and complete the shared isolation/permission preflight before setup.

**2. Check readiness and list required checks.**
For browsers, Read QA's `sections/browser-setup.md` and follow its report-only rules.
Reuse setup only with verified tools/session/target/ownership; otherwise recheck.
Never install, import cookies or bootstrap tests. Functional-only skips browser setup.
- Smoke: 5 minutes/12 probes, one success and the riskiest changed failure/edge.
  Required even for small diffs or missing plans/servers.
- Required: plan commands/assertions, listed separately. Other ideas are optional, untested.

**3. Run smoke and plan checks.**
Follow the shared Probe loop for smoke checks and replays until the smoke limit.
Then run required plan checks and revalidation, even after smoke expires, using the same procedure but no smoke guard; never reset the clock. Their checkpoints sit beside DEADLINE_FILE; they skip `DEADLINE_TOOL status DEADLINE_FILE` and use `--timeout-ms`, not `--deadline DEADLINE_FILE`. Post-expiry smoke rechecks are not-run.
Use finite command timeouts, capped at the caller's remaining time if it has a deadline. /review sets none; only an invoker-supplied EARLIER_UTC counts.
Await clock/guard results before acting. When the caller's deadline expires, mark unfinished checks not-run.

**4. Check freshness before reporting.**
Before every completion report or log, even with zero fixes or skipped specialists:
a. Read agent/user updates and await results without batching them with reporting/logging.
b. Compare each probe's recorded source, tests, contracts, commands and fixtures (or input fingerprint)
   with current inputs, even without updates. Never rerun valid current passes.
c. Re-review changed or uncertain coverage and repeat step 3 for affected checks.
   Reporting reserves cannot stop required revalidation within the caller's deadline.
d. Compare again after revalidation or edits/updates. Failed or unavailable Reads or
   insufficient time block affected required checks. List failed, blocked, inconclusive and not-run checks.
   Report clean/completed only when all required checks pass on current inputs; optional untested ideas do not block it.

Return verified defects to Fix-First: `path`, `line`, `category`,
`fingerprint: path:line:category`, replay, `test_stub`. Use checklist severity;
unmatched functional failures are `functional-contract`, `CRITICAL`.
Setup/permission blockers are not defects. Test creation needs user approval.
Ask only for permission or user-performed setup, never secrets; report-only /review never runs setup, installs or cookie import.
After a grant, recheck readiness and run affected checks; otherwise they stay blocked. Unresolved coverage makes Step 5.8 incomplete; a ship waiver cannot complete it.

**5. Prepare one provisional QA section.**
Read QA's `templates/functional-report-template.md`. Title it
`## Exploratory QA and Verification Results`; keep metadata/outcome tables and demote
other headings one level. Link every checkpoint. Browser-only: functional contracts N/A.
For browser evidence, Read QA's `templates/qa-report-template.md` as Phase 6 directs;
include it here under `### Browser results`, other headings demoted two levels.
Keep browser/functional scores and outcomes separate; save browser baseline/evidence normally.
No second report. Update affected outcomes/checkpoint links through repairs/revalidation.
Continue to Step 4.8 even if blocked. Step 5.8 appends this section once after final
findings and decides completion.

---

