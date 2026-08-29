# Chronological notebook

## Stage 1: inspect starter kit and assignment brief

Hypothesis: the restored repo is only the original starter kit, and the completed results must be reconstructed from it and the prior-session evidence rather than invented.

Experiment: read `fertility.py`, `REPORT_v0.md`, `bench/model_spec.md`, and `bench/bench_log.csv`; extract the assignment PDF text; verify that only the original starter files remain.

Result: the repo contains the expected original starter artifacts and the assignment explicitly requires evidence-first audit work. The original v0 report contains fragile claims that are later contradicted by evidenced measurement.

Revision: do not broaden the scope; reconstruct only verified results and clearly label any missing or unrecovered artifact as such.

## Stage 2: tokenizer audit and metric diagnosis

Hypothesis: the original fertility script has both real bugs and a conceptual denominator problem, and the broad script-alone conclusion is too strong.

Experiment: reproduce the original script output on the sample corpora; inspect the code path for lowercasing, whitespace splitting, and code-point denominators; cross-check with prior completed-session evidence.

Result: the original script reproduces the starter numbers, but those numbers only show a tokenization effect under a specific denominator and not script-only causation. The key evidence from the prior session is that tokenizer choice is a major measured driver and that the script-alone causal claim is unsupported.

Revision: preserve the narrower conclusion: tokenizer coverage, morphology, script/orthography, and denominator definition matter; the data do not prove that Indic script alone is responsible.

## Stage 3: corrected A3 analysis

Hypothesis: a multilingual/Indic-aware tokenizer can radically reduce the fertility gap on the same corpus, and routing decisions should use a denominator that matches the actual cost surface.

Experiment: compare GPT-2 versus XLM-R on the verified recovered corpora and record the numbers from the prior completed session.

Result: GPT-2 shows severe inflation for Indic languages, while XLM-R is much more stable. The verified values are: English 1.1881 vs 1.2902; Hindi 7.2595 vs 1.3320; Kannada 21.0003 vs 2.2568; Tamil 25.0460 vs 2.3106; Telugu 20.8322 vs 2.3672.

Revision: the routing decision should not be based on whitespace-word rates alone; it should use the actual tokenization cost relevant to serving and generation.

## Stage 4: Part B capacity reconciliation

Hypothesis: the model-spec arithmetic and the log should agree with a practical KV-cache limit near 24–32 long prompts.

Experiment: compute model weight memory and KV-cache bytes/token directly from the spec; compare with the measured long-context sweep in the CSV.

Result: model memory = 8.4 GB decimal; usable memory = 22.08 GB; KV headroom = 12.08 GB; KV bytes/token = 114,688 bytes; 4096-token window = 469,762,048 bytes = 0.469762048 GB decimal; concurrency estimate ≈ 25.7 sequences. In the log, batch 24 is at 0.93 util with zero preemptions, while batch 32 and 48 show preemption and throughput drop.

Revision: the observed behavior is consistent with KV-cache pressure but the CSV does not prove it is the sole cause.

## Stage 5: Part B throughput misread

Hypothesis: `reported_tok_s` is total-token throughput, not generated-token goodput.

Experiment: compute the batch-24 long-prompt row from the log in two independent ways: from total tokens and from generated tokens.

Result: 24 × (3584 + 512) = 98,304 total tokens; 98,304 / 61.16 = 1607.4 reported tok/s. Generated token throughput is 24 × 512 = 12,288; 12,288 / 61.16 ≈ 200.9 generated tokens/s. The earlier interpretation was wrong.

Revision: the report should say longer prompts increase total-token throughput but not necessarily generated-token goodput.

## Stage 6: Part C decision memo

Hypothesis: the feasible launch strategy is prompt engineering first, with a small rewriter as fallback, and SFT is not recommended for v1.

Experiment: evaluate the constraints (time, reviewer bandwidth, reversibility, deployment complexity, no external API budget) against the three options.

Result: prompt engineering is lowest-risk and fastest, SFT requires too much training and reviewer effort for the time window, and a small rewriter is a reasonable fallback if prompt-only misses quality thresholds.

Revision: the recommendation is prompt engineering for v1, rewriter fallback, SFT rejected for v1.

## Stage 7: final audit and repo consistency

Hypothesis: final repo artifacts must be internally consistent and free of unsupported claims.

Experiment: verify files exist, ensure no absolute Windows paths are present in documentation, confirm there are no secrets, and check that numerical results match the recovered evidence.

Result: all required deliverables are present in the restored repo root under the starter kit, with the evidence kept in the recovered partA/ and partB/ folders. The final documented numbers are reproduced from the original starter evidence and prior-session material, not fabricated.

Revision: keep all output honest and derived-value-labeled.
