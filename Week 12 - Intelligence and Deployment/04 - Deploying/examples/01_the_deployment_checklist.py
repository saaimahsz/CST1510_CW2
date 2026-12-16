"""
THE DEPLOYMENT CHECKLIST
============================
Not code to run against a real service - the concrete steps, in order, and
the files a deployed app actually needs.
Run:  python 01_the_deployment_checklist.py
"""

# --- 1. requirements.txt - what the cloud needs to install --------------

REQUIREMENTS = ["streamlit", "pandas", "requests", "bcrypt", "openai"]
print("requirements.txt:")
for lib in REQUIREMENTS:
    print(" ", lib)
print()

# Without this file, the deployed app fails to even start - it has no way
# to know which libraries your code needs.


# --- 2. .gitignore - what must never reach a public repository -----------

GITIGNORE = ["*.db", ".streamlit/secrets.toml", "__pycache__/", ".pytest_cache/"]
print(".gitignore:")
for pattern in GITIGNORE:
    print(" ", pattern)
print()


# --- 3. The actual deployment steps, on Streamlit Community Cloud --------

STEPS = [
    "Push project/ to a GitHub repository (public, or connected to Cloud)",
    "Confirm requirements.txt lists every library you import",
    "Confirm .gitignore covers your .db file and secrets.toml",
    "Go to share.streamlit.io and connect the repository",
    "Paste your AI_API_KEY (if used) into the app's Secrets settings -"
    " never into a committed file",
    "You get a public URL - test it in a browser you are not logged into",
]
for i, step in enumerate(STEPS, 1):
    print(f"{i}. {step}")
print()


# --- 4. A final check before you call it done ---------------------------

FINAL_CHECKLIST = [
    "Does the app run with a completely fresh git clone, not just on your machine?",
    "Does logging out and back in still work on the deployed URL?",
    "Is the .db file actually absent from the repository (check on GitHub, not just locally)?",
    "Does the app still work if AI_API_KEY is not set at all?",
]
print("Before you call it done:")
for item in FINAL_CHECKLIST:
    print(" -", item)


# --- 5. Same idea, three fields ---------------------------------------------
# Same public URL, three teams who no longer need your laptop to use it.

print("A dataset console anyone on the team can open and use.")       # AI / Data Science
print("An incident console reachable by whoever is on call.")         # Cyber Security
print("A status dashboard live for the whole team, not just your laptop.")  # IT


# --- TRY IT ------------------------------------------------------------------
# 1. Write your own project's requirements.txt from what you actually import.

# Reviewed the actual imports in CST1510_CW2.
# Confirmed that requirements.txt contains:
# streamlit, pandas, requests, bcrypt and openai.
# OpenAI is retained for the upcoming AI integration.
# No additional dependencies are currently required.

# 2. Check your project's .gitignore against the GITIGNORE list above.

# Checked the project's .gitignore against the required patterns:
# *.db
# .streamlit/secrets.toml
# __pycache__/
# .pytest_cache/
# All four patterns are present.
# Verified that no currently tracked files match the ignore rules.
# No changes were required.

# 3. Explain, in one sentence, why "it works on my machine" is not the same
#    as "it works when deployed".

# An application that works locally may fail when deployed because
# the cloud environment may have different dependencies, file paths,
# configurations and access to credentials.

# DEPLOYMENT STATUS
# All four improved pre-flight checks passed.
# Actual cloud deployment and public URL testing are still pending.
