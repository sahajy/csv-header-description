# header_description.py

import csv
from transformers import pipeline

def clean_output(text: str) -> str:
    """Post-process model output to avoid repetition and junk."""
    text = text.strip()
    # Remove extreme repetition
    while "sum of the sum" in text:
        text = text.replace("sum of the sum", "sum")
    # Capitalize first letter
    if text and not text[0].isupper():
        text = text[0].upper() + text[1:]
    return text

def main():
    print("Loading model...")
    generator = pipeline("text2text-generation", model="google/flan-t5-base")

    input_file = "input.csv"
    output_file = "output.txt"

    with open(input_file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader)

    results = []
    for header in headers:
        prompt = f"""
You are an assistant that writes clear explanations for dataset column headers.

Examples:
- Column: Customer_ID → A unique identifier for each customer.
- Column: Order_Date → The date when the order was placed.
- Column: Quantity → The number of items purchased.

Now explain:
- Column: {header} →
"""

        output = generator(prompt, max_new_tokens=30, num_beams=4, do_sample=False)[0]["generated_text"]
        output = clean_output(output)
        line = f"{header} → {output}"
        print(line)
        results.append(line)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(results))

    print(f"\n✅ Clean descriptions saved to {output_file}")


if __name__ == "__main__":
    main()
