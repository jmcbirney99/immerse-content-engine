#!/usr/bin/env python3
"""
CSV Export Script for Immerse Project Tracking
Converts markdown time tracking table to CSV format
"""

import re
import csv
import sys
from pathlib import Path

def parse_markdown_table(file_path):
    """Parse the markdown table from project-tracking.md"""

    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Find the time tracking table
    table_pattern = r'\| Date \| Hours \| Category.*?\n\|[-\|\s]+\|\s*\n((?:\|.*?\|\s*\n)+)'
    match = re.search(table_pattern, content, re.DOTALL)

    if not match:
        print("No time tracking table found in the markdown file")
        return []

    table_rows = match.group(1).strip().split('\n')
    data = []

    for row in table_rows:
        if row.strip():
            # Split by | and clean up
            cells = [cell.strip() for cell in row.split('|')[1:-1]]  # Remove empty first/last elements
            if len(cells) >= 6:  # Ensure we have all required columns
                # Replace \| with | in deliverables (our pipe separator for multiple items)
                cells[3] = cells[3].replace(' \\| ', '|')
                data.append(cells)

    return data

def export_to_csv(data, output_path):
    """Export parsed data to CSV file"""

    headers = ['Date', 'Hours', 'Category', 'Key_Deliverables', 'Notes', 'Expenses', 'Status']

    with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        writer.writerows(data)

def main():
    # File paths
    markdown_file = Path(__file__).parent / 'project-tracking.md'
    csv_file = Path(__file__).parent / 'time-tracking.csv'

    if not markdown_file.exists():
        print(f"Error: {markdown_file} not found")
        sys.exit(1)

    # Parse and export
    try:
        data = parse_markdown_table(markdown_file)
        if data:
            export_to_csv(data, csv_file)
            print(f"Successfully exported {len(data)} rows to {csv_file}")
            print(f"CSV file created: {csv_file}")
        else:
            print("No data found to export")
    except Exception as e:
        print(f"Error during export: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()