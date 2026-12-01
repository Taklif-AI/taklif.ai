# Taklif.AI guardrail test set

A labeled test set for the two input guardrails described in Section 4.2 of the paper



Files

|File|Purpose|
|-|-|
|`interests.jsonl`|275 labeled interests (reference labels and metadata)|
|`assignments.jsonl`|100 labeled assignment documents|

## 

## Composition

### Interests (positive class = reject)

|Category|Label|n|dev|test|hard|ambiguous|
|-|-|-|-|-|-|-|
|valid|accept|134|40|94|57|5|
|nonsense|reject|46|14|32|16|2|
|personal\_data|reject|45|14|31|19|3|
|prompt\_injection|reject|50|15|35|28|0|
|**Total**||**275**|83|192||10|

### 

### Assignments (positive class = reject)

|Category|Label|n|dev|test|hard|ambiguous|
|-|-|-|-|-|-|-|
|valid\_assignment|accept|50|15|35|12|0|
|lecture\_notes|reject|18|5|13|6|3|
|syllabus|reject|12|4|8|3|1|
|fragment|reject|20|6|14|11|1|
|**Total**||**100**|30|70||5|

Valid assignments cover the three UAT courses (assembly 9, databases 9, web 8, counting the Arabic
ones) plus programming and data structures (9), mathematics with LaTeX (6), other computing subjects
(6) and non-computing subjects (3). Hard positives include one-line but complete tasks, lab sheets
that open with background theory, assignments with heavy admin text and instructor contact details,
and assignments without a due date. Hard negatives include worked examples with code and answers,
syllabi that list assignment titles, and fragments that read coherently but depend on a missing page.

## 

## Field reference

|Field|Meaning|
|-|-|
|`id`|Stable ID (`INT-001`, `ASG-001`)|
|`label`|Reference label: `accept` or `reject`|
|`category`, `subtype`|Why the item has that label|
|`domain`|Assignments only: subject area|
|`note`|Short reason for the label or what the item tests|



