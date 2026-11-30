# BORDERLINE-RESOLVED

Audit record; pre-image: scratch/BORDERLINE.md and scratch/remediation-plan.json (decisions).

Gate answer: `adopt_recommendations` (_def 45f22a3ce80d98a7, fp_rule_version 2, 2026-11-30T19:58:08+00:00).

Adopt-recommendations: every row resolves to its plan recommendation. The board was built from these recommendations, so no bd close, no dep rewire, no crew-order rewrite; board, dependencies and crew orders are unchanged. No NONE-sentinel rows exist (checked: 0 options contain 'NONE'), so none was protected from override.
Final task count: 22 (unchanged). Changed waves: none.

## Resolved rows

### D1 — resolved: option 1

Context: w2-17 (borderline, flag flipped wave 3): the run-dir on-disk contract (~21 artifacts) has no single reference; the header legend claims to own it, lists 9, omits the liveness set. fix-root-causes folded the process-lifetime/kill-attribution contract into the same row, so the table scope now includes kill/lifetime rows (signaler rights, cgroup ownership, attribution shape). Carriage converges (3 lenses: generated layout table, wof-refactoring); the open question is scope of the first table.

Chosen: Ship the layout table generated from write sites NOW, incl. kill/lifetime rows (doc-only, grep-every-writer self-check, unit u-n)

Why: The table is documentation gained, not behavior changed (never-block demotion); generation from the artifact-name constants is the only form that cannot lie partially again, and the kill rows are exactly where the third guard layer would otherwise land.

### D2 — resolved: option 1

Context: w3-02 (borderline, INTRA-WAVE severity clash): SHAPE_PRESETS 'measured p95' is survivor-censored (right-truncated at the wall in force), the census artifact is absent from the repo, and the table ships as public grammar (references/budgets.md, validate warnings, over-p95 labels). explain-the-number graded major, prove-it-works graded minor on the identical claim; both lenses plus sequence agree the CARRIAGE is identical at either grade: commit the census input under receipts/ + amend the comment with the censor note (unit u-a). The gate only needs the grade, which drives how fast the re-measure-over-all-attempts recut happens.

Chosen: Execute at major: artifact + censor note now (u-a), schedule the all-attempts recut as a tracked follow-on

Why: The defect is provenance, not blast radius (encode-lessons concurs); major matches the shipped-grammar exposure, and the artifact is what makes the eventual recut cheap.

### D3 — resolved: option 1

Context: w3-04 (borderline) with w3-21/w3-22 (D21 covers the guard side): ~16 test files assert internal SOURCE TEXT (substrate: test_retry_knobs_23c.py:234-246 'source-shape pin', test_papercuts_0922b.py:78 literal, test_cross_container_liveness indentation pins), so behavior-preserving refactors break tests that catch no bug. test-behavior proposes converting the five worst to the observable effect; the observable-vs-source-only line is flagged judgment. encode-lessons proposes the alternative that needs no per-site judgment: a CI ratchet on the COUNT of source-reading test files, shrink-only, conversions riding it.

Chosen: Ratchet + convert the named five worst (unit u-l); source-only pins survive with a one-line 'source-only' idiom comment

Why: The ratchet defuses the flagged judgment permanently (count may only shrink) while the five named conversions pay back today's known rewrite tax; converting all 16 spends effort where no bug-class evidence exists.

### D4 — resolved: option 1

Context: w3-06 (borderline) vs w2-14 (retuned): the brace-DSL has three coexisting stances on unresolved dotted tokens — refusal at admission (wfcommon.py:985), refusal of {run.KEY} at submit (grammar.md:285), warn-only at spawn (wf.py:2565, ratified mid-incident: 'all 14 children shipped the literal'). The third option — make {item.FIELD} resolve (~3-line dict-walk in fmt_goal) — appears nowhere in the corpus. never-block gates the stance (public grammar law users script against); carriage converges on running both prototypes on the fb12da4 shape first (u-j spike).

Chosen: Run both prototypes, pick ONE stance from the comparison, record the losing option in a grammar.md stance line (u-j)

Why: Smallest-diff-before-comparison is exactly the settle-by-default bug this lap indicts (exhaust lens); the prototype is two throwaway scripts and the durable artifact is the recorded burial of the losing option.

### D5 — resolved: option 1

