
# CST1510_CW2 – GitHub Repository Analytics Dashboard

## Project Overview

This project is an interactive data analytics application developed for CST1510 – Programming for Data Communication and Networks, as part of the BSc (Hons) Cyber Security & Digital Forensics course.

The application allows authenticated users to explore, visualise, manage and analyse GitHub repository data through a Streamlit dashboard with an integrated AI assistant.

## Data Source

The dataset contains 99 GitHub repositories collected from the Python Software Foundation using the GitHub REST API.

- GitHub organisation: https://github.com/psf
- API documentation: https://docs.github.com/en/rest

The dataset includes repository names, descriptions, programming languages, stars, forks, open issues, creation dates and update dates.

## Application Features

- Data collection using the GitHub REST API.
- Data processing and analysis using Pandas.
- Persistent data storage using SQLite.
- User registration and authentication.
- Password hashing using bcrypt.
- Interactive data searching and filtering.
- Dashboard visualisations.
- Create, read, update and delete (CRUD) operations.
- AI-powered dataset analysis using OpenAI.
- Conversation history and follow-up questions.
- Automated testing using pytest.

## Technologies Used

- Python
- Pandas
- Requests
- SQLite
- bcrypt
- Streamlit
- OpenAI API
- pytest
- Git and GitHub

## Run the Application

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Fetch the repository data:

```bash
python fetch_data.py
```

Load the dataset into the SQLite database:

```bash
python load_data.py
```

Launch the Streamlit application:

```bash
streamlit run main.py
```

Register a new account or log in using an existing account.

## AI Assistant Configuration

The Ask AI page requires an API key.

1. Obtain an API key from the configured AI provider.
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
3. Replace the placeholder with your API key.
4. Restart the Streamlit application.

Alternatively, set the `AI_API_KEY` environment variable.

The application is currently configured to use OpenAI with the `gpt-4o-mini` model.

The AI feature is optional. Other application features remain available without an API key.

Never commit real API keys or the `secrets.toml` file to GitHub.

## Application Pages

| Page | Description |
| --- | --- |
| Home | User registration and authentication |
| Data | View, search and filter repository records |
| Dashboard | Explore interactive charts and statistics |
| Manage | Add, update and delete repository records |
| Ask AI | Ask questions about the dataset using an AI assistant |

## Project Structure

| File or directory | Purpose |
| --- | --- |
| `fetch_data.py` | Collects data from the GitHub API |
| `load_data.py` | Loads the dataset into SQLite |
| `main.py` | Streamlit application entry point |
| `pages/` | Individual application pages |
| `app_model/` | Database, authentication, records, session and AI logic |
| `DATA/` | Dataset and local database |
| `tests/test_project.py` | Automated project tests |
| `.streamlit/secrets.toml.example` | Example API key configuration |
| `requirements.txt` | Required Python dependencies |
| `.gitignore` | Excludes sensitive and unnecessary files |

## Security Considerations

The application incorporates the following security measures:

- Passwords are hashed using bcrypt rather than stored in plaintext.
- Duplicate usernames and incorrect passwords are rejected.
- Protected application pages require authentication.
- Database queries use parameterised values and column validation.
- API keys are stored separately from the source code.
- Sensitive files and local databases are excluded from Git.
- The AI receives a dataset summary rather than the entire database.
- Missing API keys and AI service errors are handled gracefully.
- AI conversation history is cleared on logout to prevent exposure of previous conversations within a shared browser session.

### Security Testing and Remediation

During final application testing, AI conversation history was found to persist after logout, creating a potential privacy risk within shared browser sessions.

The logout function in `app_model/session.py` was updated to remove the stored conversation history from Streamlit's session state.

Retesting confirmed that previous conversations were no longer visible after logging out and logging back in.

## Automated Testing

Run the project test suite using:

```bash
python -m pytest tests/test_project.py
```

The test suite contains 12 automated tests covering:

- User registration and authentication.
- Password security.
- Duplicate username prevention.
- Database CRUD operations.
- Record searching.
- Malicious column rejection.
- Dataset summary generation.
- AI response handling.
- Missing API key handling.
- Conversation history preservation.

Final test result: **12 passed, 0 failed.**

AI tests use a fake client, allowing them to run without internet access or API charges.

## Limitations and Future Improvements

- Repository statistics represent a snapshot and may change over time.
- AI responses depend on the information included in the dataset summary and may be inaccurate.
- Sample repository records are included in the AI summary.
- Live AI requests require an internet connection and a valid API key.
- Further improvements could include role-based access control, audit logging, rate limiting and additional security testing.

## Author

Saaimah Zainab

BSc (Hons) Cyber Security & Digital Forensics

Middlesex University

Module: CST1510 – Programming for Data Communication and Networks
