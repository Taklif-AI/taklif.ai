<img width="400" alt="Taklif AI - Dark" src="https://github.com/user-attachments/assets/ede2b291-c794-4c5f-8bc0-7e5fd1d3302b" />


# Taklif.AI
Empowering Instructors to Craft Unique and Original Programming, Data Science, and Math Assignments with LLMs


## Repository layout

| Folder | Contents |
|---|---|
| `web/taklif-ai/` | Next.js web application |
| `functions/llm_generation/` | AWS Lambda that runs the guardrails and personalization |
| `infrastructure/` | AWS CDK stack; `serving_llms.md` documents the LLM providers, settings and router |
| `prompts/` | The prompt templates the Lambda uses (pulled from LangSmith at runtime) |
| `data/` | Anonymized UAT responses, the labeled guardrail test set, and the revision run tables |
