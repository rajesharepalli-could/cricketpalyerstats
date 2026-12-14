import os
import json
import re
import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
from groq import Groq

# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Cricket Player Stats Analyst",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# =====================================================
# DARK STADIUM THEME - HIGH CONTRAST
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        /* Real cricket stadium photo with a dark overlay for readable text */
        background-image:
            linear-gradient(
                180deg,
                rgba(3, 8, 16, 0.76) 0%,
                rgba(3, 10, 18, 0.84) 55%,
                rgba(2, 14, 10, 0.88) 100%
            ),
            url("https://images.unsplash.com/photo-1791965081847-e42fc259f7d6?auto=format&fit=crop&w=2400&q=85");
        background-size: cover;
        background-position: center center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-color: #050b13;
        color: #ffffff !important;
    }

    [data-testid="stAppViewContainer"] {
        background: transparent !important;
    }

    [data-testid="stMain"] {
        background: transparent !important;
    }

    [data-testid="stHeader"] { background: rgba(3,8,15,.92); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #07131f, #0b211f);
        border-right: 1px solid #276b4b;
    }

    .block-container { padding-top: 2rem; padding-bottom: 3rem; }

    /* Strong, consistent text contrast */
    html, body, [class*="css"], p, span, label, li,
    .stMarkdown, [data-testid="stMarkdownContainer"],
    [data-testid="stCaptionContainer"], .stCaption {
        color: #f4f7fb !important;
    }

    h1, h2, h3, h4, h5 {
        color: #ffffff !important;
        text-shadow: 0 1px 12px rgba(0,0,0,.55);
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: rgba(7,22,30,.96) !important;
        border: 1px solid #28784f !important;
        border-radius: 14px;
        padding: 15px;
    }
    [data-testid="stMetricLabel"] { color: #d6e2eb !important; }
    [data-testid="stMetricValue"] { color: #75ffad !important; }

    /* Dark alert boxes: prevent pale backgrounds with pale text */
    [data-testid="stAlert"],
    [data-testid="stNotification"],
    [data-testid="stStatusWidget"] {
        background: #102832 !important;
        color: #ffffff !important;
        border: 1px solid #347b5c !important;
        border-radius: 12px !important;
    }
    [data-testid="stAlert"] *,
    [data-testid="stNotification"] *,
    [data-testid="stStatusWidget"] * {
        color: #ffffff !important;
    }

    /* Upload area and upload button */
    [data-testid="stFileUploader"] {
        background: rgba(8,24,32,.96) !important;
        border: 1px solid #347b5c !important;
        border-radius: 12px !important;
        padding: 10px !important;
    }
    [data-testid="stFileUploader"] *,
    [data-testid="stFileUploaderDropzone"] * {
        color: #f4f7fb !important;
    }
    [data-testid="stFileUploader"] button {
        background: #176b45 !important;
        color: #ffffff !important;
        border: 1px solid #69d99a !important;
    }

    /* Selects: light input surface with dark readable text */
    [data-baseweb="select"] > div {
        background: #f5f7fa !important;
        border: 1px solid #a9c7b8 !important;
    }
    [data-baseweb="select"] * {
        color: #17232b !important;
    }
    [role="listbox"], [role="option"] {
        background: #f5f7fa !important;
        color: #17232b !important;
    }

    /* Text areas and text inputs */
    .stTextArea textarea, .stTextInput input {
        background: #f5f7fa !important;
        color: #17232b !important;
        border: 1px solid #83b99a !important;
        border-radius: 10px !important;
        -webkit-text-fill-color: #17232b !important;
    }
    .stTextArea textarea::placeholder,
    .stTextInput input::placeholder {
        color: #586873 !important;
        -webkit-text-fill-color: #586873 !important;
    }

    /* Buttons */
    .stButton > button, .stDownloadButton > button {
        background: linear-gradient(90deg, #087c45, #13a85d) !important;
        color: #ffffff !important;
        border: 1px solid #79e9a7 !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    .stButton > button *, .stDownloadButton > button * {
        color: #ffffff !important;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background: #19a963 !important;
        box-shadow: 0 0 18px rgba(32,200,117,.35);
    }

    /* Data tables and expanders */
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border: 1px solid #347b5c;
        border-radius: 12px;
        overflow: hidden;
    }
    [data-testid="stExpander"] {
        background: rgba(8,24,32,.96) !important;
        border: 1px solid #347b5c !important;
        border-radius: 12px !important;
    }
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary * {
        color: #ffffff !important;
    }

    hr { border-color: rgba(125,255,177,.35) !important; }

    /* Cricket bat mouse cursor. Text-entry fields keep their normal caret. */
    body, body *:not(input):not(textarea):not(select):not([contenteditable="true"]) {
        cursor: url("data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAEy0lEQVR4nLWXXWwUVRTH/+fO7Ff3Y3Z2+7G0FCj0QxBbwrYUDMKL0ERjiCFEGyMR4oMGAw0aYiIJT8SoLxKNCQ+WkPgiGD/jQxsSjBKD0NJQCFLcEi1uW9rdzu62xW135h4ftiRAt5Rut+dp5ubOPb/7v+fMOReYbQIAAoFqn98fWjkzpuSYVxATj74TkdQ0TRfuTKfN7+rStGVhABYAdWYO5fiuIAAEQDKzbi/SOt0blzd7tq0utmvOcz5fqAmACayzA2AAslAQ9xchAGhtbS1eG27sxPriRufqoCn8dsuzbZXfEXB1BHxlm4Ab09B1TS8vr6QsxKKPRgDAsWPHiJnx5nvvuE//cLru2Re3ITYaE6olFBFwWZ6tVbrwuzq0QPn+Mq92XpDay65QI9FDR5OX0f0HZhZEJJm5sT893Nn22XH94rUrMuj1C1MBI5GmaEcE7760Ei80h7D7eJcxHE21CCt+WTJUAGbeCgAAEckzZ84oRNS1zBls+fTgUWNz/UZhTKRYmExCd3Hp81XW178PSWFZ8tujjXqowtchlWCTIJj5KkGPDjCzSkRmgic3pSHP7vvoyPLrt2+Rg2wkHArGhyfAPVF8c7hemkyi9eMeY+jfZN5KzIpkIjJPdp20+cl96cDet34Z6ewTU7F7luJSIU0LnpIiJE3GzYEJ0VyryfZD9XrFCi1vJWYpAEAwwF5P6KnaNUU97++usR8+fQsyXEnuEjcGf+7D8V2r8NqOSsSS0yjRbPJK/7jYd+KqER1YuBK5cpkEwJOMI2+01Dj2bK+0TrVtJsfNMQz89Cc+fHk1Xt9ZieSkCYdNYGzcFBvXeOWpQw15KfGoAoIAybbicPOG0j+++6ARyYlpJVSqIZLwYCytYueWEPp7ukHSAikKwAzTYgS8al5KzFKAAXK5VIolp1PX/hlXSvwOOXTXQKVrDDu3VACKhuW1DRCKCrYsgAiqQnkrkTMGCJCMYFNFldbR3tagh6t9ctRIC7tNRUXdBjj8xZhKxDD0Vy+kZS5KiVwxIBlQBOKXo3eSLftPXDW6IylR4ndK07IwHOlFOhGDw1+MZTX1i1ZiroJiSUAVVvxydGAGoj8lgj6HnJrO4G4BIR5X0UzJSw8xX0ldcognqekFgWi/D8HBJsoGpAByZ8FcpgqCKZVgU8UKraP9UIMeXuOT8dSUcNhtKKuuh3Oe7OiKjIsDX1wzoiOTu9KJoQvI/vSe2BalRCyVEduf9mde2V6hp6f5bQEwwmFloW3VE0OEqp+BotrAUgIAbAohNp5RLvUZDNP8igGgu1vm09fND2GMwhksQ2nVWoAZzIDTrnBk6D/R05+4G/Tyb5xdKy+A+SFuX8e90UEkR+5kvTCjyK5YF26MIZ6Y6jDi8XFgjwKAF9PZzg0xlcFwpBeTSQMSBCKwZObzvXFGxjqb3f1ZAItvreeAsEvTIqiqwgGPzdSKbDjXa9h6byeSdd7grzxzBQAWloaPs4dS9MuD9fpz63Tz75G0euGGge8vDpqX+pLnLZafJwbv/IjsxmWBfD8EASDYVF1XM9a2dyuvW187AHfZJ4C7/oF5hdp0bggiwKaVbwCKXwXgJmTr+4zjJbtjPmgCM04p61hFAe+SC4FQsMRyF8T+Bzt/HCUzv1V2AAAAAElFTkSuQmCC") 5 2, auto !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


load_dotenv()

MODEL = "openai/gpt-oss-120b"

# Streamlit Community Cloud stores secrets in st.secrets.
# Local development can continue using the .env file.
try:
    api_key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY"))
except Exception:
    api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key) if api_key else None

# Use a dark Plotly theme so charts match the stadium dashboard.
px.defaults.template = "plotly_dark"

REQUIRED_COLUMNS = [
    "player", "team", "format", "matches",
    "runs", "strike_rate", "wickets", "economy"
]

NUMERIC_COLUMNS = [
    "matches", "runs", "strike_rate", "wickets", "economy"
]


# =====================================================
# 2. GROQ AI FUNCTION
# =====================================================

def ask_groq(prompt, system_message, max_tokens=2500):
    """Send a prompt to Groq and return its text response."""
    if client is None:
        return "GROQ_API_KEY is missing. Check your .env file."

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_message},
                {"role": "user", "content": prompt}
            ],
            max_completion_tokens=max_tokens
        )

        if not response.choices:
            return "Groq returned no response choices."

        message = response.choices[0].message
        answer = message.content

        if answer and answer.strip():
            return answer.strip()

        return (
            "Groq returned an empty text response. "
            f"Finish reason: {response.choices[0].finish_reason}. "
            "Please try again or check your Groq model response."
        )

    except Exception as e:
        return f"Groq API Error: {str(e)}"


