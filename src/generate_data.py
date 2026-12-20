from src.matcher.data_gen import generate_dataset, serialize_dataset
import os


def main():
    dataset = generate_dataset(seed=42)
    files = serialize_dataset(dataset)

    os.makedirs("data/synthetic", exist_ok=True)

    for filename, content in files.items():
        with open(
            f"data/synthetic/{filename}.jsonl",
            "wb"
        ) as file:
            file.write(content)

    print("Dataset generated successfully!")
    print("Candidates:", len(dataset["candidates"]))
    print("Jobs:", len(dataset["jobs"]))
    print("Outcomes:", len(dataset["outcomes"]))


if __name__ == "__main__":
    main()