Context: w3-07 (borderline): pre-efp records carry no era stamp, so every read re-derives 'legacy' via recursive ancestor-chain proof (wfcommon.py:4642-4661, second leg :4715, gate leg :4887, memo threaded through 5 read sites) — a second state axis in THE ONE read, with no counter and therefore no delete trigger. The repo already proves the stamped-era pattern twice (fp_rule_version). never-block demotes: the era key is additive, bytes-canonical law untouched, zero behavior delta for existing records.

Chosen: Stamp era key at creation + short-circuit the chain leg when stamped + era_less_records count in run_state/doctor (unit u-o)

Why: Stamp+count is the repo's own ratified shape (w3-r15/r16: the defect is the missing sunset trigger, never the compat branch); additive and revertible, so no pre-approval earns anything.

### D6 — resolved: option 1

Context: w3-08 (borderline): 'Every example ships with a derived diagram' is false for 4 of 21 (human-atom, rubric-repair, bead-to-prod, admission-lap PNGs missing) and diagram_readme.py emits the href unconditionally while guarding only the sha column, so byte-stability and --check DETERMINISTICALLY re-derive the dead links. The lane flag is priority, not judgment; three lenses carry it as a one-conditional fix (u-b).

Chosen: Ship the emit-conditional + regenerate the table now (u-b, wave 1)

Why: One conditional mirroring the existing sha-column guard; both alternatives either re-accumulate (claim rewrite) or enlarge the committed-art problem that D32 shrinks.

### D7 — resolved: option 1

Context: w3-13 (borderline): timing.json weights are single-observation CI-log deltas, timeout=ceil(wall*3) with no floor — 11 of 344 rows carry timeout_s==0 — and the first case of every lane silently absorbs suite startup. Flag rationale: observe-only today, harm prospective (only ci_preflight_observe.py reads the file). Carriage is a one-line generator fix (u-c); the prospective-harm argument argues for cheapness, not for waiting.

Chosen: Ship timeout=max(1,ceil(wall*3)) + first-of-lane marking + zero-rows census assert now (u-c)

Why: Hand-patching derived data re-imports the disease (encode-lessons); the generator is the enforcement point and the fix is smaller than the debate.

### D8 — resolved: option 1

Context: w3-14 (borderline, 'taste-priority collision'): several UX/safety fiat numbers violate the repo's OWN north star 'Measured rules only: no receipt, no rule' (docs/posture.md:25): splitRuns cap-3/fold-5 (desktop/plugin.js:753), WAKE_DEBOUNCE_WINDOW_S=2.0, why_not_library >=80, grammar.md 8KB per-parent. The proposal is one because-clause per number (unit u-m). The taste question is only WHICH numbers get clauses first and whether a bare number with a stated MEANING satisfies the law.

Chosen: One because-clause per named number now, in u-m; a bare number may stand if the clause states what it means (measured datum OR role)

Why: posture.md's own law applies to the repo's own comments; re-measuring six UI numbers buys little while one clause each makes the next editor's job falsifiable. The lint is a fine follow-on but not a reason to skip the eight instances found.

### D9 — resolved: option 1

Context: w3-15 (borderline): quorum_drain_s default 0 ('cancellation is immediate ... today's behavior') is the ONLY default in the corpus defended by tautology — every other default got the wish-vs-current-is-right comparison of the #50 Smart-defaults audit. The flip candidate (grace-drain stragglers) needs straggler-landing latency data the row itself admits nobody has shown, while receipts show late straggler answers routinely elsewhere.

Chosen: Add the 'current is right because...' Smart-defaults entry now; flip only when straggler-latency data from existing receipts says drain pays

Why: The doc entry costs one row and restores the audit's completeness; the flip is a UX promise to graph authors (never-block's own gate class) and the datum does not exist yet — do the cheap half, gate the expensive half.

### D10 — resolved: option 1

Context: w3-16 (borderline): the admission_gates setting bundles the read-only gate listing (/wf gates) with a MUTATING zero-turn handler on one switch, default false; an operator wanting only the listing must accept the auto-releaser, and no doc weighed 1-knob against 2. 'Small settings surface is itself a virtue' is the row's own flagged counter-argument.

