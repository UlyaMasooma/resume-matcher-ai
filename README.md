# Resume Matcher AI

A Python-based synthetic dataset generator for a Resume Matcher AI system.

## Project Overview

This project generates realistic synthetic data for resume matching,
including candidates, job postings, and application outcomes.

## Dataset Specifications

| Dataset | Records |
|---------|---------|
| Candidates | 300 |
| Jobs | 60 |
| Outcomes | 1,200 |

## Features

- Reproducible data generation using random seed 42.
- Mixed-case skills and skill aliases.
- Fresh graduates and experienced candidates.
- Six-month timestamp range.
- JSONL output format.
- Automated data validation and reproducibility tests.

## Project Structure

    resume-matcher-ai/
    ├── src/
    │   └── matcher/
    │       ├── __init__.py
    │       ├── data_gen.py
    │       ├── taxonomy/
    │       ├── ranking/
    │       ├── safety/
    │       └── api/
    ├── tests/
    │   └── test_data_gen.py
    ├── data/
    │   └── synthetic/
    ├── requirements.txt
    ├── .env.example
    └── README.md

## Setup Instructions

### Step 1: Clone the repository

    git clone YOUR_GITHUB_REPOSITORY_URL
    cd resume-matcher-ai

### Step 2: Create and activate virtual environment

Windows:

    python -m venv .venv
    .venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

### Step 3: Generate data and run tests

Generate datasets:

    python -m src.matcher.data_gen

Run automated tests:

    python -m unittest discover -s tests -v

## Generated Files

The following JSONL files are generated inside data/synthetic/:

- candidates.jsonl
- jobs.jsonl
- outcomes.jsonl

## Reproducibility

The generator uses a fixed random seed (42) to ensure
byte-identical output across repeated runs.

## Testing

Automated tests verify dataset counts, unique IDs,
valid references, timestamps, and reproducibility.

## Security

No passwords, API keys, or other secrets should be committed.

## License

For educational and development purposes.
