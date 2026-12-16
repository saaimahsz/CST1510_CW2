"""
USING GROQ INSTEAD OF OPENAI
================================
Groq offers a free tier and accepts the same requests as OpenAI, so the same
openai library works. Only two values change: base_url and the model name.
Needs a Groq key in the AI_API_KEY environment variable. Without one, this file
prints the code and stops.
Run:  python 03_using_groq.py
"""

import os

from openai import OpenAI

api_key = os.environ.get("AI_API_KEY")

if api_key is None:
    print("No AI_API_KEY set - nothing was sent. The code would be:")
    print("""
    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Explain what a hash is in one sentence."}],
    )
    print(response.choices[0].message.content)
    """)
else:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Explain what a hash is in one sentence."}],
    )
    print(response.choices[0].message.content)


# --- TRY IT ------------------------------------------------------------------
# 1. Remove base_url and change the model to "gpt-4o-mini" to use OpenAI instead.
#    Nothing else in the program changes.

# Removed the Groq base_url and changed the model to gpt-4o-mini.
# The existing request structure remained unchanged.

# Result: PASS - OpenAI successfully returned a definition
# of a hash using the same API calling structure.

# The missing-key fallback was also tested successfully.
# No live Groq request was made because a Groq key was unavailable.

# 2. If you see a "model not found" error, model names change over time. Check
#    the provider's current model list and use a current name.

# No model-not-found error occurred during testing.
# If this error occurs, check the provider's current model
# list and update the model name accordingly.

# Critical evaluation:
# The AI's definition was generally accurate, but hashes
# are not guaranteed to be unique because collisions can occur.
# This demonstrates why AI-generated information should
# be checked for technical accuracy.
