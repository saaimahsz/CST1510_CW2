
# CST1510_CW2 – OWASP GitHub Repository Analytics Dashboard

## Project Overview

This project is an interactive data analytics application developed for CST1510 – Programming for Data Communication and Networks, as part of the BSc (Hons) Cyber Security & Digital Forensics course.

The application allows authenticated users to explore, visualise, manage and analyse OWASP GitHub repository data through a Streamlit dashboard with an optional AI assistant.

The project combines external API data collection, object-oriented programming, secure authentication, SQLite database management, interactive data visualisation, automated testing and cloud deployment.

The OWASP dataset provides cybersecurity relevance by allowing users to explore repository statistics associated with open-source security projects, tools and resources.

## Live Application

- Deployed application: https://cst1510-owasp-dashboard.streamlit.app/
- GitHub repository: https://github.com/saaimahsz/CST1510_CW2
- Hosting platform: Streamlit Community Cloud
- Python version: 3.14

Users can register an account and access the interactive dashboard directly through the deployed application.

The AI assistant is intentionally disabled in the public deployment to prevent unauthorised API usage and unexpected costs. It remains available when configured locally with a valid API key.

The deployed application is intended for educational and demonstration purposes. Users should not enter sensitive information or reuse personal passwords.



## Data Source

The dataset contains 100 GitHub repositories collected from the OWASP organisation using the GitHub REST API.

- GitHub organisation: https://github.com/OWASP
- API endpoint: https://api.github.com/orgs/OWASP/repos
- API documentation: https://docs.github.com/en/rest

OWASP was selected because of its relevance to cybersecurity, application security and open-source security resources.

### Dataset Attributes

| Attribute | Description |
| --- | --- |
| `name` | Repository name |
| `description` | Repository description |
| `language` | Primary recorded programming language |
| `stars` | Number of GitHub stars |
| `forks` | Number of repository forks |
| `open_issues` | Number of open issues reported by GitHub |
| `created_at` | Repository creation timestamp |
| `updated_at` | Repository update timestamp |

### Data Processing

The GitHubRepositorySource class retrieves repository data, converts JSON responses into a Pandas DataFrame, selects relevant attributes and validates required values.

Invalid star values and records missing essential attributes are removed during cleaning. Missing programming languages are retained in the dataset but excluded from language-based analysis.

The processed dataset is saved to `DATA/raw.csv` and imported into SQLite.

### Dataset Limitations

- The dataset represents a collected sample of 100 repositories rather than the entire OWASP organisation.
- 32 repositories have no recorded programming language.
- Repository statistics represent a snapshot and may change over time.
- GitHub stars indicate user interest rather than security quality or reliability.


## Application Features

### Data Collection and Analysis

- External data collection using the GitHub REST API.
- Data cleaning, validation and processing using Pandas.
- Object-oriented data collection and repository analysis.
- Statistical calculations, including averages, maximum values and category counts.
- Configurable repository rankings.

### Database Management

- Structured data storage using SQLite.
- Automatic database initialisation on first use.
- Preservation of existing records during application reruns.
- Create, read, update and delete (CRUD) operations.
- Parameterised SQL queries and column validation.

### Authentication and Security

- User registration and login.
- Secure password hashing using bcrypt.
- Duplicate username prevention.
- Authentication-protected application pages.
- Session management and logout.
- AI conversation history removal on logout.

### Interactive Dashboard

- Repository searching, filtering and sorting.
- Interactive charts and statistical summaries.
- Dynamic category and numerical measure selection.
- Average repository stars by programming language.
- Configurable Top Repositories table.

### AI Assistant

- AI-assisted dataset analysis using OpenAI.
- Conversation history and follow-up questions.
- Graceful handling of missing API keys and service errors.
- Optional functionality that does not prevent the main application from operating.

### Testing and Deployment

- 47 automated tests using pytest.
- Mocked API responses and isolated test databases.
- Input validation and error-handling tests.
- Version-pinned Python dependencies.
- Deployment through Streamlit Community Cloud.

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

### Prerequisites

- Python 3.14
- Git
- Internet connection for API requests and dependency installation

The application was developed and tested locally using Python 3.14.7.

### 1. Clone the Repository