# =====================================================
# 2A. AI-PLANNED CHART GENERATION
# =====================================================

ALLOWED_CHART_FIELDS = {
    "player", "team", "format",
    "matches", "runs", "strike_rate", "wickets", "economy"
}
NUMERIC_CHART_FIELDS = {
    "matches", "runs", "strike_rate", "wickets", "economy"
}


def get_chart_plan(question, answer, data):
    """Ask the AI which charts help answer the question.

    The AI returns chart instructions only. All plotted values are
    calculated from the uploaded DataFrame, never generated by AI.
    """
    available_players = sorted(data["player"].dropna().astype(str).unique().tolist())
    available_teams = sorted(data["team"].dropna().astype(str).unique().tolist())
    available_formats = sorted(data["format"].dropna().astype(str).unique().tolist())

    planner_prompt = f"""
You are selecting useful charts for a cricket statistics dashboard.
Return ONLY valid JSON. Do not use markdown fences.

Required JSON shape:
{{
  "chart_needed": true,
  "charts": [
    {{
      "title": "Short chart title",
      "chart_type": "bar",
      "x_field": "player",
      "y_field": "runs",
      "players": ["Exact player name"],
      "teams": [],
      "formats": ["T20"],
      "top_n": 11
    }}
  ]
}}

Rules:
- chart_needed must be false and charts empty if a chart adds no value.
- Create 1 to 3 charts only when useful for a comparison, ranking,
  player selection/Playing XI, trend, or performance question.
- chart_type must be bar, line, or scatter.
- x_field must be player, team, or format.
- y_field must be one of matches, runs, strike_rate, wickets, economy.
- Choose metrics that directly support the user's question and AI answer.
- For a Playing XI answer, use only exact player names from the available
  player list that also appear in the AI answer. Do not add other names.
- Use empty players/teams/formats arrays when no such filter is needed.
- Use top_n between 1 and 20.
- Do not return data values, only chart instructions.

AVAILABLE PLAYER NAMES:
{available_players}

AVAILABLE TEAMS:
{available_teams}

AVAILABLE FORMATS:
{available_formats}

USER QUESTION:
{question}

AI ANSWER:
{answer}
"""

    raw = ask_groq(
        planner_prompt,
        "You are a careful data visualization planner. Return valid JSON only.",
        max_tokens=900
    )

    if not raw or raw.startswith("Groq API Error") or raw.startswith("GROQ_API_KEY"):
        return {"chart_needed": False, "charts": []}

    try:
        cleaned = raw.strip()
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", cleaned, flags=re.IGNORECASE)
        plan = json.loads(cleaned)
        if not isinstance(plan, dict) or not isinstance(plan.get("charts", []), list):
            return {"chart_needed": False, "charts": []}
        return plan
    except (json.JSONDecodeError, TypeError, ValueError):
        return {"chart_needed": False, "charts": []}


