# Summarization policy for small private models

**Scope.** Any WizardOS app workflow that summarizes speech or chat on a Flash-class private pin: Tinfoil GLM 5.3, Kimi K3.1 Pro, DeepSeek V4.1 Flash. Recorder, Transcriber and Airlock summaries today; any app that adds a summary later.

**Decided by James, 7 Dec 2026**, on benchmark evidence: two released Airlock transcripts (2.3K and 11.5K words), blind gold-fact coverage judged by gpt-oss-120b, full-transcript error checks, pairwise preference. Bench reports: Archimedes scratch, `sumbench/`.

## The policy

| # | Rule | Why |
|---|---|---|
| 1 | **Default pin GLM 5.3.** Kimi K3.1 Pro where decision and commitment attribution matters more than detail. DeepSeek V4.1 Flash as fallback when GLM fails twice. | GLM covered the most gold facts on the long transcript (30/158 vs 20 Kimi, 17 DeepSeek), won 7 of 8 blind pairwise comparisons, zero confirmed factual errors. Kimi alone separated personal resolutions from group decisions. DeepSeek is cheapest, under 10 s, and thinnest. |
| 2 | **One call by default.** Input under 30K tokens goes in whole. Thinking on, output budget at least 8K tokens, temperature 0. | 30K tokens is about 2.5 hours of speech (1 hour ≈ 10–12K tokens). A 4K output budget produced empty outputs. |
| 3 | **Plain ask, purpose in one sentence, length as a word cap.** The prompt is: *"Summarize this meeting for someone who missed it, in at most N words. Say plainly whether anything was actually decided, and list any commitments with who made them."* Caps: 200 words under 30 minutes, 300 up to an hour, 400 beyond. No named standards, no schema, no extract-first instruction in the summarizing call. | "Minutes" made the model transcribe (2,148 words). An extract-first instruction sent the model into a 16K-token reasoning loop with empty output. |
| 4 | **Structure is a second pass.** Action items with owners and decision lists come from a separate extraction over the finished summary plus the transcript, with an ideas-versus-decisions distinction and a one-paragraph meeting frame. A structured template never drives the main summary. | Templates in the main call cost coverage and triggered the failures in rule 3. |
| 5 | **Chunk only above 30K tokens**, with the corrected pipeline: a frame pass on the first chunk (who, what, was anything decided), per-chunk ledgers that separate ideas from decisions, a merge, then one write from the ledger with the same word cap. | Below 30K tokens chunking lost coverage (44 vs 57 gold facts) at 36x the output tokens. |
| 6 | **Guard the loop failure.** Empty output, or max-tokens hit with no answer: one retry (thinking off where the proxy honours it; it does not for GLM 5.3), then surface the error. Never a blank summary. | The reasoning loop in rule 3 ends as an empty answer; a silent blank looks like a finished job. |
| 7 | **Policy is per model pin.** When a pinned model changes, rerun the bench before changing prompts. | Every number above is for these three pins; a new pin is new evidence. |

## What an app does with it

- The shipped workflow or preset prompt uses the rule 3 text with the cap picked from the recording's length, and the model pin reads GLM 5.3 by default.
- Fallback order on failure: retry once (rule 6), then Kimi K3.1 Pro or DeepSeek V4.1 Flash per rule 1, then an error the owner can see.
- A summary of a released ~1-hour transcript is at or under its word cap, states whether anything was decided, names commitment owners, and is never blank.
- Action items and decision lists are a second call (rule 4), shown separately from the summary.

## Evidence

Archimedes' bench reports in Archimedes scratch, `sumbench/`: per-model outputs for both transcripts, the gold-fact judge sheets, the error checks and the pairwise results. Rerun them before touching a prompt or a pin (rule 7).