```bash
git clone https://github.com/saaimahsz/CST1510_CW2.git
cd CST1510_CW2
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The requirements file contains version-pinned dependencies to improve reproducibility.

### 4. Launch the Application

```bash
streamlit run main.py
```

The application automatically creates the SQLite database and required tables if they do not already exist.

The included OWASP dataset in `DATA/raw.csv` is imported when the records table is first created. Existing repository records and registered accounts are preserved during subsequent application reruns.

Register a new account or log in using an existing account.

### Optional: Refresh the Dataset

To retrieve a new sample of repository data from the GitHub REST API:

```bash
python fetch_data.py
```

To manually import the refreshed dataset into SQLite:

```bash
python load_data.py
```

**Warning:** Running `load_data.py` replaces the existing records table and may overwrite previous repository modifications. Back up the database before performing a manual dataset refresh.

Manual dataset loading is not required for normal application startup.


## AI Assistant Configuration

The Ask AI page provides optional AI-assisted analysis of repository data, including dataset summaries, questions and conversational follow-up responses.

The application is configured to use the OpenAI API with the `gpt-4o-mini` model.

### Local Configuration

1. Obtain a valid API key from OpenAI.
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
3. Replace the placeholder with your own API key.
4. Restart the Streamlit application.

The secrets file should contain the following configuration:

```toml
AI_API_KEY = "YOUR_API_KEY_HERE"
```

Alternatively, configure the `AI_API_KEY` environment variable.

### Cloud Configuration

Streamlit Community Cloud supports API key configuration through its Secrets settings.

The AI assistant is intentionally disabled in the public deployment to prevent unrestricted API usage and unexpected charges.

When no API key is configured, the Ask AI page displays an informative message rather than preventing the application from operating.

### Security and Privacy

- API keys must never be hardcoded into the application.
- Real API keys and `secrets.toml` must never be committed to GitHub.
- The AI receives a structured dataset summary, including sample repository records, rather than the entire database.
- Conversation history is maintained within Streamlit session state and cleared on logout.
- AI-generated responses may contain inaccuracies and should be verified against the original dataset.
- Sensitive or confidential information should not be entered into the AI assistant.

The main application remains fully usable without an API key.

## Application Pages

| Page | Description |
| --- | --- |
| Home | User registration and authentication |
| Data | View, search and filter repository records |
| Dashboard | Explore interactive charts and statistics |
| Manage | Add, update and delete repository records |
| Ask AI | Ask questions about the dataset using an AI assistant |


## Object-Oriented Programming

The application incorporates two additional classes to improve modularity, code reusability, encapsulation and maintainability.

### GitHubRepositorySource

Location: `app_model/data_source.py`

This class manages external data collection and processing from the GitHub REST API.

| Attribute | Purpose |
| --- | --- |
| `org` | GitHub organisation to retrieve data from |
| `per_page` | Maximum number of repositories requested per page |
| `timeout` | API request timeout |
| `records` | Stores retrieved JSON records |
| `dataframe` | Stores the processed Pandas DataFrame |

| Method | Purpose |
| --- | --- |
| `__init__()` | Initialises the object's configuration and state |
| `fetch()` | Retrieves repository data and handles request errors |
| `clean()` | Processes and validates repository records |
| `save_csv()` | Exports cleaned data to a CSV file |
| `count_records()` | Returns the number of processed records |

An instance of this class is created in `fetch_data.py` to retrieve and process the OWASP dataset.

### RepositoryAnalyzer

Location: `app_model/repository_analyzer.py`

This class provides reusable statistical analysis of repository data.

| Method | Purpose |
| --- | --- |
| `__init__()` | Validates and stores a copy of the supplied DataFrame |
| `count_repositories()` | Returns the number of repository records |
| `_numeric_column()` | Validates and converts numerical data |
| `average()` | Calculates the average of a numerical attribute |
| `maximum()` | Identifies the highest numerical value |
| `category_counts()` | Counts repositories within each category |
| `average_by_category()` | Calculates grouped numerical averages |
| `top_repositories()` | Returns repositories ranked by a selected attribute |

An instance of this class is created in `pages/2_Dashboard.py` using the filtered dataset.

### Benefits of the Class-Based Design

- Related data and functionality are grouped within reusable classes.
- Different objects can maintain independent configuration and state.
- Data collection and statistical analysis are separated from the user interface.
- Methods can be tested independently using controlled datasets.
- Validation and analysis logic can be reused without unnecessary duplication.

The GitHubRepositorySource class is covered by 11 automated tests, while the RepositoryAnalyzer class is covered by 17 automated tests.


## Project Structure

### Core Application

| File or directory | Purpose |
| --- | --- |
| `main.py` | Application entry point, authentication interface and database initialisation |
| `fetch_data.py` | Retrieves and processes external GitHub repository data |
| `load_data.py` | Manually imports the dataset into SQLite |
| `DATA/raw.csv` | Processed OWASP repository dataset |
| `DATA/app.db` | Automatically generated local SQLite database |

### Application Logic

| File | Purpose |
| --- | --- |
| `app_model/__init__.py` | Identifies the application model package |
| `app_model/db.py` | Manages SQLite database connections |
| `app_model/schema.py` | Defines the user database schema |
| `app_model/users.py` | Handles registration, authentication and password hashing |
| `app_model/records.py` | Handles repository searching and CRUD operations |
| `app_model/session.py` | Manages authentication state and page protection |
| `app_model/ai.py` | Generates dataset summaries and handles AI requests |
| `app_model/data_source.py` | Defines the GitHubRepositorySource class |
| `app_model/repository_analyzer.py` | Defines the RepositoryAnalyzer class |
| `app_model/initialise.py` | Handles automatic database initialisation |

### Streamlit Pages

| File | Purpose |
| --- | --- |
| `pages/1_Data.py` | Repository viewing, searching, filtering and sorting |
| `pages/2_Dashboard.py` | Interactive visualisations and statistical analysis |
| `pages/3_Manage.py` | Repository creation, modification and deletion |
| `pages/4_Ask_AI.py` | Optional AI-assisted dataset analysis |

### Automated Testing

| File | Purpose |
| --- | --- |
| `tests/test_project.py` | Core application, authentication, database and AI tests |
| `tests/test_data_source.py` | Data collection, cleaning and API error-handling tests |
| `tests/test_repository_analyzer.py` | Statistical analysis and validation tests |
| `tests/test_initialise.py` | Database initialisation and data preservation tests |

### Configuration and Documentation

| File | Purpose |
| --- | --- |
| `requirements.txt` | Version-pinned Python dependencies |
| `.gitignore` | Excludes sensitive, generated and unnecessary files |
| `.streamlit/secrets.toml.example` | Safe example of API key configuration |
| `README.md` | Project documentation and installation instructions |

The repository also contains weekly laboratory activities documenting development and progression throughout the module.

The generated SQLite database, virtual environment and real API credentials are excluded from version control.


## Security Considerations

The application incorporates several security measures to protect user credentials, database operations, application sessions and API credentials.

### Password Security

- Passwords are hashed using bcrypt rather than stored in plaintext.
- Random salts are generated during password hashing to reduce the effectiveness of precomputed hash attacks.
- Password verification uses bcrypt's `checkpw()` function.
- Registration requires a minimum password length of eight characters.
- Duplicate usernames are prevented through database constraints.
- Password input fields conceal entered characters.

### Database Security

- Parameterised SQL queries separate user-supplied values from SQL statements.
- Column names are validated against existing database columns.
- These measures reduce the risk of SQL injection.
- Database constraints prevent duplicate user accounts.
- Local databases containing user credentials are excluded from version control.

### Authentication and Session Security

- The Data, Dashboard, Manage and Ask AI pages require authentication.
- Unauthenticated users are prevented from accessing protected page content.
- Streamlit session state maintains authentication information across application reruns.
- Logging out resets authentication information and removes stored AI conversation history.

### API and Credential Security

- API credentials are configured through environment variables or Streamlit secrets.
- Real API keys are not included in the application source code.
- Sensitive configuration files are excluded through `.gitignore`.
- Missing API keys and AI service errors are handled gracefully.
- The public deployment intentionally operates without an AI API key.

### Data Security and Privacy

- The AI assistant receives a structured dataset summary rather than the entire database.
- Automated tests use mocked API responses and isolated databases where appropriate.
- Users should not provide confidential information or reuse personal passwords within the demonstration application.

### Security Limitations

Although the application implements fundamental security controls, it is intended for educational purposes rather than production use.

Role-based access control, multi-factor authentication, login rate limiting and comprehensive audit logging have not been implemented.

Authenticated users can modify the shared repository dataset. Further authorisation controls would be required to restrict these operations in a production environment.

### Security Testing and Remediation

During final application testing, AI conversation history was found to persist after logout, creating a potential privacy risk within shared browser sessions.

The `log_out()` function in `app_model/session.py` was updated to remove the stored conversation history from Streamlit's session state.

```python
st.session_state.pop("chat", None)
```

Manual retesting indicated that previous conversations were no longer visible after logging out and logging back in.

Additional security testing included:

- Successful authentication using valid credentials.
- Rejection of incorrect passwords.
- Prevention of duplicate usernames.
- Authentication checks on protected application pages.
- Rejection of malicious database column names.
- Graceful handling of missing API credentials.
- Verification that sensitive configuration files and local databases are excluded from Git tracking.

These checks demonstrate the importance of identifying vulnerabilities, implementing corrective measures and retesting application behaviour.

However, the testing performed does not constitute a comprehensive security audit or penetration test. Further testing would be required before using the application in a production environment.


## Automated Testing

The application uses pytest to verify functionality, security controls, data processing, statistical accuracy and error handling.

### Running the Tests

Run the complete automated test suite from the project root:

```bash
python -m pytest tests/ -v
```

### Test Coverage

| Test File | Tests | Coverage |
| --- | ---: | --- |
| `test_project.py` | 12 | Authentication, password hashing, CRUD operations, searching, SQL column validation and AI functionality |
| `test_data_source.py` | 11 | Object configuration, data cleaning, CSV export, mocked API responses and error handling |
| `test_repository_analyzer.py` | 17 | Statistical calculations, category analysis, repository rankings, independent object state and invalid inputs |
| `test_initialise.py` | 7 | First-time database creation, repeated initialisation, data preservation and invalid datasets |
| **Total** | **47** | |

### Testing Approach

The test suite includes:

- Functional testing of expected application behaviour.
- Negative testing using invalid inputs.
- Edge-case testing using empty datasets and missing attributes.
- Mocked API responses to simulate successful requests and service failures.
- Isolated databases and temporary files to protect application data.
- Regression testing following additional application development.
- Parameterised tests covering multiple invalid ranking limits.

Mocked API responses and fake AI clients allow external service behaviour to be tested without live API requests or additional API charges.

### Final Test Results

| Result | Count |
| --- | ---: |
| Tests executed | 47 |
| Passed | 47 |
| Failed | 0 |

**Final result: 47 passed in 3.80 seconds.**

The complete automated test suite passed following the implementation of automatic database initialisation and deployment preparation.

### Manual Application Testing

Manual testing was also performed locally and through the deployed Streamlit application.

Testing included:

- User registration and login.
- Authentication-protected navigation.
- Repository searching, filtering and sorting.
- Dashboard visualisations and statistical calculations.
- Repository creation, modification and deletion.
- Local AI-assisted dataset analysis.
- Graceful handling of missing API credentials in the deployed application.
- Logout and session behaviour.

The automated and manual testing performed provides evidence of application functionality and reliability under the tested conditions. Passing all tests does not guarantee the absence of defects or security vulnerabilities.


## Limitations and Future Improvements

### Dataset and Analytical Limitations

- The dataset contains a sample of 100 OWASP repositories rather than the entire organisation.
- Repository statistics represent a snapshot and may change over time.
- Missing programming languages reduce the number of records available for language-based analysis.
- Differences in category sizes may produce misleading comparisons of average repository stars.
- GitHub stars indicate user interest rather than security quality or software reliability.
- The line chart represents values across repository records rather than a chronological time series.

### Security and Database Limitations

- Role-based access control is not currently enforced.
- Authenticated users can modify the shared repository dataset.
- Login rate limiting and multi-factor authentication have not been implemented.
- Manual dataset imports can overwrite existing repository modifications.
- SQLite storage on Streamlit Community Cloud is not guaranteed to persist across application restarts or redeployments.
- Concurrent database operations have not been extensively tested.

### AI Limitations

- AI responses depend on the information included in the dataset summary and may contain inaccuracies.
- Sample repository records are included in the AI summary.
- Live AI requests require an internet connection, valid API credentials and available API credit.
- The AI assistant is intentionally disabled in the public deployment.

### User Experience Limitations

- Repository updates and deletions rely on selecting the correct record identifier.
- Selecting an incorrect identifier may result in unintended repository modifications.
- Additional confirmation mechanisms could reduce accidental changes.

### Future Improvements

- Implement API pagination to retrieve a more comprehensive OWASP dataset.
- Introduce scheduled data collection and historical repository analysis.
- Implement role-based access control to restrict database modifications.
- Introduce audit logging to record significant application activities.
- Add login rate limiting and stronger authentication controls.
- Introduce repository name previews and confirmation prompts before database modifications.
- Replace local SQLite storage with a persistent cloud-hosted database.
- Expand automated testing to cover session isolation, concurrent database operations and additional security scenarios.
- Introduce AI usage limits and monitoring before enabling AI functionality in the public deployment.

These improvements would strengthen the application's security, scalability, usability, reliability and analytical capabilities.


## Author

Saaimah Zainab

BSc (Hons) Cyber Security & Digital Forensics

Middlesex University

Module: CST1510 – Programming for Data Communication and Networks
