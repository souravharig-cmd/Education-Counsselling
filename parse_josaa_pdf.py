"""
JoSAA Rank Data Parser
Extracts opening/closing rank tables from JoSAA PDF allotment documents
and converts them into clean structured CSV format.

Usage:
    python parse_josaa_pdf.py <path_to_pdf> <output_csv>
"""

import sys
import re
import pandas as pd
import pdfplumber


def extract_tables_from_pdf(pdf_path):
    """Extract all tables from every page of the PDF."""
    all_rows = []
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            tables = page.extract_tables()
            for table in tables:
                for row in table:
                    if row:
                        all_rows.append(row)
    return all_rows


def clean_row(row):
    """Remove None values and strip whitespace from each cell."""
    return [str(cell).strip() if cell else "" for cell in row]


def parse_rank_table(raw_rows):
    """
    Convert raw extracted rows into structured records.

    NOTE: Adjust the column mapping below once you see your actual PDF's
    column order — it varies slightly by year. Expected JoSAA-style
    columns are usually:
    Institute | Branch | Seat Type | Gender | Opening Rank | Closing Rank
    """
    records = []
    for row in raw_rows:
        row = clean_row(row)
        if len(row) < 6:
            continue

        # Skip header rows
        if "Institute" in row[0] or "Opening" in str(row):
            continue

        institute, branch, seat_type, gender, opening_rank, closing_rank = row[:6]

        # Clean numeric ranks (remove commas, stray characters)
        opening_rank = re.sub(r"[^\d]", "", opening_rank)
        closing_rank = re.sub(r"[^\d]", "", closing_rank)

        if not opening_rank or not closing_rank:
            continue

        records.append({
            "institute": institute,
            "branch": branch,
            "category": seat_type,
            "gender": gender,
            "opening_rank": int(opening_rank),
            "closing_rank": int(closing_rank),
        })
    return records


def main():
    if len(sys.argv) != 3:
        print("Usage: python parse_josaa_pdf.py <input_pdf> <output_csv>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_csv = sys.argv[2]

    print(f"Reading PDF: {pdf_path}")
    raw_rows = extract_tables_from_pdf(pdf_path)
    print(f"Extracted {len(raw_rows)} raw rows")

    records = parse_rank_table(raw_rows)
    print(f"Parsed {len(records)} clean records")

    df = pd.DataFrame(records)
    df.to_csv(output_csv, index=False)
    print(f"Saved to {output_csv}")

    if len(df) > 0:
        print("\nSample data:")
        print(df.head())
    else:
        print("\nWARNING: No records parsed. You likely need to adjust")
        print("the column mapping in parse_rank_table() to match your")
        print("PDF's actual layout. Try printing raw_rows[:10] to inspect")
        print("the real structure first.")


if __name__ == "__main__":
    main()