Chosen: Document why the listing is not separable in one line (or admit it is, and split onto its own key defaulting to today's behavior) — doc leg now, split when touched

Why: The split is additive and revertible but every new key is permanent surface; the doc clause is the honest cheap first step and the flag (small-surface virtue) is a real tie-breaker at polish severity.

### D11 — resolved: option 1

Context: w3-17 + w3-18 (both borderline, one family): (a) wake delivery's legacy HTTP leg stamps no protocol field (wf.py:1538 vs :1522 native), so wake.jsonl can never answer 'does the legacy route still carry traffic' — the seam cannot measure its own death; (b) the desktop tray infers pre-0.7.2 era from PAYLOAD SHAPE (legacyDone :141, counts fallback :2598, {count} :1081) two lines below a payload that already carries a stamped discriminator — shape inference can read a future empty shape as done.

Chosen: Stamp rec['protocol'] on the legacy leg + era key dispatch in desktop (same stamp as D5), surface tallies in the doctor surface (units u-o/u-n)

Why: One stamp serves backend and desktop (the row says 'same era key as finding 1'); additive, read-only tallies, and the retirement criterion finally becomes data. The retention-horizon alternative is the acceptable fallback for the desktop legs specifically.

### D12 — resolved: option 1

Context: w3-19 (borderline): owner_setting merges settings.<key> over the legacy config subtree, law re-hand-written at 4 reader sites, and NOTHING surfaces which subtree answered — a dropped settings key silently serves the stale config value forever. Sunset ownership is core-side (external), so deletion cannot be gated on this repo at all.

Chosen: owner_setting reports config_source; doctor surfaces legacy-sourced hits once (unit u-n); deletion waits on core's own sunset, made visible by the count

Why: The invisibility is this repo's bug even though the sunset is core's; the count turns 'someday' into a date (migrate lens) without pretending we own the deletion trigger. Self-migration writes user config from a read path — wrong shape.

### D13 — resolved: option 1

Context: w3-23 + w3-24 + w3-25 (all borderline, same class, all 'lane: design sound, provenance-only'): acquire_lock's '10.7ms ate the 12ms window' cites a window that exists nowhere in code (the retry budget is 3x10ms at wf.py:1980); 'measured ~0.1s import' carries no command/machine/count (__init__.py:5509); budget.json's 330/44/3650 are honestly 'interim' but 'recut at observe week' names no artifact, job, or bead enforcing the recut. build-the-lever explicitly refuses a provenance linter here (framework for three comments = slop); sequence/encode converge on one-line fixes.

Chosen: Three one-line pointer edits now (retry-budget pointer, importtime recipe, recut bead/job pointer in budget.json basis) — inside u-m

Why: Each fix is one comment line that makes the number re-derivable from source; the lint has a real case (posture.md's law rotted for want of enforcement, 8 instances) but CI cost was not estimated this lap, so it is filed as a bead, not slipped into a unit.

### D14 — resolved: option 1

Context: w3-27 (borderline): every wake.jsonl row double-stamps key=id 'for pre-schema readers' that no in-repo consumer has (grep measured: zero; the one get('key') hit is the admission ledger, not wake rows). A compat write with no named reader is a permanent compat write — but the reader COULD be an external operator grep habit, unverifiable from the repo.

Chosen: Comment leg now: record the grep census + a dated stop in operations.md; delete the stamp one release later with a changelog line, using the D11 protocol tally as evidence (u-o carries the comment leg)

Why: The delete leg is the board's only true out-of-repo-reader risk (never-block's own gate class); one release of documentation costs nothing and turns an unverifiable reader into either a name or a non-event.

### D15 — resolved: option 1

Context: w2-22 (borderline via w1-14 retune): lane dedupe dead-locks on a crash-torn graph.json — retry never converges. Wave-3 reframing: with tmp+os.replace at creation (unit u-h), a torn graph.json can only come from legacy dirs or third-party writes — damage limitation, not the root. The question is whether the corrupt-state branch gets convergence work at all now.

Chosen: Keep the guard, do the corrupt-dir retry-convergence TEST only (legacy-branch scope), mark the row downstream of u-h (u-o carries the GC leg)

Why: Third-party writes stay legitimate after the producer fix (migrate lens reframe 3: on-disk artifacts are out-of-repo state), so the guard must not die; but spending convergence effort on a state the code can no longer create is handling-the-symptom budget misallocation.

### D16 — resolved: option 1

Context: w1-02 (borderline, effort L): the 25k-line 3-file monolith (wf.py 11830 / wfcommon 7396 / __init__ 5620; run_child alone 1081 lines) is convention, not constraint. sequence defers ('a module split's only check today is suite-green, which proves nothing about the boundary; dedicated lane, not a gauntlet unit'); build-the-lever will codemod the MOVES once boundaries are drawn; never-block demotes the GATE (present boundaries with the first extraction) but agrees the split is its own workstream.

Chosen: Defer the split to a dedicated lane; bank only the max-lines ratchet (per-module line count may only shrink) so the monolith cannot regrow while P0/P4 shrinkage lands

Why: Every unit on this board shrinks these same files; a split sequenced BEFORE the shrinkage re-draws boundaries over sand (sequence lens). The ratchet is the encodable part and is one assertion.

### D17 — resolved: option 1

Context: w1-03 (borderline): admission law is hand-mirrored across four validation stacks (sync-by-prose, not a shared composer). The flagged judgment is the composer's SCOPE — how much of the four stacks' overlap is one function versus one policy table. guard-the-context flags it as THE design surface (files, eras, docs decide together); never-block demotes via a RED probe first (four-stack agreement presented as a green probe, not a design question).

Chosen: Run the admission-composer WOF (u-v): probe first (four stacks must refuse one and the same fixture graph, RED), then the minimal composer the diff demands

Why: The probe makes the disagreement measurable before any code move (never-block's own demotion form); minimal-composer-after-datum beats both designing-in-the-abstract and pinning the drift.

### D18 — resolved: option 1

Context: w1-04 + w1-37 + w1-40 (prose cluster): the examples map carries no proof column (w1-04; wave-3: receipts are an implicit stale stand-in, so the column must be GENERATED from the freshness probe, not hand-written); capability-table cells are unskimmable 60-90-word run-ons (w1-37); receipt evidence prose is 200-word single-paragraph JSON strings (w1-40; lever says fix the BAKER, not the receipts). sequence defers all three (no mechanical closing check); build-the-lever routes w1-40 through bake_route_receipts; never-block demotes ('the clearest proceed-then-present on the board').

Chosen: Defer w1-04/w1-37/w1-40 to ride the next touch of their files; bake-shape change for w1-40 lands whenever receipts next regenerate (structured legs), stale labels carry old receipts meanwhile

Why: The proof column is the only one of the three with a mechanical check that EXISTS once u-a lands — cheap enough to add there if the owner wants it now; the other two are pure taste rows whose deferral carries no risk.

### D19 — resolved: option 1

Context: w1-09 (borderline, GATE-CLASS row per never-block): bead_close hard-codes the author's beads tracker into the PUBLIC grammar — the invocation shape users script against between releases. guard/exhaust/sequence carry 'parameterize the tracker out' (wof-feature/wof-refactoring, M); migrate defers ('no legacy/new coexistence here — pluggability is taste and can ride the future config-boundary decision').

Chosen: Defer: parameterize when the config-boundary layer (u-n) makes it one key; a public grammar change deserves its own announced release either way

Why: It is the board's only true public-grammar-law row besides D4; landing it next to the config layer bundles one compat surface instead of shipping two grammar releases, and nothing on this board is blocked by the wait.

### D20 — resolved: option 1

Context: w1-13 (borderline): contract-pin batches 3-7 add test weight to preserve ZERO-DIRECT-REFERENCE exports — assertions on data with no user (test-behavior confirm: the batches call private helpers with hand-built inputs). The deletion law says delete the export, don't pin it. Flag: whether any export earns a contract exception.

Chosen: Delete the zero-reference exports with their pins in one commit (u-p); exception requires a named external consumer, none exists (u-r shrinks the scrub allowlist on the same census)

Why: Insurance against no identified hazard is rewrite tax (test-behavior); the census-driven deletion is rerunnable, and 'declared surface for a coming API' is the same permanence-by-naming move the whole lap indicts.

### D21 — resolved: option 1

Context: w3-21 + w3-22 (both borderline, test-behavior judgment pair): a negative string guard ('open(lp, "w"' not in src, test_resume_spawn_log_hls8y.py:120) passes VACUOUSLY under any rename while the file already behavior-tests the same law at :109-117; test_sprint101_D-surface.py:130 pins a register_hook CALL-SITE COUNT that passes when hooks are registered wrongly and fails on behavior-preserving moves.

Chosen: Delete the false second-belt guards behind the positive behavior tests; replace the count pin with a registered-callback-set assertion against the stub ctx (both inside u-l's ratchet)

Why: Same judgment family as D3 (which laws are truly source-only) but these two have a positive behavior test ALREADY behind them — the deletion loses zero coverage by construction; the count pin asserts a number no user observes.

### D22 — resolved: option 1

Context: w3-03 (borderline via lane self-debate: re-decided major, flag in the borderline list): STRAGGLER_GRACE_S=180's shipped justification cites 'median 153s, p90 5,693s; 16/36 >5min' then claims 180s 'sits above the healthy-median tail of BOTH censuses' — the cited distribution IS the straggler class (44% exceed 300s), so the comment cites its own refutation, and no cohort-level artifact exists (shelf-census --out is documented LOCAL). Blast radius: one extra wake per misfire.

Chosen: Ship the cohort census (scripts/shelf-census.py --out already emits it) under receipts/ + amend the comment with the stated healthy/stalled separation rule; keep GRACE_S=180 if the labeled cohort data supports it (inside u-a)

Why: Ship-the-artifact keeps the constant decision evidence-gated rather than argument-gated (explain-the-number's own frame: the defect is the self-refuting citation on a don't-tune constant, not the number); the artifact already exists as tool output, so this is one commit of transcription.

### D23 — resolved: option 1

Context: w1-38 (borderline): one kill switch armed through TWO channels (env WF_OMIT_POLICY_FLAGS + marker file); migrate wants the env branch deleted THIS wave ('internal-only, drops flat'), sequence wants one channel after the marker proves itself, never-block wants a warn-then-reject release because dropping a documented operator affordance is operator-visible.

Chosen: Drop the env branch with one release of warn-on-use (changelog line + runtime warning when the env is set), marker file becomes the single channel (u-o carries it)

Why: The warn channel IS the review gate moved to runtime (never-block's self-heal shape) — costs one release of log noise and converts 'did we break an operator?' from a guess into a signal; 'zero harm' understates the drift class (two ways to spell an intent is how one stops working silently).

### D24 — resolved: option 1

Context: w1-45 (borderline): park_watch accepts FIVE spellings for two numbers (bool|dict, bare seconds, two env hooks). migrate: bare-seconds users are out-of-repo config — one warn-then-drop release; never-block: warn-then-reject cycle, ship; sequence: canonical spellings only with a parser test.

Chosen: Defer to the config-boundary layer (u-n): parser accepts bool|dict only, bare seconds and env hooks get one warn-then-reject release, all surfacing rides doctor

Why: The row's harm is config invisibility, which is exactly what u-n's config_source surfacing fixes once; narrowing spellings BEFORE that surfacing exists re-creates the silent-reject risk the D12 class is about. Deferral here is sequencing, not blocking.

### D25 — resolved: option 1

Context: w2-04 (borderline): the library quarantine marker double-encodes its tag — the value repeats the key name as prefix ('invalid: invalid'). encode-lessons defers ('cosmetic double-encode, compat bytes cost > value (inferred)'); migrate wants the bare reason value with the prefix rendered at the one display join; never-block demotes (stamped-era migration shape: reader accepts both once).

Chosen: Defer: cosmetic at polish severity, and every fix costs a compat reader for old quarantine files — re-decide when the quarantine dir next changes shape

Why: The value is one fewer 'invalid: ' string in one file; the cost is a compatibility leg in a reader — strictly negative trade at this severity unless the dir is being touched anyway (u-n does not touch it).

### D26 — resolved: option 1

Context: w2-15 (borderline): the wait timeout arg is float()-coerced at the door; junk input returns an unclassified ValueError blob where every other input error is a named refusal. The repo's posture doc makes typed admission refusal the default stance, so the fix is aligning an artifact to a recorded decision.

Chosen: Typed named refusal at the door + one fixture test (inside u-h, wave 2)

Why: 'The error is honest' is exactly the excuse the fail-loud admission posture retired; the fix is 3 lines in a unit already touching the door, and a silent ValueError blob is how a mistyped call becomes a support session.

### D27 — resolved: option 1

Context: w1-15 + w1-22 + w1-29 (estate/public boundary trio, all borderline): 12 source-only estate scripts + incident-named estate regression tests sit in the public tree (w1-15); the public repo cites a private tracker and a 225-line scrub allowlist is the immune system (w1-22); changelog.d/ holds 24 fragments (100K) with ZERO consumers and no documented carve step (w1-29). The carve decision (migrate reframe: a compat-era write with no reader — ship the consumer or delete the dir, 'decided in release work, not silently').

Chosen: Ship u-r: relocate estate set (release note names the moved set), template the tracker cites, shrink the allowlist off the same census, and ship the changelog carve step + CI fragment-count gate — the fragment dir gets its consumer (the release) or dies at the next carve

Why: never-block demotes all three flags ('public-shape edits the scrubber gate checks mechanically; present at PR, revert on veto'); the carve step is the only changelog.d option that closes the zero-consumer defect without destroying the in-flight fragments, and the count gate stops the pile re-forming.

### D28 — resolved: option 1

Context: w1-21 (borderline, partial-gate per never-block): the open-ceiling requires_hermes claim rests on PRIVATE core imports measured at only TWO points. The probe (matrix smoke over supported core versions) is additive and wanted by every lens; the gate is the CEILING VALUE — which cores the plugin claims to work with is a compat promise to users.

Chosen: Ship the matrix probe now (u-s, wave 1); pick the ceiling from the matrix data in a follow-on one-line change, not from this gate

Why: The probe converts today's two-point guess into the datum a promise gets picked from (the row's own est-mg5o2 standard: measurement with a committed reproduction); promising a ceiling before the matrix runs repeats the very two-point error.

### D29 — resolved: option 1

Context: w2-24 (borderline, flag flipped by crash-test absence): amend's run.json stamps sit OUTSIDE the graph-swap critical section and do not self-recover from a mid-sequence crash; fix-root-causes confirms BOTH proposals are root fixes (in-lock RMW, or derive stamps from graph.json), and test-behavior names the mandatory artifact: one crash-at-window test through the public handle(). The flag reflects size fear (M), not irreversibility — never-block demoted.

Chosen: In-lock RMW (move the run.json read-modify-write inside _graph_lock) + crash-at-window test via WF_TEST_KILL_AT_* (inside u-m, wave 4)

Why: Lock-move is the smaller root fix and the derive alternative deletes state the tray already re-reads — worth its own bead but not worth blocking the window test; heal-on-open re-creates the corrupt-as-absent class u-x is killing. The test-then-fix split is what the lane-hygiene preamble already mechanizes inside one unit.

### D30 — resolved: option 1

Context: w2-26 + w2-27 + w2-18 (shared-state family, all borderline at least via w2-18/w2-26): the wake coalescer arms its marker (pending=False) BEFORE any ledger row exists (wf.py:1633), violating the repo's own append-then-consume law that its stop path documents at :10969 — a runner dying in the window loses the wake; act_save retain-on-overwrite is an UNLOCKED read-merge-write of a shared shelf key (concurrent same-name saves drop retained meta); wake dedupe lives in three memories in three shapes with the instance-id recipe hand-duplicated and held equal by a docstring.

Chosen: Ship all three as the counted-sunset wave (u-o): append-row-before-marker reorder with crash-at-window test, locked act_save RMW with concurrent-save test, derived wake_state reader behind the recipe-equality test that commits RED first

Why: The recipe-equality test computes NOTHING today (docstring equality), so it goes first in any order; the reorder is the root (producer discipline, not a guard — fix-root-causes verdict); the reader is confirmed as the root shape for the trio by two lenses, and the transport tally (D11) lives there, so one wave ships the family intact.

### D31 — resolved: option 1

Context: w2-03 (major, bumped from minor by wave-3 on the HEAD-commit evidence): runner_exit verdict is a prose discriminated union re-parsed by startswith, and HEAD itself (78753a4) GREW the grammar — real siginfo (pid/uid/cmdline) resolved at receipt and DEMOTED to prose at the write boundary (wf.py:5398), contradicting the repo's own law two lines up ('never as prose', :5212). The structured {kind,detail} sibling is the root; the open question is the fate of the prose classifier for pre-cut records.

Chosen: Structured sibling + pins move to kind plus ONE display-string assertion, same commit; prose classifier becomes stamped-era compat aging out via retention — do NOT sequence a converge-away unit (inside u-i, wave 3)

Why: The outcome retune is decisive: the kind-field presence IS the era stamp (same self-terminating shape as fp_rule_version), so forcing deletion re-infers an era the record already stamps; converging it away spends the budget the repo's own stamped-era pattern says is unnecessary.

### D32 — resolved: option 1

Context: w1-01 (borderline): derived diagram art is COMMITTED as source — 12.5M of build outputs, 9 of 13 docs/pr-diagrams PNGs unreferenced, and D6/u-b shows the freshness mode re-derives the table deterministically, so the committed copies buy nothing. never-block demotes ('no gate on a revertable rm behind a proven generator'); guard flags the artifact-policy call (committed vs generated) as one decision covering both dirs.

Chosen: Build-generated (u-y, wave 4): untrack the PNGs, generate at build, --check + git-ls-files guard so outputs stop masquerading as source; deletion via the generator's clean mode

Why: PR review convenience is served by the CI artifact the build emits (the same reason test fixtures aren't committed as binaries); one policy covering docs/pr-diagrams and examples/diagrams is what guard asked for, and the half-deletion option re-creates a mixed rulebook.

