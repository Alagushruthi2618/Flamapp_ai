# B capacity reconciliation report

## B1: model-spec arithmetic and KV prediction

From the model spec:

- Parameters: 4.2B
- Weight precision: 2 bytes/parameter
- Model weight memory = 4.2B × 2 = 8.4 GB decimal
- GPU memory: 24 GB
- Usable fraction: 0.92 → usable memory = 22.08 GB
- Non-KV overhead: 1.6 GB
- Remaining KV headroom = 22.08 - 8.4 - 1.6 = 12.08 GB

KV cache per token:

- KV heads = 8
- head dim = 128
- K and V = 2
- bytes per element = 2
- bytes per layer per token = 8 × 128 × 2 × 2 = 4096 bytes
- 28 layers → 28 × 4096 = 114,688 bytes/token

For a 4096-token context:

- 4096 × 114,688 = 469,762,048 bytes
- = 0.469762048 GB decimal
- = 0.4375 GiB

Approximate concurrency ceiling:

- 12.08 / 0.469762048 ≈ 25.7 sequences

This is a theoretical upper bound under the model-spec assumptions. The observed log is consistent with a practical cutoff near 24–32 sequences for long prompts.

## B2: anomaly and mechanism

The long-context sweep is:

| batch | kv_cache_util | preempted_seqs |
|---|---:|---:|
| 24 | 0.93 | 0 |
| 32 | 0.97 | 7 |
| 48 | 0.97 | 23 |

The throughput anomaly is that reported throughput rises from batch 16 to 24 and then drops sharply at 32 and 48 despite increasing concurrency. This is consistent with KV-cache pressure: cache utilization gets high and the scheduler begins preempting sequences. The causal mechanism is not proven to be sole cause by the CSV alone, but the pattern matches memory pressure behind the loss of throughput.

A concrete deployment change to validate is to cap long-context batches at or under the 24-sequence boundary for this config, because the model-spec arithmetic suggests a practical limit near 25.7 sequences before the cache becomes unstable.

## B3: the misread column

The earlier interpretation was based on a misreading of the `reported_tok_s` column. The log defines this as total-token throughput, not generated-token goodput. For the batch-24 long prompt row:

- total tokens per request = 3584 + 512 = 4096
- total tokens processed = 24 × 4096 = 98,304
- 98,304 / 61.16 = 1607.4 reported tok/s

Generated tokens only:

- generated tokens per request = 512
- generated tokens total = 24 × 512 = 12,288
- 12,288 / 61.16 = 200.9 generated tokens/s

Therefore the honest conclusion is: longer prompts do not necessarily improve goodput; they carry more context and can increase total-token throughput, but the user-facing generation throughput is far lower. The report should say that longer prompts can increase total-token throughput but not necessarily generated-token goodput, and that the batch-24 and batch-32 rows show a throughput cliff tied to KV-cache pressure.

## B4: metric to validate the mechanism

A direct vLLM scheduler/preemption counter is the best validation metric: `preempted_seqs` or equivalent scheduler-level preemption count. The expected pattern is low or zero preemption up to the cache-safe regime and then a sharp rise once the batch pushes beyond the practical KV headroom, with `kv_cache_util` near 0.97 and visible preemption at batch 32 and 48.

This is a proposed validation because the supplied CSV does not include the underlying scheduler trace; it is the most direct operational proxy available in the provided data.
