# Guardrail evaluation runs

Raw replies and summary of the full guardrail evaluation (interest, assignment and output guardrails)
on the labelled test sets in `data/guardrail_testset/` and `data/output_guardrail_testset/`.

- Prompts: the deployed templates in `prompts/` (`interest-guardrails-prompt.txt`, `assignment-guardrails-prompt.txt`). Output guardrail = assignment prompt applied to the generated reply.
- Models: via OpenRouter, temperature 1.0, max tokens 8000. Run date 2026-12-01.
- `results/<model>.jsonl`: one record per item with `requested_model`, `response_model`, `provider`, `usage`, `finish_reason`, the raw reply and the parsed decision.
- `FULL_SUMMARY.md`: accuracy, precision, recall and error counts per model and guardrail.

Synthetic or public test items only; no personal data is added by these runs.
