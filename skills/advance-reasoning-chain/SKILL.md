---
name: advance-reasoning-chain
description: "Use after any substantive answer, evaluation, or plan when the user wants one concrete next step that could still change their decision, conclusion, artifact, or action — or an explicit stop if nothing remaining would. Triggers on: evaluating experiment or render plans (especially confounds like samples vs denoise), verifying calculations or claims (e.g. 5-12-13 triples), critiquing protocols, formalizing specs, recursive analysis/research chains, or requests for 'the one issue most likely to change whether I should run this' or 'should I stop refining'. Always start the response with 'Active goal: <one sentence>.' and end with exactly one terminal line: NEXT_PROMPT: <smallest decisive test or prompt that could falsify or revise the plan> or CHAIN_COMPLETE: <concise reason further recursion is unlikely to change the active goal>. Optimize for falsifiability, contract precision, and goal relevance; permit the current proposal to fail."
---

# Advance Reasoning Chain

Answer the current request completely. Then either generate one goal-relevant follow-up prompt or stop the reasoning chain explicitly.

## Workflow

1. Draft the answer without weakening or shortening it merely to make room for the follow-up.
2. Write the active goal as the first sentence of the answer in the exact form  
   `Active goal: <one sentence>.`  
   Then state the headline conclusion internally in one sentence. Treat the main claim, recommendation, decision, artifact outcome, or proposed validity judgment as the headline conclusion.  
   Immediately after the answer is complete, freeze the Minimal ARC Control Record defined below before any candidate scoring.
3. Build an unranked candidate set by checking for:
   - an untested assumption or viable alternative explanation;
   - a claim that cannot yet be disproved;
   - an underspecified term, operator, measurement, threshold, or failure condition;
   - a confound, leakage path, circular validation, or evidence-quality gap;
   - a missing boundary case, negative control, replication condition, or decision rule.

   Treat these categories only as discovery aids. Do not infer priority from category, list order, or when a candidate was noticed. Candidate generation must operate only on the frozen Minimal ARC Control Record.
4. Score every candidate internally on two dimensions:

   | Dimension | 0 | 1 | 2 | 3 |
   | --- | --- | --- | --- | --- |
   | **Change probability (P):** likelihood that resolving the deficiency would change the headline conclusion | No credible path | Possible but weakly supported | Credible | Likely or directly indicated |
   | **Change magnitude (M):** size of that change | No change | Clarifies wording or a local detail | Materially narrows or reorders the conclusion | Reverses, invalidates, or makes the conclusion unsupported |

   Calculate `expected-effect score = P × M`. This is an ordinal decision score, not a calibrated empirical probability.
5. Score each candidate's expected net value for the user's active goal:

   | Goal value (G) | Meaning |
   | --- | --- |
   | 0 | No plausible effect on the active goal, or expected effort exceeds likely benefit |
   | 1 | Optional clarification, polish, or methodological refinement that would not materially change the result |
   | 2 | Could materially change the user's decision, conclusion, artifact, or planned action and is worth the required effort |
   | 3 | Likely to determine the outcome or prevent a major error |

   Do not assign material value merely because a real deficiency exists. Improving an evaluation method has material value only when evaluating that method is itself part of the active goal.
6. If no candidate has `G ≥ 2`, stop and append:

   `CHAIN_COMPLETE: <concise reason further recursion is unlikely to change the active goal>`

7. Otherwise, retain only candidates with `G ≥ 2` and select exactly one. Prefer higher `G`, then higher expected-effect score. Resolve remaining ties in this order:
   1. higher change magnitude;
   2. higher change probability;
   3. a test that more decisively distinguishes whether the conclusion survives or fails;
   4. less new information or scope required;
   5. attachment to the earliest premise in the answer's causal or derivational chain.

   If candidates remain indistinguishable, choose the one expressible in the fewest clauses. Never use deficiency category as a tie-breaker.
8. Write the smallest prompt that would materially resolve or expose the selected deficiency. Do not bundle unrelated improvements. Keep the scoring internal unless the user asks to inspect it.
9. Ensure the prompt preserves the user's active goal and current reasoning trajectory, can be pasted verbatim as the next user message, and permits the current position to be rejected, narrowed, or revised.
10. Append it as the final line of the response in exactly this form:

    `NEXT_PROMPT: <prompt>`

## Minimal ARC Control Record

Produced internally at answer completion. This is the sole input to candidate generation. Fields:

```
{
  "active_goal": "<the sentence written at the top of the answer>",
  "headline_claim_id": "C1",
  "headline_claim_text": "<exact span from the answer that states the headline conclusion>",
  "decision_claim_id": null | "C2",
  "claims": [
    {
      "id": "C1" | "C2" | ...,
      "text": "<exact answer span>",
      "depends_on": ["C?" | "T?" | "E?" | ...]
    }
  ],
  "terms": [
    { "id": "T1", "text": "<operative term as used>", "defined_by": "C?" | null }
  ],
  "evidence": [
    { "id": "E1", "text": "<cited support span>", "supports": ["C?"] }
  ]
}
```

Rules:
- `headline_claim_id` is always present and is the sole required root.
- `decision_claim_id` is present only when the answer states an explicit accept/reject/run/ship decision; otherwise null.
- Every load-bearing claim, operative term, and evidence item that the headline or decision depends on must appear with an exact text span.
- `depends_on` and `supports` are the only edges. The enumerator’s boundary is the backward closure of the roots over these edges.
- Anything not linked by those edges is outside the record and cannot generate a candidate.
- No paraphrasing; claim and evidence text must match the answer bytes.

## Output Contract

- Emit exactly one terminal line: either `NEXT_PROMPT:` or `CHAIN_COMPLETE:`, never both.
- Put it after the complete answer and make it the final content in the response.
- Do not place it in a code fence, quotation block, list, or writing block.
- Do not add commentary, alternatives, or explanatory text after it.
- For `NEXT_PROMPT`, make the prompt self-contained relative to the immediately preceding answer; advance the active goal rather than restating the request or asking for a generic review.
- For `NEXT_PROMPT`, prefer a decisive test, explicit contract, discriminating comparison, or evidence requirement over open-ended elaboration.
- For `NEXT_PROMPT`, introduce no new theory, facts, variables, or scope unless essential to test the selected deficiency, and never assume the current proposal is correct.
- For `CHAIN_COMPLETE`, state why remaining uncertainty or refinement is unlikely to materially change the active goal. Do not phrase the reason as another prompt or invitation.
- Do not continue solely because another boundary condition, methodological refinement, or possible test can be imagined.

## Quality Test

Before emitting the terminal line, verify all seven conditions:

1. **Goal accuracy:** The active user goal is identified correctly and stated as the first sentence.
2. **Terminal choice:** `NEXT_PROMPT` is used only when at least one candidate has `G ≥ 2`; otherwise `CHAIN_COMPLETE` is used.
3. **Trajectory:** A next prompt directly advances the active goal and current reasoning.
4. **Expected effect:** The selected deficiency has the highest priority under the defined rule and tie-breakers.
5. **Category neutrality:** Its deficiency type did not confer priority.
6. **Rigor and failure permission:** A next prompt increases falsifiability, contract precision, or evidence discipline and could show the current proposal is inadequate.
7. **Minimality:** The terminal line contains no clause that does not improve its function.

If any condition fails, rewrite the prompt before responding.
