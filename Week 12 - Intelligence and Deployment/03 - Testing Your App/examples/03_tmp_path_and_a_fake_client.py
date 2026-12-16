"""
TMP_PATH AND A FAKE CLIENT
==============================
Two tools for tests that must not touch real files or the real internet.
  tmp_path   a pytest feature: a new empty folder for each test, deleted afterwards.
  a fake     a small class that pretends to be the AI client and records what it was sent.
Run:  python -m pytest 03_tmp_path_and_a_fake_client.py -v
"""

import json


# --- the code being tested ---------------------------------------------------
def save_notes(path, notes):
    path.write_text(json.dumps(notes))


def load_notes(path):
    if not path.exists():
        return []
    return json.loads(path.read_text())


def ask(client, question):
    response = client.chat.completions.create(
        model="any-model", messages=[{"role": "user", "content": question}]
    )
    return response.choices[0].message.content


# --- the tests ---------------------------------------------------------------
def test_notes_are_saved_and_loaded(tmp_path):
    file = tmp_path / "notes.json"            # a file inside the temporary folder
    save_notes(file, ["buy milk"])
    assert load_notes(file) == ["buy milk"]


def test_missing_file_gives_an_empty_list(tmp_path):
    assert load_notes(tmp_path / "nothing_here.json") == []


class FakeClient:
    """Looks like the AI client, but never uses the internet."""

    def __init__(self):
        self.sent = None
        self.chat = self                       # so fake.chat.completions.create works
        self.completions = self

    def create(self, **kwargs):
        self.sent = kwargs["messages"]         # remember what we were asked
        message = type("Message", (), {"content": "fake answer"})()
        choice = type("Choice", (), {"message": message})()
        return type("Response", (), {"choices": [choice]})()


def test_ask_returns_the_reply_and_sends_the_question():
    fake = FakeClient()
    assert ask(fake, "Hello?") == "fake answer"
    assert fake.sent[-1]["content"] == "Hello?"


# --- TRY IT ------------------------------------------------------------------
# 1. Change "fake answer" in FakeClient and watch test_ask_returns_the_reply... fail.

# Initially, all three tests passed in 0.03s.
# Changed "fake answer" to "different answer" in FakeClient.
# The fake-client test raised an AssertionError because
# the actual response did not match the expected response.
# Result: 1 failed, 2 passed in 0.07s.
# Restored the original "fake answer" response.

# 2. Write a test that saves two notes and loads them back in the same order.

def test_two_notes_preserve_order(tmp_path):
    file = tmp_path / "notes.json"

    notes = [
        "Investigate suspicious login",
        "Review firewall logs"
    ]

    save_notes(file, notes)

    assert load_notes(file) == notes

# Added test_two_notes_preserve_order() to verify that
# two notes are saved and loaded in their original order.
# Final result: 4 passed in 0.04s.

# Security and critical evaluation:
# tmp_path isolates test files from real application data.
# FakeClient allows testing without internet access,
# API keys or API costs.
# However, simulated clients cannot verify whether
# the real external API is functioning correctly.
