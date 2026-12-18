 <div align="center">

# COVID-19 Data Analysis and AI Dashboard

**A secure Streamlit application for exploring, managing and analysing global COVID-19 statistics with AI-assisted insights.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[GitHub Repository](https://github.com/noeljonah4-ctrl/CST1510_CW2) · [Report a Bug](https://github.com/noeljonah4-ctrl/CST1510_CW2/issues)


</div>

---

## About

This project was developed for CST1510 Coursework Two at Middlesex University. It allows users to explore country-level COVID-19 statistics, including reported cases, through an interactive dashboard and manage records in a SQLite database. The data comes from the [disease.sh COVID-19 countries API](https://disease.sh/v3/covid-19/countries), and users can ask questions through an AI assistant powered by Groq.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using Groq
- **External data** – fetched and loaded automatically from the disease.sh API and saved to `DATA/raw.csv`

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API (OpenAI-compatible Python client) |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/noeljonah4-ctrl/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
AI_API_KEY = "your-groq-api-key"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Use the record management functionality to add, edit or delete records.
4. Open the **Ask AI** page to ask questions about the data.


## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   └── ...              # Data dashboard, record management and Ask AI pages
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   ├── records.py       # CRUD functions for records
│   └── session.py       # Session and authentication checks
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── auth.py              # Week 9 authentication module
├── tests/
│   └── test_project.py  # Automated tests
├── requirements.txt
├── .gitignore
└── README.md
```

## Testing

Run the automated tests from the project directory:

```bash
python -m pytest
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Author

**Alito Jonah Noel** · Student ID: M01131199 · [GitHub](https://github.com/noeljonah4-ctrl)

BSc Cyber Security and Digital Forensics, Year 1.
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh – COVID-19 country statistics](https://disease.sh/v3/covid-19/countries)
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Groq powers the application’s AI assistant. ChatGPT was used to assist with preparing this README. Any additional AI assistance during development should be declared accurately.
