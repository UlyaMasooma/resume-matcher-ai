
import unittest
from datetime import datetime

from src.matcher.data_gen import generate_dataset, serialize_dataset


class TestDataGeneration(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.data = generate_dataset(seed=42)
        cls.candidates = cls.data["candidates"]
        cls.jobs = cls.data["jobs"]
        cls.outcomes = cls.data["outcomes"]

    def test_record_counts(self):
        self.assertEqual(len(self.candidates), 300)
        self.assertEqual(len(self.jobs), 60)
        self.assertEqual(len(self.outcomes), 1200)

    def test_unique_ids(self):
        candidate_ids = [c["candidate_id"] for c in self.candidates]
        job_ids = [j["job_id"] for j in self.jobs]

        self.assertEqual(len(candidate_ids), len(set(candidate_ids)))
        self.assertEqual(len(job_ids), len(set(job_ids)))

    def test_candidate_fields(self):
        required = {
            "candidate_id", "city", "years_exp",
            "raw_skills", "resume_text"
        }

        for candidate in self.candidates:
            self.assertEqual(set(candidate.keys()), required)
            self.assertIsInstance(candidate["raw_skills"], list)
            self.assertTrue(candidate["raw_skills"])

    def test_job_fields(self):
        required = {
            "job_id", "title", "required_skills",
            "preferred_skills", "created_at"
        }

        for job in self.jobs:
            self.assertEqual(set(job.keys()), required)
            self.assertEqual(len(job["required_skills"]), 3)
            self.assertEqual(len(job["preferred_skills"]), 2)

    def test_outcome_references(self):
        candidate_ids = {c["candidate_id"] for c in self.candidates}
        job_ids = {j["job_id"] for j in self.jobs}

        for outcome in self.outcomes:
            self.assertIn(outcome["candidate_id"], candidate_ids)
            self.assertIn(outcome["job_id"], job_ids)
            self.assertIn(outcome["shortlisted"], [0, 1])

    def test_duplicate_pairs(self):
        pairs = [
            (o["candidate_id"], o["job_id"])
            for o in self.outcomes
        ]

        self.assertEqual(len(pairs), len(set(pairs)))

    def test_date_range(self):
        start = datetime(2026, 6, 20)
        end = datetime(2026, 12, 20)

        for record in self.jobs:
            date = datetime.fromisoformat(record["created_at"])
            self.assertTrue(start <= date <= end)

        for record in self.outcomes:
            date = datetime.fromisoformat(record["applied_at"])
            self.assertTrue(start <= date <= end)

    def test_reproducibility(self):
        second_data = generate_dataset(seed=42)

        self.assertEqual(
            serialize_dataset(self.data),
            serialize_dataset(second_data)
        )


if __name__ == "__main__":
    unittest.main()
