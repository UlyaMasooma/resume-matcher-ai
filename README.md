# Resume Matcher AI

A Python-based Resume Matcher AI system designed to generate synthetic recruitment datasets and normalize candidate skills for accurate resume-to-job matching.

## Project Overview

This project aims to build a modular Resume Matcher AI system. It currently includes synthetic dataset generation and a skill taxonomy with text normalization for consistent skill identification.

## Dataset Specifications

| Dataset | Records |
|---|---:|
| Candidates | 300 |
| Jobs | 60 |
| Outcomes | 1,200 |

## Features

### Week 1 – Repository Setup & Dataset Generation

- Reproducible synthetic data generation using random seed 42.
- Mixed-case skills and skill aliases.
- Fresh graduates and experienced candidates.
- Six-month timestamp range.
- JSONL output format.
- Automated data validation and reproducibility tests.

### Week 2 – Skill Taxonomy & Normalization

- Centralized skill taxonomy in JSON format.
- Canonical skill names and aliases.
- Skill normalization from mixed-case text.
- Skill extraction using `extract_skills()`.
- Safe matching for technical skills such as C++, C#, .NET and Node.js.
- Protection against false-positive skill matches.
- Automated pytest coverage for normalization.

## Project Structure

```text
resume-matcher-ai/
├── data/
│   ├── synthetic/
│   └── taxonomy.json
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       │   ├── __init__.py
│       │   └── normalizer.py
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   ├── test_data_gen.py
│   └── test_normalizer.py
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/UlyaMasooma/resume-matcher-ai.git
cd resume-matcher-ai
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

Generate synthetic datasets:

```bash
python -m src.matcher.data_gen
```

## Running Tests

Run all tests:

```bash
python -m pytest tests/ -v
```

Run normalizer tests only:

```bash
python -m pytest tests/test_normalizer.py -v
```

## Generated Files

The synthetic dataset generator creates:

- `candidates.jsonl`
- `jobs.jsonl`
- `outcomes.jsonl`

These files are stored inside `data/synthetic/`.

## Testing

Automated tests cover:

- Dataset record counts.
- Unique candidate and job IDs.
- Valid references.
- Timestamp validation.
- Reproducibility.
- Skill normalization.
- Canonical skill matching.
- Technical skill boundary handling.

## Reproducibility

The dataset generator uses a fixed random seed (42) to ensure consistent output across repeated runs.

## Security

No passwords, API keys, or other secrets should be committed to the repository.

## License

For educational and development purposes.