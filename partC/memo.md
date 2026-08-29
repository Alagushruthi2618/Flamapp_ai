# Part C decision memo

## Assumptions

- We are optimizing for a launch in three weeks with a single A100-80GB and one native-speaker reviewer (Hindi + Kannada only) available for 10 h/week.
- The product requirement is casual conversational Hindi, Kannada, Tamil, Telugu, Bengali, and Marathi output; the current issue is formality, not factuality.
- We do not have external API budget or a large annotation pipeline.
- The recommended path should be reversible, visible to reviewers fast, and feasible to evaluate with minimal operational overhead.

## Back-of-the-envelope arithmetic

### 1) Prompt engineering only

- Cost: essentially zero training or serving overhead.
- Reviewer effort: one native-speaker reviewer can quickly inspect a small set of examples and create a short prompt variant pack.
- Deployment time: hours to one day.
- Reversibility: total.

### 2) Small rewriter model (<=1B)

- Serving cost: a second model adds memory and latency overhead on every request.
- On a single A100-80GB GPU, a small rewriter is feasible, but it adds operational complexity, routing logic, and a second inference stage.
- Batch capacity and latency are extra deployment risks for launch-week work.
- Review effort: representative rewrite pairs are still needed to validate quality, but fewer examples than full SFT.

### 3) SFT on synthetic casualization pairs

- Data generation with synthetic pairs is expensive in reviewer time and quality control.
- Two weeks on one GPU is not enough to do a trustworthy SFT pass with the required evaluation rigor, especially across six languages with only one reviewer covering two of them.
- The review bandwidth is a major bottleneck: a native-speaker reviewer can realistically only validate a small, targeted slice of outputs per week.
- Training latency and compute are nontrivial; the risk is higher than the upside within the three-week launch timing.

## Recommendation

Use prompt engineering as the v1 approach. It is the most reversible, quickest to iterate, lowest risk, and easiest to evaluate. A small <=1B rewriter should be the fallback if prompt-only results do not clear the review threshold after a focused evaluation pass. SFT is not recommended for v1 under these constraints.

## Success metric and numeric threshold

Success metric: reviewer agreement on casualness and naturalness for the target languages, measured on a 50-example evaluation set. The threshold is:

- 80% of sampled outputs judged acceptable or better for Hindi and Kannada by the native-speaker reviewer
- 70% acceptable-or-better across the other four languages by a lightweight bilingual/near-native spot-check set, with no severe regressions in factuality or refusal quality

This is a realistic, reviewable threshold that can be hit quickly with prompt iteration without large-scale tuning.

## Kill criterion

Abandon the prompt-only path if, after 5-7 days of prompt iteration and 2-3 reviewer review rounds, the casualness score still fails to reach the threshold in Hindi or Kannada, or if factuality/quality regressions appear in more than 10% of evaluated outputs. At that point, switch to the small rewriter fallback rather than starting a full SFT run.

## First experiment on day 1

Run a very small prompt-ablation set on the current model using 20-30 example prompts in Hindi and Kannada and collect reviewer judgments on naturalness, casualness, and quality. Record the prompt variants that produce the biggest improvement and freeze the best one as the v1 baseline. This is the fastest way to establish a data-backed starting point with the available reviewer capacity and avoids over-building the wrong system before the evidence arrives.
