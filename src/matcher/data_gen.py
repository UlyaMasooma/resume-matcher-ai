
import random
import json
import os
from datetime import datetime, timedelta

def generate_dataset(seed=42):

    rng = random.Random(seed)

    skills = [
        "Python", "Java", "JavaScript", "HTML", "CSS",
        "SQL", "Machine Learning", "Data Analysis",
        "React", "Node.js", "Django", "Flask",
        "C++", "Git", "Excel"
    ]

    skill_variants = {
        "Python": ["Python", "PYTHON", "python"],
        "Java": ["Java", "JAVA", "java"],
        "JavaScript": ["JavaScript", "JAVASCRIPT"],
        "HTML": ["HTML", "html"],
        "CSS": ["CSS", "css"],
        "SQL": ["SQL", "sql"],
        "Machine Learning": ["Machine Learning", "MACHINE LEARNING"],
        "Data Analysis": ["Data Analysis", "data analysis"],
        "React": ["React", "REACT"],
        "Node.js": ["Node.js", "NodeJS", "nodejs"],
        "Django": ["Django", "DJANGO"],
        "Flask": ["Flask", "FLASK"],
        "C++": ["C++", "c++"],
        "Git": ["Git", "GIT"],
        "Excel": ["Excel", "EXCEL"]
    }

    cities = [
        "Skardu", "Islamabad", "Lahore",
        "Karachi", "Gilgit", "Peshawar"
    ]

    job_titles = [
        "Python Developer", "Frontend Developer",
        "Data Analyst", "Machine Learning Engineer",
        "Backend Developer", "AI Engineer",
        "Software Engineer", "Web Developer"
    ]

    start_date = datetime(2026, 6, 20)
    end_date = datetime(2026, 12, 20)
    total_seconds = int((end_date - start_date).total_seconds())

    def random_date():
        seconds = rng.randint(0, total_seconds)
        return (start_date + timedelta(seconds=seconds)).isoformat()

    # Generate candidates
    candidates = []

    for i in range(1, 301):
        years_exp = rng.choice([0, 0, 0, 1, 2, 3, 4, 5, 6, 8, 10])

        selected_skills = rng.sample(skills, rng.randint(3, 6))

        raw_skills = [
            rng.choice(skill_variants[skill])
            for skill in selected_skills
        ]

        resume_text = (
            f"Candidate has {years_exp} years of experience. "
            f"Skills include: {', '.join(raw_skills)}."
        )

        candidates.append({
            "candidate_id": i,
            "city": rng.choice(cities),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text
        })

    # Generate jobs
    jobs = []

    for i in range(1, 61):
        required = rng.sample(skills, 3)
        remaining = [s for s in skills if s not in required]
        preferred = rng.sample(remaining, 2)

        jobs.append({
            "job_id": i,
            "title": rng.choice(job_titles),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": random_date()
        })

    # Generate 1200 unique candidate-job outcomes
    all_pairs = [
        (c["candidate_id"], j["job_id"])
        for c in candidates
        for j in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    outcomes = []

    for candidate_id, job_id in selected_pairs:
        outcomes.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": random_date(),
            "shortlisted": rng.choice([0, 1])
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def serialize_dataset(dataset):
    files = {}

    for name, records in dataset.items():
        content = "".join(
            json.dumps(
                record,
                sort_keys=True,
                ensure_ascii=False,
                separators=(",", ":")
            ) + "\n"
            for record in records
        )

        files[name] = content.encode("utf-8")

    return files


if __name__ == "__main__":

    dataset = generate_dataset(seed=42)

    files = serialize_dataset(dataset)

    import os

    os.makedirs("data/synthetic", exist_ok=True)

    for filename, content in files.items():

        with open(f"data/synthetic/{filename}.jsonl", "wb") as file:
            file.write(content)

    print("Dataset generated successfully!")
    print("Candidates:", len(dataset["candidates"]))
    print("Jobs:", len(dataset["jobs"]))
    print("Outcomes:", len(dataset["outcomes"]))
