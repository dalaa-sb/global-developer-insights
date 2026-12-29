# Global Developer Insights Dashboard

**IBM Data Analyst Professional Certificate · Capstone Project**

> **Key insight:** Python is the language developers most want to use next, while PostgreSQL leads database preference both today and in the future.

**Tools:** Python (Pandas, Matplotlib) · Excel · IBM Cognos Analytics
**Data:** 65,437 responses to the 2024 Stack Overflow Developer Survey

![Languages used in the past year compared with languages people want to use next year](assets/languages.png)

---

## Overview

This project compares the technologies developers use today with the ones they want to adopt next, and profiles the people behind those answers. The aim was to turn raw survey data into a clear story that supports decisions on technology trends, skill development and technical hiring.

## Questions

1. Which programming languages are most widely used today?
2. Which languages and databases show the strongest future interest?
3. Which technologies hold steady across current use and future preference?
4. What does the respondent profile say about the talent pool behind these trends?

## Approach

| Step | What I did |
|---|---|
| **Prepare** | Cleaned and structured the survey data, including multi-select technology fields |
| **Analyse** | Counted each technology separately and compared current use with future preference |
| **Visualise** | Built three dashboard views in IBM Cognos Analytics, then rebuilt the charts in Python from the full dataset |
| **Communicate** | Turned the results into findings for a non-technical audience |

Percentages are the share of people who answered each question. People could pick several technologies, so they add up to more than 100%.

## Findings

**Languages**
- JavaScript leads current use (62.8%).
- Python takes first place for future preference (44.9%), up from third today.
- Rust and Go gain the most: Rust grows from 12.7% to 30.9% (14th to 6th) and Go from 13.6% to 24.8% (13th to 7th).
- TypeScript is steady in 5th place in both.

**Databases**
- PostgreSQL ranks first in both views, and its share grows from 50.8% to 56.4%.
- Redis grows from 20.8% to 25.5%. MongoDB stays level at about 26%.
- MySQL drops the most, from 42.0% to 28.8%.

![Databases used in the past year compared with databases people want to use next year](assets/databases.png)

**Platforms and web frameworks**
- AWS, Azure and Google Cloud keep the top three places in both views.
- Node.js leads web technologies today, while React leads future preference.
- Svelte's share almost doubles, from 7.0% to 13.9%, while jQuery's drops by about half, from 23.0% to 11.0%.

![Cloud platforms and web frameworks, used in the past year compared with wanted next year](assets/platforms-and-frameworks.png)

**Respondents**
- 25–34 is the largest age group (36.5%), followed by 35–44 (22.8%) and 18–24 (21.5%).
- A bachelor's degree is the most common education level (41.0%).
- The United States is the most common country (18.8%), followed by Germany (8.4%) and India (7.2%).

![Respondents by age, education and country](assets/respondents.png)

The full tables are in [`results/`](results).

## Business Takeaway

Current adoption and future preference are most useful when read together. Current usage shows the established skill base; future preference shows where interest is heading. For hiring or training decisions, the strongest signals are technologies that rank high on both, like PostgreSQL, and those gaining momentum, like Rust and Go.

## Original Cognos dashboard

These are the three views I built for the course. They are kept to show the dashboard work, not as the source of the findings above:

- They cover only part of the survey responses, so their numbers differ from the full results.
- The technology charts count each combination of answers, such as "HTML/CSS;JavaScript;TypeScript", as one item.

<details>
<summary>Show the dashboard</summary>

![Cognos view of current technology usage](assets/original-dashboard/current-technology-usage.png)

![Cognos view of future technology trends](assets/original-dashboard/future-technology-trends.png)

![Cognos view of developer demographics](assets/original-dashboard/developer-demographics.png)

</details>

## Run it

You need Python 3.12 and the survey CSV. The CSV isn't in this repo because it's 160 MB. Stack Overflow publishes the same 2024 data at [survey.stackoverflow.co](https://survey.stackoverflow.co). Save it as `survey_data.csv`.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m developer_insights survey_data.csv
```

This recreates every table in `results/` and every chart in `assets/`. No settings or environment variables are needed.

To run the checks:

```bash
pip install -r requirements-dev.txt
ruff check .
python -m pytest
```

## Project structure

| Path | Contents |
|---|---|
| `developer_insights/survey.py` | Loads the CSV and counts the answers |
| `developer_insights/charts.py` | Draws the charts |
| `developer_insights/__main__.py` | The command that runs both |
| `results/` | Result tables as CSV |
| `assets/` | Charts, and the original Cognos screenshots |
| `tests/` | Tests for the counting, the charts and bad input files |

## Security

- The survey file stays on your computer: it's ignored by Git, and the script makes no network calls.
- Only totals are published, never individual answers.
- The file is checked before use. Missing columns, empty files and repeated respondents stop the run with a clear message.
- Package versions are pinned and scanned for known vulnerabilities on every push. One Pillow issue (CVE-2026-137940) has no fix yet and is skipped in the scan, because it affects ImageMath, which this project doesn't use.

## Skills Demonstrated

Data cleaning · Exploratory data analysis · Comparative analysis · Dashboard development · IBM Cognos Analytics · Python & Pandas · Data visualisation · Testing · Data storytelling

## Notes and Limitations

- Results reflect survey respondents, not the entire global developer population.
- Fewer people answered the "want to use next year" questions, so small differences between the two views matter less than large ones.
- Percentages here run slightly higher than the ones Stack Overflow published (JavaScript is 62.8% here and [62.3% there](https://survey.stackoverflow.co/2024/)). This project divides by the people who picked at least one option, and Stack Overflow may count respondents differently.
- Popularity alone does not determine the right technology choice; it works best as a trend signal alongside business context.

## Next steps

- Update the presentation with the corrected numbers and add it back
- Compare results for professional developers and learners

## License

The code is under the MIT license. See [LICENSE](LICENSE). The survey data comes from Stack Overflow under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/), which also applies to the tables in `results/`.
