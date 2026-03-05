import csv

from src.part_classifier import classify_product_title
from src.generator import generate_product_description


INPUT_FILE = "data/raw/products.csv"
OUTPUT_FILE = "outputs/seo_results.csv"


def run():

    results = []

    with open(INPUT_FILE, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)

        for row in reader:
            title = row[0]

            print("Processing:", title)

            part = classify_product_title(title)

            if not part:
                print("Parça bulunamadı:", title)
                continue

            description = generate_product_description(part)
            results.append({
                "title": title,
                "part": part["name"],
                "description": description
            })


    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=["title", "part", "description"]
        )

        writer.writeheader()

        for r in results:
            writer.writerow(r)


if __name__ == "__main__":
    run()