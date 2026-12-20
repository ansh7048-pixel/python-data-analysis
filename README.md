# Python Data Analysis - Practice Project

> Academic / practice project. Scripts and notebook-style exercises for learning data analysis; not production software.

## Overview
A collection of pandas exercises covering data cleaning, exploration, aggregation and basic visualisation on sample tabular data.

## Problem
Raw data is messy: missing values, duplicates and inconsistent categories. This project practises turning CSV data into reliable summaries.

## Features
- Load CSV data with pandas
- Drop duplicates and handle missing values
- Descriptive statistics with describe()
- Group-by summaries (for example sales by category)
- Basic charts with matplotlib (planned exercises)

## Tech stack
Python, pandas, NumPy, matplotlib, Jupyter

## Architecture
CSV/sample data -> pandas DataFrame -> cleaning steps -> aggregation -> printed summary or chart. See analysis.py for the starter script.

## Setup
1. Clone the repository.
2. Install dependencies: pip install pandas numpy matplotlib
3. Run: python analysis.py
4. Point summarise() at your own CSV to analyse it.

## Future scope
- Larger public datasets and seaborn visualisations
- SQL + pandas combined analysis with PostgreSQL
- A small Streamlit dashboard for interactive exploration
