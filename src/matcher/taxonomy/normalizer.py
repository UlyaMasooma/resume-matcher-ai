
import json
from pathlib import Path


# Locate taxonomy file
TAXONOMY_PATH = Path(__file__).resolve().parents[3] / "data" / "taxonomy.json"


def load_taxonomy():
    """Load skill taxonomy from JSON file."""
    with open(TAXONOMY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def build_reverse_lookup(taxonomy):
    """Map every skill alias to its canonical skill name."""
    lookup = {}

    for canonical_skill, aliases in taxonomy.items():
        lookup[canonical_skill.lower().strip()] = canonical_skill

        for alias in aliases:
            normalized_alias = alias.lower().strip()
            lookup[normalized_alias] = canonical_skill

    return lookup


def normalize_skill(skill, lookup):
    """Normalize one skill using the reverse lookup dictionary."""
    if not isinstance(skill, str):
        return None

    cleaned_skill = skill.lower().strip()

    if not cleaned_skill:
        return None

    return lookup.get(cleaned_skill)


def normalize_skills(skills, lookup):
    """Normalize multiple skills and remove duplicates."""
    normalized = []

    for skill in skills:
        canonical_skill = normalize_skill(skill, lookup)

        if canonical_skill and canonical_skill not in normalized:
            normalized.append(canonical_skill)

    return normalized
