# Review workflow

Review is a separate activity from implementation. A review may inspect code, documents, experiments, or all three, but it does not silently change scientific scope.

## Review order

1. Read the active task and its completion conditions.
2. Inspect the actual diff, commands, outputs, and saved evidence.
3. Check correctness and boundary compliance before style.
4. Check whether the explanation lets a reader reconstruct the operation.
5. Record findings with concrete file or evidence locations.
6. Distinguish required fixes, unresolved scientific decisions, and optional improvements.

## Code review

Check:

- whether the code performs the operation described by the task;
- input, target, split, label, and leakage boundaries;
- changed interfaces and downstream effects;
- error handling and preservation of source data;
- tests that would fail for a meaningful defect;
- commands actually run and checks not run;
- unrelated changes.

Do not infer that a named reviewer or read-only instruction enforces permissions. Confirm environment permissions and inspect actual changes.

## Experiment review

Check:

- the question and expectation were recorded before interpreting the result;
- the direct comparison changes only the intended element;
- sample unit, denominator, subset, repetitions, and averaging are explicit;
- tuning uses only permitted data and required diagnostics are complete;
- failed runs and excluded results remain visible;
- metrics are tied to actual predictions or observations;
- the proposed disposition follows the evidence.

## Document review

Check:

- claims trace to evidence;
- plans are not described as observations;
- new terms are defined concretely;
- one concept does not acquire multiple unexplained names;
- limitations qualify the affected claim rather than being hidden at the end;
- the reader can answer the comprehension test in `workflow/WRITING.md`.

## Review independence

Call a review independent only when a separate reviewer or agent receives the task requirements and raw evidence without being given the implementer's intended conclusion, and does not modify the reviewed work during that pass. Otherwise label it self-review or non-independent review.

## Review a manuscript or a literature-based claim

Start from the agreed source version, editable range, and requested destination. Use [Writing a research paper](PAPER_WRITING.md). Check the strongest sentence against its evidence and then trace the surrounding paragraph transitions. Compare protected source text exactly when the author requires it. Inspect heading levels, references, change markings, and captions in the destination preview. Record which checks actually ran.

For an example literature note, see [the published comparison in the manuscript guide](PAPER_WRITING.md#3-make-the-next-sentence-follow-from-the-last). It separates the authors' data, the proposed explanation, and what another project would have to measure.

For a cited mechanism, record the original source and page, figure, or table, the population and actual measurement, the authors' observation, and the inference the current study adds. For a proposal, identify the proposed prediction and the direct comparison that could support or weaken it. When claiming a measured signal explains a model output and relates to an outcome, review both associations on corresponding units.

## Review an adopted implementation

For a reusable method, trace one input from the project's normal entry point to its output. Check units, interface compatibility, saved-model reload, error recovery, and old inputs where relevant. Once a prototype has been accepted for integration, verify its behavior through the shared pipeline and link the prior result. Record any change of interface or approved plan and the version it supersedes.
