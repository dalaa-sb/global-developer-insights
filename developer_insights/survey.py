"""Load the survey CSV and count the answers."""

from pathlib import Path

import pandas as pd

ID_COLUMN = "ResponseId"
TODAY_SUFFIX = "HaveWorkedWith"
NEXT_SUFFIX = "WantToWorkWith"

TECHNOLOGIES = {
    "languages": "Language",
    "databases": "Database",
    "platforms": "Platform",
    "web_frameworks": "Webframe",
}
PROFILE = {"age": "Age", "country": "Country", "education": "EdLevel"}


class SurveyError(Exception):
    """The survey file can't be used. The message is safe to show the user."""


def required_columns() -> list[str]:
    technology = [
        prefix + suffix
        for prefix in TECHNOLOGIES.values()
        for suffix in (TODAY_SUFFIX, NEXT_SUFFIX)
    ]
    return [ID_COLUMN, *PROFILE.values(), *technology]


def load_survey(path: Path) -> pd.DataFrame:
    """Read the needed columns, one row per respondent."""
    if not path.is_file():
        raise SurveyError(f"File not found: {path}")
    try:
        survey = pd.read_csv(path, usecols=required_columns(), dtype="string")
    except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError) as error:
        raise SurveyError(f"{path} is not a readable CSV file: {error}") from error
    except ValueError as error:
        raise SurveyError(f"{path} is missing survey columns: {error}") from error
    if survey.empty:
        raise SurveyError(f"{path} has no responses")
    if survey[ID_COLUMN].isna().any() or survey[ID_COLUMN].duplicated().any():
        raise SurveyError(f"{path} has missing or repeated values in {ID_COLUMN}")
    return survey


def count_choices(answers: pd.Series) -> tuple[pd.Series, int]:
    """Count people per option in a "Python;SQL" style column, and how many people answered."""
    answered = answers.dropna()
    options = answered.str.split(";").explode().str.strip()
    options = options[options != ""]
    # A person counts once per option, even if the option is repeated in their answer.
    people = options.reset_index().drop_duplicates()
    return people[answers.name].value_counts(), len(answered)


def compare_technologies(survey: pd.DataFrame, prefix: str) -> pd.DataFrame:
    """Compare what people used with what they want next, sorted by use today."""
    today, today_answers = count_choices(survey[prefix + TODAY_SUFFIX])
    wanted, next_answers = count_choices(survey[prefix + NEXT_SUFFIX])
    if not today_answers or not next_answers:
        raise SurveyError(f"Nobody answered the {prefix} questions")
    table = pd.DataFrame({"today": today, "next": wanted}).fillna(0).astype(int)
    table["today_percent"] = (table["today"] / today_answers * 100).round(1)
    table["next_percent"] = (table["next"] / next_answers * 100).round(1)
    table["today_rank"] = table["today"].rank(ascending=False, method="min").astype(int)
    table["next_rank"] = table["next"].rank(ascending=False, method="min").astype(int)
    table.index.name = "technology"
    return table.sort_values(["today", "next"], ascending=False)


def profile_counts(survey: pd.DataFrame, column: str) -> pd.DataFrame:
    """Count respondents per group, as a share of the people who answered."""
    counts = survey[column].value_counts()
    if counts.empty:
        raise SurveyError(f"Nobody answered the {column} question")
    table = pd.DataFrame({"people": counts.astype(int)})
    table["percent"] = (table["people"] / table["people"].sum() * 100).round(1)
    table.index.name = "group"
    return table


def analyse(survey: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Return every results table by name."""
    tables = {name: compare_technologies(survey, prefix) for name, prefix in TECHNOLOGIES.items()}
    tables |= {name: profile_counts(survey, column) for name, column in PROFILE.items()}
    return tables