def render_ai_charts(plan, source_df, selected_format):
    """Render safe Plotly charts from actual CSV rows only."""
    charts = plan.get("charts", []) if isinstance(plan, dict) else []
    if not plan.get("chart_needed") or not charts:
        return

    st.subheader("📊 Graphs for Your Question")
    rendered = 0
    known_players = set(source_df["player"].dropna().astype(str).unique())
    known_teams = set(source_df["team"].dropna().astype(str).unique())
    known_formats = set(source_df["format"].dropna().astype(str).unique())

    for spec in charts[:3]:
        if not isinstance(spec, dict):
            continue

        x_field = spec.get("x_field")
        y_field = spec.get("y_field")
        chart_type = spec.get("chart_type", "bar")

        if x_field not in {"player", "team", "format"}:
            continue
        if y_field not in NUMERIC_CHART_FIELDS:
            continue
        if chart_type not in {"bar", "line", "scatter"}:
            chart_type = "bar"

        chart_df = source_df.copy()

        requested_players = spec.get("players", [])
        if isinstance(requested_players, list) and requested_players:
            safe_players = [str(v) for v in requested_players if str(v) in known_players]
            if safe_players:
                chart_df = chart_df[chart_df["player"].astype(str).isin(safe_players)]

        requested_teams = spec.get("teams", [])
        if isinstance(requested_teams, list) and requested_teams:
            safe_teams = [str(v) for v in requested_teams if str(v) in known_teams]
            if safe_teams:
                chart_df = chart_df[chart_df["team"].astype(str).isin(safe_teams)]

        requested_formats = spec.get("formats", [])
        if isinstance(requested_formats, list) and requested_formats:
            safe_formats = [str(v) for v in requested_formats if str(v) in known_formats]
            if safe_formats:
                chart_df = chart_df[chart_df["format"].astype(str).isin(safe_formats)]
        elif selected_format != "All":
            chart_df = chart_df[chart_df["format"] == selected_format]

        if chart_df.empty:
            continue

        # Sum count statistics; average rates so unlike metrics are not added.
        if y_field in {"runs", "wickets", "matches"}:
            agg_method = "sum"
        else:
            agg_method = "mean"

        group_fields = [x_field]
        # Keep formats separate when the dashboard is showing all formats.
        if selected_format == "All" and chart_df["format"].nunique() > 1 and x_field != "format":
            group_fields.append("format")

        grouped = (
            chart_df.groupby(group_fields, dropna=False)[y_field]
            .agg(agg_method)
            .reset_index()
        )
        grouped[y_field] = grouped[y_field].round(2)

        top_n = spec.get("top_n", 12)
        try:
            top_n = max(1, min(int(top_n), 20))
        except (TypeError, ValueError):
            top_n = 12

        if y_field in {"runs", "wickets", "matches"}:
            grouped = grouped.sort_values(y_field, ascending=False).head(top_n)
        else:
            grouped = grouped.sort_values(y_field, ascending=False).head(top_n)

        if grouped.empty:
            continue

        title = str(spec.get("title") or f"{y_field.replace('_', ' ').title()} comparison")[:100]
        color_field = "format" if "format" in grouped.columns else None

        if chart_type == "line":
            fig = px.line(grouped, x=x_field, y=y_field, color=color_field,
                          markers=True, title=title)
        elif chart_type == "scatter":
            fig = px.scatter(grouped, x=x_field, y=y_field, color=color_field,
                             title=title)
        else:
            fig = px.bar(grouped, x=x_field, y=y_field, color=color_field,
                         title=title)

        fig.update_layout(xaxis_title=x_field.replace("_", " ").title(),
                          yaxis_title=y_field.replace("_", " ").title())
        st.plotly_chart(fig, use_container_width=True)
        rendered += 1

    if rendered == 0:
        st.caption("No suitable graph could be created from the available CSV records.")


