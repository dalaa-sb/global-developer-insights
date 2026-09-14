# Global Developer Insights Dashboard

**IBM Data Analyst Professional Certificate — Capstone Project**  
**Tools:** Python, Pandas, Excel, IBM Cognos Analytics  
**Focus:** Data analysis, business intelligence, dashboarding, comparative analysis, and data storytelling

**Note** Dataset availability: The original Stack Overflow survey dataset used for this capstone is not included in this repository due to its large file size. The analysis, visualizations, and findings are based on the course-provided dataset used during the IBM Data Analyst Professional Certificate capstone.

## Project overview

This capstone analyzes **Stack Overflow developer survey data** to compare the technologies developers currently use with the technologies they want to work with next, while also exploring the demographic profile of respondents.

The goal was not only to build charts, but to turn survey data into a clear analytical story that could support conversations around **technology trends, skill development, workforce planning, and technical hiring**.

> This is a learning and portfolio project completed as part of the IBM Data Analyst Professional Certificate. It is not presented as client or professional consulting work.

## Analytical questions

The project was organized around four questions:

1. Which programming languages are most widely used today?
2. Which languages and databases show the strongest future interest?
3. Which technologies appear stable across both current use and future preference?
4. What does the respondent demographic profile tell us about the talent pool behind these trends?

## Methodology

The analysis followed a simple end-to-end workflow:

1. **Source** — Worked with course-provided Stack Overflow developer survey data.
2. **Prepare** — Cleaned and structured fields for analysis, including multi-select technology responses.
3. **Analyze** — Used respondent-frequency analysis to build rankings and compare current vs. future technology preferences.
4. **Visualize** — Built interactive dashboard views in **IBM Cognos Analytics**.
5. **Communicate** — Converted the results into concise findings, implications, and a presentation for a non-technical audience.

## Dashboard views

### 1. Current Technology Usage

This view explores technologies respondents have already worked with across programming languages, databases, platforms, and web frameworks.

![Current Technology Usage](assets/current-technology-usage.png)

### 2. Future Technology Trends

This view compares technologies respondents want to work with next, helping distinguish established technologies from emerging areas of interest.

![Future Technology Trends](assets/future-technology-trends.png)

### 3. Developer Demographics

This view adds context through respondent age, country, formal education level, and the relationship between age and education.

![Developer Demographics](assets/developer-demographics.png)

## Key findings

### Programming languages

- **JavaScript** ranks first in current usage in the capstone analysis.
- **Python** moves to the top of the future-preference ranking.
- **TypeScript, Rust, and Go** appear prominently in the future view, indicating interest beyond the current installed base.

### Databases

- **PostgreSQL** ranks first in both the current and future database views, making it the clearest example of sustained preference in the analysis.
- **MongoDB and Redis** become more prominent in the future ranking, suggesting continued interest in flexible and performance-oriented data technologies.

### Demographics

- The **25–34** age group is the largest respondent segment at **41.3%**.
- The **18–24** group represents **27.3%** of respondents.
- A **Bachelor's degree** is the largest formal-education category shown in the dashboard.
- Respondents are geographically distributed across multiple countries, giving the project a global workforce perspective.

## Business interpretation

The main analytical lesson is that **current adoption and future preference should be viewed together**. Current-use rankings show the established technology base, while future-preference rankings can help identify areas worth monitoring for learning, recruitment, or technology planning.

Rather than treating survey popularity as a direct recommendation, the dashboard is designed to support better questions such as:

- Which skills are already common in the developer market?
- Which technologies are attracting increasing interest?
- Where is current usage aligned with future preference?
- How should respondent demographics affect the interpretation of technology trends?

## Skills demonstrated

- Data cleaning and preparation
- Exploratory data analysis
- Frequency analysis and ranking
- Comparative analysis
- Dashboard development
- IBM Cognos Analytics
- Python and Pandas
- Excel
- Data visualization
- KPI-style reporting
- Data storytelling
- Stakeholder-oriented presentation

## Presentation

The portfolio version of the capstone presentation is included as:

`Global_Developer_Insights_Portfolio.pptx`

The presentation was reorganized to follow a clearer recruiter-friendly narrative:

**Problem → Method → Current vs. Future Trends → Dashboard → Demographics → Business Interpretation → Skills Demonstrated**

## Repository structure

```text
global-developer-insights/
├── README.md
├── Global_Developer_Insights_Portfolio.pptx
└── assets/
    ├── current-technology-usage.png
    ├── future-technology-trends.png
    └── developer-demographics.png
```

## Portfolio positioning

A concise way to describe the project on a CV or LinkedIn profile:

> **Global Developer Insights Dashboard — IBM Data Analyst Capstone**  
> Analyzed Stack Overflow developer survey data using Python/Pandas, Excel, and IBM Cognos Analytics to compare current and future technology trends, build interactive dashboard views, and communicate developer workforce insights through data storytelling.

## Notes and limitations

- Survey findings represent the respondents in the dataset and should not automatically be treated as the entire global developer population.
- Technology popularity alone does not determine the best technology choice for a business or engineering team.
- The strongest use of the analysis is as a **trend and workforce signal**, combined with additional technical and business context.
