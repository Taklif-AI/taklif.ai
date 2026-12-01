# Prompt templates

These are the prompt templates the LLM generation Lambda uses. At runtime they are pulled from LangSmith Hub by
identifier (`client.pull_prompt(...)`) and filled with `ChatPromptTemplate.format()`; the copies here are the
reference versions for the paper.

| File | LangSmith identifier | Used by | Variables |
|---|---|---|---|
| `interest-guardrails-prompt.txt` | `interest-guardrails-prompt` | input guardrail on the student interest (`utilites/guardrails.py`) | `{interest}` |
| `assignment-guardrails-prompt.txt` | `assignment-guardrails-prompt` | input guardrail on the assignment, **and** output guardrail on the generated assignment (`lambda_function.py`) | `{general_assignment}` |
| `personalize-assignment-prompt.txt` | `personalize-assignment-prompt` | personalization (`utilites/llm_gen_utils/assignment.py`) | `{general_assignment}`, `{interest}` |
| `simplify-assignment-prompt.txt` | `simplify-assignment-prompt` | simplification (`utilites/llm_gen_utils/simplify.py`) | `{assignment}`, `{interest}` |
| `pdf-ocr-prompt.txt` | `pdf-ocr-prompt` | parsing instruction for LlamaParse (`utilites/llm_ocr.py`) | none |

Double braces (`{{ }}`) are LangChain escapes and render as single literal braces. There is no separate
output-guardrail prompt: the output check reuses the assignment guardrail prompt on the model's reply.
