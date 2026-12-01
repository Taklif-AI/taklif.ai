import re

# The personalize/simplify prompts ask for {"assignment_title": "...", "assignment_content": "..."} but with
# Markdown and single-backslash LaTeX inside the strings, which is not valid JSON, so the reply is parsed
# with regular expressions instead of json.loads.
#
# The content is matched up to the LAST closing quote that is followed by the closing brace. The previous
# pattern, "assignment_content":\s*"(.*?)", stopped at the FIRST double quote inside the content, so any
# assignment containing a quoted string (PHP echo "...", SQL 'x' = "y", HTML attributes) was cut short.
# Text the model adds after the JSON object (for example "Hope this helps!") is ignored.
TITLE_RE = re.compile(r'"assignment_title"\s*:\s*"(.*?)"\s*,\s*"assignment_content"', re.DOTALL)
CONTENT_RE = re.compile(r'"assignment_content"\s*:\s*"(.*)"\s*,?\s*\}', re.DOTALL)
# fallback when the reply has no closing brace (for example, it hit the output token limit)
CONTENT_OPEN_RE = re.compile(r'"assignment_content"\s*:\s*"(.*)$', re.DOTALL)
# a stray closing quote left at the end of a reply without a brace (but not an escaped \")
TRAILING_QUOTE_RE = re.compile(r'(?<!\\)"\s*$')
FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$")


def extract_assignment(text: str):
    """Return (title, content) from the model reply, or (None, None) if no content field is found."""
    text = FENCE_RE.sub("", (text or "").strip())
    title_match = TITLE_RE.search(text)
    content_match = CONTENT_RE.search(text)
    if content_match:
        content = content_match.group(1)
    else:
        content_match = CONTENT_OPEN_RE.search(text)
        if not content_match:
            return None, None
        content = TRAILING_QUOTE_RE.sub("", content_match.group(1))
    content = content.replace('\\"', '"').strip()
    title = title_match.group(1).strip() if title_match else None
    return title, content
