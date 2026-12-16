"""
A PRE-FLIGHT CHECK SCRIPT
=============================
A real, runnable script that checks a project folder is actually ready to
deploy - catching the mistakes from the Common Mistakes table before
Streamlit Cloud does.
Run:  python 02_a_preflight_check_script.py <path-to-your-project>
"""

import os
import sys
import subprocess


def check_requirements_txt(project_dir):
    """True if requirements.txt exists and is not empty."""
    path = os.path.join(project_dir, "requirements.txt")
    return os.path.exists(path) and os.path.getsize(path) > 0


def check_gitignore_covers(project_dir, patterns):
    """True if .gitignore exists and contains every pattern given."""
    path = os.path.join(project_dir, ".gitignore")
    if not os.path.exists(path):
        return False
    with open(path) as f:
        contents = f.read()
    return all(pattern in contents for pattern in patterns)


def check_no_db_committed(project_dir):
    """Check that no database files are tracked by Git."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "--", "*.db"],
            cwd=project_dir,
            capture_output=True,
            text=True,
            check=True
        )

        return not result.stdout.strip()

    except (subprocess.CalledProcessError, FileNotFoundError):
        # Fall back to checking local files if Git is unavailable.
        return not any(
            filename.endswith(".db")
            for filename in os.listdir(project_dir)
        )

def check_no_secrets_committed(project_dir):
    """Check that no secrets.toml files are tracked by Git."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "--", "secrets.toml", "**/secrets.toml"],
            cwd=project_dir,
            capture_output=True,
            text=True,
            check=True
        )

        return not result.stdout.strip()

    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def run_preflight(project_dir):
    """Run every check and print a clear pass/fail report."""
    checks = {
        "requirements.txt present and non-empty": check_requirements_txt(project_dir),
        ".gitignore covers *.db and secrets": check_gitignore_covers(
            project_dir, ["*.db", "secrets.toml"]
        ),
        "no .db files tracked by Git (local check if Git unavailable)": check_no_db_committed(project_dir),
        "no secrets.toml files tracked by Git": check_no_secrets_committed(project_dir), 
    }

    all_passed = True
    for name, passed in checks.items():
        mark = "PASS" if passed else "FAIL"
        print(f"[{mark}] {name}")
        if not passed:
            all_passed = False

    return all_passed


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    ok = run_preflight(target)
    print()
    print("Ready to deploy." if ok else "Fix the FAILs above before deploying.")


# --- TRY IT ------------------------------------------------------------------
# 1. Run this against a folder you make up on the spot, missing everything -
#    confirm every check correctly fails.

# Created an isolated test folder with missing configuration files.
# Deliberately tracked a dummy database in a temporary Git repository.
# Result: all three checks failed as expected.

# 2. Add the missing files (requirements.txt, .gitignore) and re-run until
#    everything passes.

# Created a non-empty requirements.txt and a suitable .gitignore.
# Removed the dummy database from Git's index.
# Result: all three checks passed.

# 3. Add a fourth check of your own - e.g. that a README.md exists.

# Added a fourth check to detect tracked secrets.toml files.
# Deliberately tracked a file containing a dummy API key.
# The fourth check correctly failed.
# Removed the dummy secrets file from Git's index.
# Final result: all four checks passed.

# ADDITIONAL IMPROVEMENT
# Improved the original database check to inspect Git's tracked files
# rather than simply detecting local database files.
# This preserves the eight Week 10 practice databases while
# preventing tracked database files from passing the check.

# SECURITY LIMITATIONS
# The checks inspect currently tracked files, not Git history.
# Passing all checks does not guarantee successful deployment.
# All security simulations used dummy files and credentials.
