"""Command line: python -m developer_insights survey_data.csv"""

import argparse
import sys
from pathlib import Path

from developer_insights.charts import save_charts
from developer_insights.survey import SurveyError, analyse, load_survey


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="developer_insights", description=__doc__)
    parser.add_argument("survey", type=Path, help="path to the survey CSV")
    parser.add_argument("--results", type=Path, default=Path("results"), help="folder for tables")
    parser.add_argument("--charts", type=Path, default=Path("assets"), help="folder for charts")
    options = parser.parse_args(arguments)

    try:
        survey = load_survey(options.survey)
        tables = analyse(survey)
        options.results.mkdir(parents=True, exist_ok=True)
        for name, table in tables.items():
            table.to_csv(options.results / f"{name}.csv", lineterminator="\n")
        charts = save_charts(tables, options.charts)
    except (SurveyError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"{len(survey):,} responses")
    print(f"{len(tables)} tables saved in {options.results}")
    print(f"{len(charts)} charts saved in {options.charts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