# =====================================================
# 3. DATA LOADING
# =====================================================

st.title("🏏 Cricket Player Stats Analyst")
st.caption("AI-Powered Cricket Performance Analytics")

uploaded_file = st.sidebar.file_uploader(
    "Upload Player CSV",
    type=["csv"]
)

try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        dataset_name = uploaded_file.name
    elif os.path.exists("data/player_stats.csv"):
        df = pd.read_csv("data/player_stats.csv")
        dataset_name = "data/player_stats.csv"
    else:
        st.warning(
            "Please upload your player_stats_sample.csv file "
            "using the sidebar."
        )
        st.stop()

except Exception as e:
    st.error(f"Unable to read CSV: {e}")
    st.stop()


# =====================================================
# 4. DATA VALIDATION
# =====================================================

missing_columns = [
    col for col in REQUIRED_COLUMNS
    if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

if df.empty:
    st.error("The uploaded CSV is empty.")
    st.stop()

df = df.copy()

for col in ["player", "team", "format"]:
    df[col] = df[col].astype("string").str.strip()

if df[["player", "team", "format"]].isnull().any().any():
    st.error("Player, team or format contains missing values.")
    st.stop()

for col in NUMERIC_COLUMNS:
    df[col] = pd.to_numeric(df[col], errors="coerce")

if df[NUMERIC_COLUMNS].isnull().any().any():
    st.error("Numeric columns contain missing or invalid values.")
    st.stop()

if (df["matches"] <= 0).any():
    st.error("Matches must be greater than zero.")
    st.stop()

if (df[["runs", "wickets"]] < 0).any().any():
    st.error("Runs and wickets cannot be negative.")
    st.stop()

if not df["format"].isin(["T20", "ODI", "Test"]).all():
    st.error("Format must be T20, ODI or Test.")
    st.stop()

df["batting_average_proxy"] = (
    df["runs"] / df["matches"]
).round(2)

st.sidebar.success("CSV loaded successfully")
st.sidebar.caption(f"Dataset: {dataset_name}")
st.sidebar.caption(f"Records: {len(df)}")


# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.divider()
st.sidebar.header("Dashboard Filters")

selected_format = st.sidebar.selectbox(
    "Select Cricket Format",
    ["All", "T20", "ODI", "Test"]
)

filtered_df = df.copy()

if selected_format != "All":
    filtered_df = filtered_df[
        filtered_df["format"] == selected_format
    ]


# =====================================================
# 6. DASHBOARD METRICS
# =====================================================

st.subheader("📊 Cricket Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Players",
    filtered_df["player"].nunique()
)

c2.metric(
    "Total Runs",
    f"{int(filtered_df['runs'].sum()):,}"
)

c3.metric(
    "Total Wickets",
    int(filtered_df["wickets"].sum())
)

c4.metric(
    "Average Strike Rate",
    round(filtered_df["strike_rate"].mean(), 2)
)

st.divider()


# =====================================================
# 7. PLAYER LEADERBOARD
# =====================================================

st.subheader("🏆 Player Leaderboard")

leaderboard = filtered_df.sort_values(
    "runs",
    ascending=False
)

st.dataframe(
    leaderboard[
        [
            "player", "team", "format", "matches",
            "runs", "batting_average_proxy",
            "strike_rate", "wickets", "economy"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# =====================================================
# 8. PERFORMANCE CHARTS
# =====================================================

left, right = st.columns(2)

with left:
    st.subheader("🏏 Top Run Scorers")

    top_runs = (
        filtered_df.groupby("player")["runs"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    if not top_runs.empty:
        fig = px.bar(
            top_runs,
            x="player",
            y="runs",
            title="Top 10 Run Scorers",
            color="runs"
        )
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("🎯 Top Wicket Takers")

    top_wickets = (
        filtered_df.groupby("player")["wickets"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    if not top_wickets.empty:
        fig2 = px.bar(
            top_wickets,
            x="player",
            y="wickets",
            title="Top 10 Wicket Takers",
            color="wickets"
        )
        st.plotly_chart(fig2, use_container_width=True)


# =====================================================
# 9. AI CRICKET QUESTION ANSWERING + DYNAMIC GRAPHS
# =====================================================

st.divider()

st.header("🤖 AI Cricket Question Answering")
st.write(
    "Ask cricket questions in normal language. The AI answers from your CSV "
    "and automatically creates relevant graphs for comparisons, rankings, "
    "and Playing XI selections."
)

question = st.text_area(
    "Enter your cricket question",
    placeholder=(
        "Example: Select the best Playing XI for a dry pitch, explain "
        "each selection, and compare their runs and wickets."
    ),
    key="cricket_question"
)

if st.button("Ask AI", key="ask_ai"):
    if not question.strip():
        st.warning("Please enter your cricket question.")
    elif filtered_df.empty:
        st.warning("No player data available for analysis.")
    else:
        analysis_columns = [
            "player", "team", "format", "matches",
            "runs", "strike_rate", "wickets", "economy"
        ]
        analysis_df = (
            filtered_df[analysis_columns]
            .sort_values(["wickets", "runs"], ascending=[False, False])
            .copy()
        )

        csv_context = analysis_df.to_string(index=False)
        max_context_chars = 45000
        if len(csv_context) > max_context_chars:
            csv_context = csv_context[:max_context_chars]
            context_note = (
                "NOTE: Dataset text was shortened due to its size. "
                "Acknowledge that some records may not have been included."
            )
        else:
            context_note = "All rows from the selected dashboard dataset are included."

        system_message = """
You are an expert cricket statistics analyst, team selector,
and cricket strategy specialist. Answer using only the supplied CSV.

STRICT DATA RULES:
1. Use only player names and statistics present in the supplied data.
2. Never invent player names, teams, matches, runs, wickets, strike rates,
   or economy rates.
3. Do not claim a player is a fast bowler, spinner, opener, finisher,
   wicketkeeper, or all-rounder unless the dataset explicitly says so.
4. Use runs and strike rate as batting indicators; wickets and economy
   as bowling indicators. Consider matches played.
5. State when the available data is insufficient. Do not present assumptions
   as verified facts.

PLAYING XI:
- Select exactly 11 different players if at least 11 are available.
- Build a balanced statistical selection using batting and bowling
  contributions, not runs alone.
- Give each player a short reason supported by actual CSV statistics.
- Show a final table with player, team, runs, strike rate, wickets,
  economy, and selection reason.
- If fewer than 11 are available, say so; never invent players.

PITCH CONDITIONS:
- Wet pitch: consider wicket-taking records and economy alongside batting.
  State that swing, seam movement, and wet-pitch performance are not
  measured unless supplied in the data.
- Dry pitch: do not assume spin ability unless bowling-style or spin
  statistics are supplied.
- Flat pitch: give greater weight to runs and strike rate.
- Spin-friendly pitch: do not label anyone a spinner without evidence.

Respond in clear readable Markdown. Explain the statistical reasoning
and mention relevant dataset limitations.
"""

        prompt = f"""
PLAYER STATISTICS DATASET:
{csv_context}

{context_note}

SELECTED DASHBOARD FORMAT: {selected_format}

USER QUESTION:
{question}

Answer the question using the supplied records. If selecting a Playing XI,
show the selected players, their statistics, and a reason for every choice.
"""

        with st.spinner("🏏 AI is analysing the available player statistics..."):
            answer = ask_groq(prompt, system_message, max_tokens=3000)

        st.subheader("🏆 AI Cricket Analysis")
        st.markdown(answer)

        # Ask AI for chart instructions, but always build chart values from
        # the real uploaded DataFrame. The model cannot supply plotted values.
        if not answer.startswith("Groq API Error") and not answer.startswith("GROQ_API_KEY"):
            with st.spinner("📊 Choosing the most useful graphs for your question..."):
                chart_plan = get_chart_plan(question, answer, analysis_df)
            render_ai_charts(chart_plan, analysis_df, selected_format)

# =====================================================
# 10. AI PLAYER COMPARISON
# =====================================================

st.divider()

st.header("⚔️ AI Player Comparison")

st.write("Compare two players using their CSV statistics.")

player_names = sorted(df["player"].dropna().unique().tolist())

col1, col2 = st.columns(2)

with col1:
    player1 = st.selectbox(
        "Select Player 1",
        player_names,
        key="compare_player1"
    )

with col2:
    player2 = st.selectbox(
        "Select Player 2",
        player_names,
        index=1 if len(player_names) > 1 else 0,
        key="compare_player2"
    )

comparison_format = st.selectbox(
    "Select Comparison Format",
    ["T20", "ODI", "Test"],
    key="comparison_format"
)

if st.button("Compare Players"):

    if player1 == player2:
        st.warning("Please select two different players.")

    else:
        p1_data = df[
            (df["player"] == player1) &
            (df["format"] == comparison_format)
        ]

        p2_data = df[
            (df["player"] == player2) &
            (df["format"] == comparison_format)
        ]

        if p1_data.empty or p2_data.empty:
            st.warning(
                "One or both players do not have data "
                "in this format."
            )

        else:
            def player_summary(data):
                total_matches = data["matches"].sum()

                return {
                    "Matches": int(total_matches),
                    "Runs": int(data["runs"].sum()),
                    "Wickets": int(data["wickets"].sum()),
                    "Average Strike Rate": round(
                        data["strike_rate"].mean(), 2
                    ),
                    "Average Economy": round(
                        data["economy"].mean(), 2
                    ),
                    "Runs per Match Proxy": round(
                        data["runs"].sum() / total_matches, 2
                    )
                }

            stats1 = player_summary(p1_data)
            stats2 = player_summary(p2_data)

            comparison_table = pd.DataFrame({
                player1: stats1,
                player2: stats2
            })

            st.subheader("Player Statistics")
            st.dataframe(
                comparison_table,
                use_container_width=True
            )

            comparison_prompt = f"""
Compare these two cricket players using only the supplied
CSV statistics.

Format: {comparison_format}

{player1}: {stats1}

{player2}: {stats2}

Explain:
1. Batting performance.
2. Bowling performance.
3. Important statistical differences.
4. Overall statistical comparison.

Do not invent data. Clearly explain if a statistic is not
meaningful or is unavailable for a particular player.
"""

            with st.spinner("AI is comparing players..."):
                comparison_answer = ask_groq(
                    comparison_prompt,
                    "You are a cricket performance analyst. "
                    "Use only the supplied statistics. "
                    "Respond in clear, readable text."
                )

            st.subheader("🤖 AI Comparison")
            st.markdown(comparison_answer)


# =====================================================
# 11. AI MATCH PREVIEW
# =====================================================

st.divider()

st.header("🏆 AI Match Preview")

st.write(
    "Generate a statistical match preview between "
    "two teams."
)

teams = sorted(df["team"].dropna().unique().tolist())

team_col1, team_col2 = st.columns(2)

with team_col1:
    team1 = st.selectbox(
        "Select Team 1",
        teams,
        key="match_team1"
    )

with team_col2:
    team2 = st.selectbox(
        "Select Team 2",
        teams,
        index=1 if len(teams) > 1 else 0,
        key="match_team2"
    )

match_format = st.selectbox(
    "Match Format",
    ["T20", "ODI", "Test"],
    key="match_format"
)

if st.button("Generate Match Preview"):

    if team1 == team2:
        st.warning("Please select two different teams.")

    else:
        team1_data = df[
            (df["team"] == team1) &
            (df["format"] == match_format)
        ]

        team2_data = df[
            (df["team"] == team2) &
            (df["format"] == match_format)
        ]

        if team1_data.empty or team2_data.empty:
            st.warning(
                "No data available for one or both teams "
                "in this format."
            )

        else:
            def team_summary(data):
                return {
                    "Players": int(data["player"].nunique()),
                    "Total Runs": int(data["runs"].sum()),
                    "Total Wickets": int(data["wickets"].sum()),
                    "Average Strike Rate": round(
                        data["strike_rate"].mean(), 2
                    ),
                    "Average Economy": round(
                        data["economy"].mean(), 2
                    ),
                    "Top Run Scorers": (
                        data.nlargest(3, "runs")[
                            ["player", "runs"]
                        ].to_dict("records")
                    ),
                    "Top Wicket Takers": (
                        data.nlargest(3, "wickets")[
                            ["player", "wickets"]
                        ].to_dict("records")
                    )
                }

            summary1 = team_summary(team1_data)
            summary2 = team_summary(team2_data)

            st.subheader("Team Statistics")

            match_stats = pd.DataFrame({
                team1: summary1,
                team2: summary2
            })

            st.dataframe(
                match_stats,
                use_container_width=True
            )

            match_prompt = f"""
Generate a cricket match preview between {team1} and {team2}.

Format: {match_format}

{team1} statistics:
{summary1}

{team2} statistics:
{summary2}

Requirements:
1. Maximum 150 words.
2. Compare batting and bowling strength.
3. Mention important players from the supplied summaries.
4. Explain the statistical advantage, if any.
5. Do not invent player statistics.
6. Do not claim this is a real upcoming fixture.
7. This is a statistical preview based on CSV data.
"""

            with st.spinner("Generating AI match preview..."):
                match_answer = ask_groq(
                    match_prompt,
                    "You are a professional cricket match analyst. "
                    "Generate a concise preview using only the "
                    "supplied statistics. Never exceed 150 words. "
                    "Respond in clear, readable text.",
                    max_tokens=700
                )

            st.subheader("🤖 AI Match Preview")
            st.markdown(match_answer)


# =====================================================
# 12. DATASET PREVIEW AND FOOTER
# =====================================================

st.divider()

with st.expander("📁 View Uploaded Dataset"):
    st.dataframe(df, use_container_width=True)

st.info(
    "All dashboard statistics and AI analysis are based "
    "on the uploaded CSV dataset."
)

st.caption(
    "Cricket Player Stats Analyst | AI-29 Project | "
    "Synthetic demonstration data, not verified "
    "real-world cricket statistics."
)
