# COVID-19 Data Analysis and AI Dashboard

## Project Overview

This project is a Python-based web application that allows users
to explore, analyse and manage global COVID-19 data.

The application is designed for students, researchers and individuals
interested in understanding COVID-19 statistics across different
countries and continents.

It combines database management, user authentication, interactive
data visualisation and artificial intelligence.

## Data Source

The COVID-19 dataset is obtained from the disease.sh API.

https://disease.sh/v3/covid-19/countries

The dataset includes information about countries, continents,
confirmed cases, deaths, recoveries, tests, population and active cases.

## Features

- User registration and login
- Password hashing using bcrypt
- SQLite database storage
- Data searching and sorting
- Interactive filtering
- Statistical dashboard
- Bar charts and line charts
- Adding, editing and deleting records
- AI-powered questions and answers using Groq
- Session management and logout

## Technologies Used

- Python
- Streamlit
- SQLite
- Pandas
- Requests
- Bcrypt
- OpenAI Python library
- Groq API

## How to Run the Application

### 1. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 2. Fetch the COVID-19 dataset

```bash
python fetch_data.py
```

### 3. Load the dataset into SQLite

```bash
python load_data.py
```

### 4. Launch the application

```bash
python -m streamlit run main.py
```

Register a new account and log in to access the application.

## AI Assistant Configuration

To enable the Ask AI feature:

1. Obtain an API key from https://console.groq.com.
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
3. Add your API key using the following format.

```toml
AI_API_KEY = "your-api-key-here"
```

4. Restart the application.

The private secrets.toml file is excluded from GitHub using .gitignore.

## Project Structure

| File | Purpose |
|---|---|
| fetch_data.py | Retrieves COVID-19 data from the API |
| load_data.py | Loads data into the SQLite database |
| main.py | Handles registration and login |
| app_model/db.py | Manages database connections |
| app_model/schema.py | Creates database tables |
| app_model/users.py | Handles user authentication |
| app_model/records.py | Manages database records |
| app_model/session.py | Manages login sessions |
| app_model/ai.py | Handles AI integration and data summaries |
| pages/1_Data.py | Displays, searches and filters records |
| pages/2_Dashboard.py | Displays statistics and charts |
| pages/3_Manage.py | Adds, edits and deletes records |
| pages/4_Ask_AI.py | Provides the AI chat interface |
| requirements.txt | Lists required Python libraries |

## Security Features

- Passwords are hashed using bcrypt.
- Protected pages require authentication.
- API keys are stored separately from the source code.
- Login sessions are managed using Streamlit session state.
- The local database is excluded from GitHub.
## Testing

The application includes 11 automated tests using the pytest
framework. These tests verify authentication, database operations,
input validation and AI functionality.

### Running the tests

Open the terminal inside the project folder and execute:

```bash
python -m pytest tests/test_project.py -v
```

### Test Results

| Test | Result |
|---|---|
| User registration and login | PASS |
| Incorrect password rejection | PASS |
| Duplicate username rejection | PASS |
| Password storage verification | PASS |
| Add, update and delete records | PASS |
| Search for an existing record | PASS |
| Invalid database column rejection | PASS |
| AI summary rows and columns | PASS |
| AI category counting | PASS |
| AI question and response handling | PASS |
| Missing API key handling | PASS |

### Results Summary

- Total tests: 11
- Tests passed: 11
- Tests failed: 0
- Execution time: 3.17 seconds
- Success rate: 100%

The automated tests use temporary SQLite databases and a simulated
AI client, allowing testing without an internet connection or
a live API key.

The automated tests are based on the CST1510 Week 12 laboratory
materials.
## Author

Alito Jonah Noel

BSc Cyber Security and Digital Forensics

Middlesex University Mauritius

Module – CST1510

Coursework 2