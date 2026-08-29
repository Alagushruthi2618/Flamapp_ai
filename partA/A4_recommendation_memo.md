# A4 recommendation memo

## Corrected headline numbers

For the same corpus, the recovered verified results are:

| Language | GPT-2 | XLM-R |
|---|---:|---:|
| English | 1.1881 | 1.2902 |
| Hindi | 7.2595 | 1.3320 |
| Kannada | 21.0003 | 2.2568 |
| Tamil | 25.0460 | 2.3106 |
| Telugu | 20.8322 | 2.3672 |

These numbers show a very large fertility rise under GPT-2 for Indic languages compared with a multilingual Indic-aware tokenizer.

## Routing recommendation

Route Indic-heavy traffic away from a tokenizer/model path that has poor Indic coverage. Use the multilingual tokenizer path as the default for Hindi, Kannada, Tamil, and Telugu unless a specialized model path is explicitly required. The deployment decision should be based on the actual generation token count and serving cost for the chosen model, not on a raw whitespace word count.

## Biggest caveat

The original smoke-test corpus is tiny and not a robust production eval set. The evidence supports a tokenizer-coverage effect and a denominator-effect interpretation, but it does not prove that script alone is the main cause. The assignment data does not justify broader universal claims about Indic scripts.

## Production metric to monitor

Monitor per-request generated-token count by language and tokenizer path, alongside request latency and GPU utilization. This catches the scenario where a tokenizer or language mix silently shifts the cost surface away from the expected routing assumption.
