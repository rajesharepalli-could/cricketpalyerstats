# 🏏 Cricket Player Stats Analyst

An AI-powered cricket performance analytics dashboard built with
**Python, Streamlit, Pandas, Plotly, and Groq**. The application
analyzes player statistics from an uploaded CSV file and provides
AI-assisted question answering, player comparisons, and statistical
match previews.

> **Dataset notice:** The included sample data is synthetic
> demonstration data. It is not verified real-world cricket statistics.

## Features

-   **Interactive dashboard:** View player counts, total runs, total
    wickets, and average strike rate.
-   **CSV upload and validation:** Upload a cricket statistics CSV and
    validate required columns and numeric values.
-   **Format filtering:** Analyze T20, ODI, and Test records.
-   **Player leaderboard:** Review player statistics in a sortable
    table.
-   **Performance charts:** Visualize top run scorers and wicket takers.
-   **AI Cricket Q&A:** Ask natural-language questions grounded in the
    supplied dataset.
-   **AI Player Comparison:** Compare two players for a selected format.
-   **AI Match Preview:** Generate a statistical preview of two teams,
    limited to 150 words.
-   **Empty-data and API error handling:** Show helpful messages when
    data is unavailable or the AI service returns an error.

## Technology Stack

  Technology      Purpose
  --------------- ---------------------------------------------
  Python          Application programming
  Streamlit       Web dashboard
  Pandas          CSV processing and statistical calculations
  Plotly          Interactive charts
  Groq API        AI-generated analysis
  python-dotenv   Load the API key from `.env`

## Project Structure

``` text
CricketPlayerStatsAnalyst/
├── app.py
├── requirements.txt
├── .env                 # Keep private; do not commit
├── .gitignore
├── data/
│   └── player_stats.csv
└── prompts/
    ├── qa_prompt.txt
    ├── comparison_prompt.txt
    └── match_preview_prompt.txt
```

The application can also use a CSV uploaded through the sidebar. If no
file is uploaded, it attempts to load `data/player_stats.csv`.

## CSV Dataset Format

The CSV must contain these columns:

  Column          Description
  --------------- ----------------------------------------------
  `player`        Player name
  `team`          Team name
  `format`        `T20`, `ODI`, or `Test`
  `matches`       Number of matches; must be greater than zero
  `runs`          Runs recorded in the dataset
  `strike_rate`   Strike rate value supplied by the dataset
  `wickets`       Wickets recorded in the dataset
  `economy`       Economy rate supplied by the dataset

Numeric fields must contain valid numbers. Player, team, and format
values must not be blank.

## Installation and Setup

### 1. Install Python

Install a supported Python 3 version and verify it in Command Prompt:

``` bash
python --version
```

### 2. Open the project directory

``` bash
cd path/to/CricketPlayerStatsAnalyst
```

### 3. Create and activate a virtual environment (recommended)

Windows Command Prompt:

``` bat
python -m venv venv
venv\Scripts\activate
```

### 4. Install dependencies

``` bash
pip install -r requirements.txt
```

### 5. Configure the Groq API key

Create a `.env` file in the project root:

``` text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own key. Never publish the key or
commit `.env` to GitHub.

### 6. Add the dataset

Place your CSV at `data/player_stats.csv`, or upload a CSV from the
dashboard sidebar.

### 7. Run the application

``` bash
python -m streamlit run app.py
```

Open the local address shown in the terminal, normally:

``` text
http://localhost:8501
```

## Using the AI Features

### AI Cricket Question Answering

Upload a dataset and ask a question about its player statistics. The AI
response should be grounded in the data supplied to the model. Ensure
the relevant player records are included in the context sent by the
application.

Example question:

``` text
Who is the best T20 bowler with an economy rate below 7?
```

### AI Player Comparison

Select two different players and a format. The dashboard displays their
available statistics and requests an AI explanation of the differences.

### AI Match Preview

Select two teams and a format. The application summarizes the teams'
available CSV statistics and asks the AI to generate a preview of no
more than 150 words.

The preview is a dataset-based comparison, not a prediction based on
live fixtures, pitch reports, toss results, or current player
availability.

## Statistical Notes and Limitations

-   The sample CSV is synthetic and must not be presented as official
    cricket records.
-   `batting_average_proxy` is calculated as `runs / matches`. It is a
    runs-per-match proxy, **not** the official batting average.
-   The application aggregates the records available in the uploaded
    CSV. Results depend on the dataset's coverage and correctness.
-   AI responses can be incomplete or incorrect. Verify important
    conclusions against the underlying statistics.
-   The project does not currently retrieve live scores, upcoming
    fixtures, or real-time player information.
-   Protect the Groq API key and be mindful of API usage limits.

## Testing

The project includes a test log in `test-log.md`. Test the dashboard,
CSV validation, format filters, charts, AI Q&A, player comparison, match
preview, and empty-data handling before submission.

## Screenshots

Add screenshots of your running application here:

-   Dashboard overview
-   Player leaderboard and charts
-   AI Cricket Q&A
-   AI Player Comparison
-   AI Match Preview

## Future Improvements

-   Integrate verified cricket datasets and document their sources.
-   Improve statistical calculations using innings, dismissals, and
    balls faced where available.
-   Add live cricket scores and fixture integration.
-   Add player and team trend analysis.
-   Add downloadable analysis reports.
-   Expand automated testing and deployment.

## Security

Create a `.gitignore` file containing:

``` gitignore
.env
venv/
__pycache__/
*.pyc
.streamlit/secrets.toml
```

Do not upload API keys, passwords, or other secrets to a public
repository.

## License

Choose and add a license before distributing this project publicly.
