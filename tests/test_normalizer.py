
import unittest

from src.matcher.taxonomy.normalizer import (
    load_taxonomy,
    build_reverse_lookup,
    normalize_skill,
    normalize_skills
)


class TestSkillNormalizer(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.taxonomy = load_taxonomy()
        cls.lookup = build_reverse_lookup(cls.taxonomy)

    def test_taxonomy_loaded(self):
        self.assertIsInstance(self.taxonomy, dict)
        self.assertGreater(len(self.taxonomy), 0)

    def test_alias_normalization(self):
        self.assertEqual(normalize_skill("Python3", self.lookup), "python")
        self.assertEqual(normalize_skill("JS", self.lookup), "javascript")
        self.assertEqual(normalize_skill("SKLEARN", self.lookup), "scikit-learn")

    def test_case_insensitive(self):
        self.assertEqual(normalize_skill("PYTHON", self.lookup), "python")
        self.assertEqual(normalize_skill("JaVaScRiPt", self.lookup), "javascript")

    def test_unknown_skill(self):
        self.assertIsNone(normalize_skill("unknown-skill", self.lookup))

    def test_empty_skill(self):
        self.assertIsNone(normalize_skill("", self.lookup))
        self.assertIsNone(normalize_skill("   ", self.lookup))

    def test_non_string_skill(self):
        self.assertIsNone(normalize_skill(None, self.lookup))

    def test_duplicate_removal(self):
        skills = ["Python", "python3", "PY", "JavaScript", "JS"]

        result = normalize_skills(skills, self.lookup)

        self.assertEqual(result, ["python", "javascript"])

    def test_unknown_skills_ignored(self):
        skills = ["Python", "unknown", "Docker"]

        result = normalize_skills(skills, self.lookup)

        self.assertEqual(result, ["python", "docker"])


if __name__ == "__main__":
    unittest.main()
