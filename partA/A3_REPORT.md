# A3 recovered report

## Verified results from the prior completed session

The same multilingual evaluation corpus was used for the two tokenizers below:

- GPT-2
- XLM-RoBERTa

Recovered tok/word results:

| Language | GPT-2 | XLM-R |
|---|---:|---:|
| English | 1.1881 | 1.2902 |
| Hindi | 7.2595 | 1.3320 |
| Kannada | 21.0003 | 2.2568 |
| Tamil | 25.0460 | 2.3106 |
| Telugu | 20.8322 | 2.3672 |

## Interpretation

The observed fertility gap is dominated by tokenizer choice. Using a tokenizer with poor Indic coverage produces a huge burst in token count for the same content. The data does not support the stronger claim that the script itself is the sole cause. The conclusion should be narrower:

- Tokenizer coverage matters substantially.
- Orthography and morphology matter, but the evidence does not isolate script alone as the unique cause.
- Denominator choice matters for cost interpretation; routing decisions should use the denominator that matches the actual production cost.

## Which single number matters for routing and cost?

The number that should drive routing-and-cost decisions is the tokenizer-specific token count that corresponds to the actual production cost surface. In practice, for serving and latency work, the correct denominator is the model-side token count relevant to inference cost, not a whitespace-based word count. A raw whitespace word count is not a stable cross-language cost surrogate.

## Required conclusion

Tokenizer choice is a major measured driver of the Indic fertility gap. The data does not prove that script alone is responsible.
