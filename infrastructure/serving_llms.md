# LLM provider configuration

The Lambda reads its model list at runtime from the DynamoDB table `<ENV\_NAME>-ServingLLMs`
(`functions/llm\_generation/utilites/llm\_load\_balancer.py`). Each item has a `task` (`personalization`,
`simplification` or `guardrails`), a `model\_name` alias, and `litellm\_params` that are passed unchanged to a
LiteLLM `Router`. API keys live only in that table and are not reproduced here.

## 

## Deployments used for the paper (2025)

|Provider|LiteLLM model string|Notes|
|-|-|-|
|Groq|`groq/llama-3.3-70b-versatile`|Groq shut this endpoint down on 16 Aug 2026|
|Together AI|`together\_ai/meta-llama/Llama-3.3-70B-Instruct-Turbo`||

## 

## Generation settings

|Setting|Groq (documented default)|Together AI|
|-|-|-|
|temperature|1|not documented|
|top\_p|1|not documented|
|max output tokens|not set (model limit)|not set (model limit)|
|frequency / presence penalty|0|not documented|

Source: Groq API reference, "Create chat completion" (`temperature`, `top\_p`: "Defaults to 1");
Together AI chat-completions reference (no defaults stated). Pages checked 30 Nov 2026.

## 

## Router settings (`setup\_router`)

|Setting|Value|
|-|-|
|routing strategy|`usage-based-routing-v2` (spreads requests by tokens/requests per minute)|
|primary deployment|chosen at random per request|
|fallbacks|every other deployment of the same task|
|retries|3, at least 5 s apart|
|cooldown|a deployment that fails more than once in a minute is skipped for 100 s|
|pre-call checks|context-window check enabled|



