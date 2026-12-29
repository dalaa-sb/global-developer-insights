import pandas as pd
import pytest

from developer_insights.__main__ import main
from developer_insights.charts import short_name, top_technologies
from developer_insights.survey import (
    SurveyError,
    compare_technologies,
    count_choices,
    load_survey,
    profile_counts,
    required_columns,
)


def write_survey(path, rows):
    pd.DataFrame(rows, columns=required_columns()).to_csv(path, index=False)
    return path


def respondent(number, **answers):
    row = dict.fromkeys(required_columns(), "Python;SQL")
    row |= {"ResponseId": number, "Age": "25-34 years old", "Country": "Lebanon"}
    return row | {"EdLevel": "Something else"} | answers


def test_each_option_is_counted_on_its_own():
    answers = pd.Series(["Python;SQL", "Python", None], name="Language")
    counts, answered = count_choices(answers)
    assert counts.to_dict() == {"Python": 2, "SQL": 1}
    assert answered == 2


def test_a_repeated_option_counts_once_per_person():
    counts, _ = count_choices(pd.Series(["SQL; SQL;", "SQL"], name="Language"))
    assert counts.to_dict() == {"SQL": 2}


def test_percentages_leave_out_people_who_skipped_the_question():
    survey = pd.DataFrame(
        {
            "LanguageHaveWorkedWith": ["Python;SQL", "SQL", None, None],
            "LanguageWantToWorkWith": ["Rust", "Rust", "Rust", "SQL"],
        }
    )
    table = compare_technologies(survey, "Language")
    assert table.loc["SQL", "today_percent"] == 100
    assert table.loc["Python", "today_percent"] == 50
    assert table.loc["Rust", ["today", "next_percent", "next_rank"]].tolist() == [0, 75, 1]


def test_profile_percentages_leave_out_blanks():
    table = profile_counts(pd.DataFrame({"Age": ["a", "a", "b", None]}), "Age")
    assert table["percent"].to_dict() == {"a": 66.7, "b": 33.3}


def test_chart_keeps_the_top_ten_of_either_year():
    ranks = pd.DataFrame({"today_rank": [1, 14, 11], "next_rank": [12, 6, 11]}, list("abc"))
    assert top_technologies(ranks).index.tolist() == ["a", "b"]


def test_short_names():
    assert short_name("Amazon Web Services (AWS)") == "Amazon Web Services"
    assert short_name("C#") == "C#"


def test_full_run_writes_tables_and_charts(tmp_path, capsys):
    survey = write_survey(tmp_path / "s.csv", [respondent(1), respondent(2, Country=None)])
    folders = ["--results", str(tmp_path / "results"), "--charts", str(tmp_path / "charts")]
    assert main([str(survey), *folders]) == 0
    assert "2 responses" in capsys.readouterr().out
    assert len(list((tmp_path / "results").glob("*.csv"))) == 7
    assert len(list((tmp_path / "charts").glob("*.png"))) == 4


@pytest.mark.parametrize(
    ("content", "message"),
    [
        (None, "File not found"),
        ("", "not a readable CSV"),
        ("a,b\n1,2\n", "missing survey columns"),
        (",".join(required_columns()) + "\n", "no responses"),
    ],
)
def test_bad_files_give_a_clear_message(tmp_path, capsys, content, message):
    path = tmp_path / "s.csv"
    if content is not None:
        path.write_text(content)
    assert main([str(path)]) == 1
    error = capsys.readouterr().err
    assert message in error
    assert "Traceback" not in error


def test_repeated_respondents_are_refused(tmp_path):
    path = write_survey(tmp_path / "s.csv", [respondent(1), respondent(1)])
    with pytest.raises(SurveyError, match="repeated"):
        load_survey(path)


def test_unanswered_question_is_refused(tmp_path, capsys):
    path = write_survey(tmp_path / "s.csv", [respondent(1, DatabaseWantToWorkWith=None)])
    assert main([str(path)]) == 1
    assert "Nobody answered the Database questions" in capsys.readouterr().err
