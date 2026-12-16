"""
THE CHAT COMPLETIONS API
============================
Needs a real AI_API_KEY to actually call OpenAI - the shape below is
correct and current, but this file will print a clear message and stop if
no key is set, rather than fail with a confusing error.
Run:  python 01_the_chat_completions_api.py
"""

import os

api_key = os.environ.get("AI_API_KEY")
if api_key is None:
    print("No AI_API_KEY set - showing the code shape without calling it.")
    print("""
    from openai import OpenAI

    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a concise ops assistant."},
            {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."},
        ],
    )

    print(response.choices[0].message.content)
    """)
else:
    from openai import OpenAI

    # --- 1. Create the client once, with your key -----------------------
    client = OpenAI(api_key=api_key)

    # --- 2. messages is a list of {"role": ..., "content": ...} dicts ------
    # "system" sets the assistant's behaviour. "user" is the actual question.
    # "assistant" (not used here) would be a previous reply, for a conversation.

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a friendly cyber security analyst who explains technical information in simple terms and provides helpful recommendations."},
            {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."},
        ],
    )

    # --- 3. The reply text is nested - this exact path, every time -------

    print(response.choices[0].message.content)


# --- Same idea, three fields --------------------------------------------------
# Same client.chat.completions.create() call, three different user prompts.

dataset_prompt = "Summarise: 13 of 1200 rows are missing a value."       # AI / Data Science
log_prompt = "Explain in plain English: FAILED login from 10.0.0.5 x5." # Cyber Security
status_prompt = "Suggest a next step: srv-01 disk usage is at 92%."     # IT
print(dataset_prompt, "|", log_prompt, "|", status_prompt)


# --- TRY IT ------------------------------------------------------------------
# 1. If you have a key, set AI_API_KEY and run this file for real.

# Set AI_API_KEY securely in the terminal and ran the script
# using the gpt-4o-mini model.

# Actual AI response:
# Two out of five repositories have exceeded their limits.

# Result: PASS - the API request completed successfully
# and the response was displayed without exposing the API key.

# 2. Change the "system" message to describe a different assistant
#    personality and see how the reply's tone changes.

# Changed the system message from a concise operations
# assistant to a friendly cyber security analyst.

# Result: PASS - the response became more detailed,
# explanatory and included recommendations.

# The user prompt remained unchanged, demonstrating how
# the system role influences the assistant's behaviour.

# Limitation: The AI suggested possible causes without
# knowing the exact type of limit that was exceeded.
# AI-generated recommendations should therefore be verified.

# 3. Explain, in one sentence, what the "system" role is for, versus "user".

# The system role defines the assistant's behaviour,
# personality and response style, whereas the user role
# provides the actual question or task to be answered.
