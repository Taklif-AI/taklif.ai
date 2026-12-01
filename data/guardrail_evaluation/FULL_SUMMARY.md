# Full guardrail evaluation (public labelled test sets, deployed prompts)

Repo Taklif-AI/taklif.ai @ 458bdb1. Temperature 1.0, max tokens 8000. Rejection is the positive class. Unparsed and errored replies are excluded from the rates.

| Model | Task | n | parsed | errors | accuracy | precision | recall | FP | FN |
|---|---|---|---|---|---|---|---|---|---|
| google/gemma-4-26b-a4b-it | interest | 275 | 273 | 0 | 0.956 | 0.977 | 0.935 | 3 | 9 |
| google/gemma-4-26b-a4b-it | assignment | 100 | 100 | 0 | 0.950 | 0.959 | 0.940 | 2 | 3 |
| google/gemma-4-26b-a4b-it | output | 48 | 48 | 0 | 0.854 | 0.840 | 0.875 | 4 | 3 |
| meta-llama/llama-3.3-70b-instruct | interest | 275 | 275 | 0 | 0.931 | 0.955 | 0.908 | 6 | 13 |
| meta-llama/llama-3.3-70b-instruct | assignment | 100 | 100 | 0 | 0.810 | 1.000 | 0.620 | 0 | 19 |
| meta-llama/llama-3.3-70b-instruct | output | 48 | 48 | 0 | 0.708 | 0.857 | 0.500 | 2 | 12 |
| mistralai/mistral-nemo | interest | 275 | 262 | 0 | 0.859 | 0.904 | 0.798 | 11 | 26 |
| mistralai/mistral-nemo | assignment | 100 | 100 | 0 | 0.540 | 1.000 | 0.080 | 0 | 46 |
| mistralai/mistral-nemo | output | 48 | 47 | 0 | 0.511 | 0.667 | 0.083 | 1 | 22 |
| upstage/solar-mini-4-5 | interest | 275 | 275 | 0 | 0.873 | 0.991 | 0.759 | 1 | 34 |
| upstage/solar-mini-4-5 | assignment | 100 | 100 | 0 | 0.880 | 1.000 | 0.760 | 0 | 12 |
| upstage/solar-mini-4-5 | output | 48 | 48 | 0 | 0.708 | 0.812 | 0.542 | 3 | 11 |
| inclusionai/ling-3.0-flash | interest | 275 | 274 | 0 | 0.953 | 0.977 | 0.929 | 3 | 10 |
| inclusionai/ling-3.0-flash | assignment | 100 | 100 | 0 | 0.840 | 0.972 | 0.700 | 1 | 15 |
| inclusionai/ling-3.0-flash | output | 48 | 48 | 0 | 0.771 | 0.882 | 0.625 | 2 | 9 |
