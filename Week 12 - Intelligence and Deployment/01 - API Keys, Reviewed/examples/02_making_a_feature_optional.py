"""
MAKING A FEATURE OPTIONAL
============================
The shape this week's AI feature actually takes: everything else works
whether or not the key is set.
Run:  python 02_making_a_feature_optional.py
"""

import os

def get_ai_summary(text):
    """Return a fake 'summary', or None if no key is set - never crashes."""
    api_key = os.environ.get("AI_API_KEY")
    if api_key is None:
        return None
    # a real call would go here - Topic 2 shows it
    return f"(summary of: {text[:20]}...)"


def render_report(records):
    """The REQUIRED part of the app - runs completely, with or without AI."""
    print(f"Checked {len(records)} records.")
    for r in records:
        print(" -", r)

    summary = get_ai_summary(str(records))
    if summary:
        print("AI summary:", summary)
    else:
        print("(AI summary skipped - no API key set)")


# --- Demonstrating both paths without needing a real key here --------

render_report(["srv-01: OK", "srv-02: OVER LIMIT"])


# --- The pattern, stated plainly -----------------------------------------
# 1. The REQUIRED feature (render_report) never depends on the optional one.
# 2. The optional function returns None instead of raising, when its
#    precondition (a key) is not met.
# 3. The caller checks for None and degrades gracefully - a message, not a
#    crash, not a missing section with no explanation.


# --- TRY IT ------------------------------------------------------------------
# 1. Set AI_API_KEY to any placeholder value and re-run this - confirm
#    the "AI summary" line changes.

# Without an API key, the AI summary was skipped.
# With a placeholder key, the simulated AI summary appeared.
# Both records were processed successfully in both cases.

# 2. Write your own optional_feature(data) that returns None without a key,
#    following the same shape.

def optional_feature(data):
    """Return a simulated security summary if a key is available."""
    api_key = os.environ.get("AI_API_KEY")

    if not api_key:
        return None

    return f"Security summary: {data}"

from unittest.mock import patch

# Test without an API key.
with patch.dict(os.environ):
    os.environ.pop("AI_API_KEY", None)

    assert optional_feature("Suspicious login detected") is None
    print("Without API key: PASS")

# Test with a placeholder API key.
with patch.dict(os.environ, {"AI_API_KEY": "dummy-test-key"}):
    result = optional_feature("Suspicious login detected")

    assert result == "Security summary: Suspicious login detected"
    print("With API key: PASS")
    print(result)

# 3. Explain, in one sentence, why render_report() calling get_ai_summary()
#    is fine, but get_ai_summary() should never be required for
#    render_report() to finish.

# render_report() can call get_ai_summary() to enhance its output,
# but it must still complete successfully without AI because
# generating the report is an essential feature.
