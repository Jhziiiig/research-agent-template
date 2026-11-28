# Operating model

## The two loops

### Agent execution loop

Inside one approved task, an agent may repeat:

```text
implement or analyze
→ run the agreed comparisons, direct controls, and confirmation
→ observe saved outputs
→ repair mechanical failures
→ re-run the checks
→ prepare review evidence
```

Mechanical failures include syntax errors, failing tests, broken links, malformed outputs, and implementation defects that do not change the scientific question.

### Human-gated research loop

```text
research question
→ bounded task or experiment
→ evidence
→ interpretation
→ retain / investigate cause / retire
→ human approval of the next question
```

An agent may recommend the next decision but must not silently cross the decision gate.

## Starting work

A substantive task is ready only when `work/ACTIVE_TASK.md` states:

- one concrete question;
- input, output or target, and evaluation reference;
- exactly what changes and what remains fixed;
- expected result and its pre-existing basis;
- allowed and prohibited work;
- checks and evidence;
- completion and stop conditions;
- the decision reserved for the human.

Use the request itself as the authority when completing the active record. Include the controls and confirmation already requested in the task. Reserve the detour budget for extra questions. If a choice would change the target, allowed data, budget, or claim, take that choice back to the researcher and continue independent work.

### Follow one observation through to a decision

1. Identify a specific observation from the relevant model or measurement. Name the unit, fitted version, model quantity, and independently observed reference for that unit. For a new paper section, start from the result its reader has actually seen.
2. Write down two plausible explanations and the different outcomes each predicts under one direct control. A within-unit or matched comparison works when it preserves the competing explanation while changing the proposed cause. For interacting factors, compare each change from a common baseline, then cross the factors and estimate the difference of those changes.
3. Identify where choices were made. Before examining confirmation data, record the chosen input, comparison, endpoint, direction, unit of generalization, and a versioned reference. A claim about new instruments and new items requires both to be absent from selection and fitting. Log overlap or unavailable coverage.
4. Run the authorized comparisons through confirmation, including a disappointing observation. Report effect size and uncertainty at the unit the claim concerns. If confirmation changes the working hypothesis, preserve that result and name the fresh evidence the revised claim would need.
5. Recommend retention within the supported conditions, a discriminating diagnostic for an unexpected failure, or retirement when the original rationale predicts the failure. Where the comparison cannot adjudicate, identify the measurement that would do so. Complete it when already authorized and available.

See the [worked model comparison](../examples/model-check.md) for an observation, competing explanations, a swap, paired changes, and a scoped decision.

### Resume a run from evidence

Use the project-approved location for each activity, including preflight and plotting. Record the expected units and outputs before launch. After interruption, reconcile the expected inventory with readable, valid results. Check the version, configuration, split, and completion signal of saved work. Retry only missing or invalid units where the implementation supports safe resumption. Preserve failed attempts, prevent double counting, and check the final denominator. A completed job with missing outputs still needs reconciliation.

## Handling discoveries without losing the original task

For every unexpected discovery, choose one category.

### Blocking issue

Use this only when the active result cannot be trusted without resolution. Record:

- affected result;
- direct evidence of the problem;
- work that must pause;
- smallest resolution needed.

Do not broaden the repair into a new research program.

### Bounded diagnostic

Use this for a limited check that can distinguish explanations of a surprising result. Before execution, append this block to the active task or experiment record:

```text
Parent question:
Concrete uncertainty:
Diagnostic operation:
Maximum work or compute:
Stop condition:
Evidence produced:
Return point:
```

When the diagnostic ends, return to the named point. A diagnostic that requires a new target, dataset, major model family, or claim becomes a backlog proposal unless the human explicitly approves a scope change.

### Backlog item

Record the question and why it may matter. Do not gather extra evidence merely to make the backlog entry more persuasive.

## Closing a task

Before closure:

1. Verify saved outputs and links.
2. Separate observed results from interpretation.
3. State whether the expectation was supported, challenged, or not testable.
4. Recommend retain, investigate cause, retire, or remain unresolved.
5. Create a review packet.
6. Update current state and any durable decision after human review.
7. Stop. Do not activate the next task automatically.
