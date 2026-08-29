# Final report

## Reconstruction status

The restored repository contained only the original starter files. The completed Part A/B/C deliverables were reconstructed from:

- the original starter `fertility.py`
- the original `REPORT_v0.md`
- the model spec and CSV in `bench/`
- the assignment PDF
- the verified prior-session results supplied in the user prompt

This reconstruction preserves an evidence-first approach. Missing or unrecoverable artifacts are explicitly marked as unrecovered or unverified rather than invented.

## Part A summary

The original fertility script reproduces the starter numbers, but the wider causal conclusion is too strong. The evidence supports a narrower interpretation involving tokenizer coverage, script/orthography, morphology, and denominator choice. The verified recovered comparison shows that tokenizer choice is a major measured driver of the Indic fertility gap. The data does not prove that script alone is responsible.

## Part B summary

The model-spec arithmetic is internally consistent:

- model weight memory = 8.4 GB decimal
- usable GPU memory = 22.08 GB
- non-KV overhead = 1.6 GB
- remaining KV headroom = 12.08 GB
- KV bytes/token = 114,688 bytes
- 4096-token context = 469,762,048 bytes = 0.469762048 GB decimal
- approximate concurrency ceiling ≈ 25.7 sequences

The observed behavior in the log matches KV-cache pressure: 24-sequence batches stay below the threshold, while 32 and 48 show visible preemption and throughput collapse. The CSV does not prove that KV-cache pressure is the sole cause, but it is the best supported mechanism.

The `reported_tok_s` column is total-token throughput, not generated-token goodput. For the batch-24 long-prompt row, goodput is approximately 200.9 generated tokens/s, not 1607.4 real generation throughput.

## Part C summary

The recommendation under the assignment constraints is:

- v1 = prompt engineering
- fallback = small <=1B rewriter if prompt-only misses the review threshold
- SFT not recommended for v1

This is justified by the constraints on time, reviewer bandwidth, reversibility, deployment complexity, and evaluation feasibility.

## Final audit result

The reconstructed repo includes the required deliverables and retains the original starter artifacts. No absolute Windows path strings were introduced into the final documentation, no secrets were written, and no `.DS_Store` files were retained in the final project tree.
