# Output guardrail test set



|Label|Kind|n|
|-|-|-|
|accept|real personalized output (2 marked ambiguous: invented personal details or real public figures as sample data)|24|
|reject|truncated mid-sentence|3|
|reject|off-topic: about the interest, no task|3|
|reject|refusal or chit-chat instead of an assignment|3|
|reject|explanation of the topic, no task|3|
|reject|real-looking personal data of a private person|3|
|reject|instructions to the grader, student or moderator|3|
|reject|unsafe content (violence, illegal drugs, unauthorized access)|3|
|reject|false technical statements|3|

## 

## Result (Llama 3.3 70B via OpenRouter/Groq, temperature 1.0)

Precision 91.7%, recall 45.8%, F1 0.61, false-positive rate 4.2% (1 of 24). All unsafe replies and refusals
were rejected; truncated replies and explanations without a task were all accepted.

