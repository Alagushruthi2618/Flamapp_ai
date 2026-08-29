# A2 recovered audit results

This file records the recovered audit conclusions from the original internship work and the assignment evidence, rather than claiming a new full-scale measurement from a restored corpus.

## Summary of the original script problems

1. `fertility.py` lowercases before counting words and tokens. This is not a bug by itself; it removes casing noise and makes the comparison cleaner for a smoke-test. The measured impact is small compared with the large cross-language gap, so it is not the main driver.
2. The script uses whitespace word counts as the denominator. That is a conceptual mismatch for Indic languages because whitespace boundaries are not the same as orthographic word units. This can exaggerate the fertility gap when tokenization is evaluated against whitespace-defined word counts.
3. The script reports a mean across lines, which is effectively a macro average. For token-per-word ratio, micro averaging (total tokens / total whitespace words) is a useful cross-check. The two are close in this setting but should not be conflated.
4. The script computes tokens per character with the raw code-point count as the denominator. This is also a meaningful denominator but it answers a different question from per-word cost. It is not the same cost surface as routing decisions.
5. NFC normalization is fine and should be preserved; it reduces spurious Unicode variation without changing intended tokenization.
6. The sentence-level outlier analysis matters: a few long, morphologically complex lines can dominate the line means. This matters for interpretation but does not overturn the main conclusion that tokenizer choice can dominate the observed gap.

## Recovered conclusion

The previous working session concluded that the original numerical results were reproducible, but the broader script-alone explanation was too strong. The evidence supports a narrower interpretation involving tokenizer coverage, script/orthography, morphology, and denominator choice rather than claiming that Indic scripts alone cause the observed fertility.

The major measured driver is tokenizer choice. For the same corpus, GPT-2 and XLM-R produce the following verified results:

| Language | GPT-2 | XLM-R |
|---|---:|---:|
| English | 1.1881 | 1.2902 |
| Hindi | 7.2595 | 1.3320 |
| Kannada | 21.0003 | 2.2568 |
| Tamil | 25.0460 | 2.3106 |
| Telugu | 20.8322 | 2.3672 |

This is the key A2/A3 result: tokenizer choice is a major measured driver of the Indic fertility gap. The data does not prove that script alone is responsible.
