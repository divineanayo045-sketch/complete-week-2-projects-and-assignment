#!/usr/bin/env python3
"""
CSV Data Analyzer - Mini Project 2
Reads CSV and prints stats.
"""

import csv
import sys

def read_csv(filename):
    """Read CSV file and return list of rows as dictionaries"""
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        data = list(reader)
    return data

def is_numeric_column(data, column_name):
    """Check if a column has only numbers"""
    for row in data:
        value = row[column_name].strip()
        if value == '': # skip empty cells
            continue
        try:
            float(value) # try convert to number
        except ValueError:
            return False # if it fails, not numeric
    return True # all values are numbers

def calculate_stats(numbers):
    """Calculate stats for a list of numbers"""
    nums = [float(n) for n in numbers if n.strip()!= '']
    return {
        'count': len(nums),
        'sum': sum(nums),
        'mean': sum(nums) / len(nums),
        'min': min(nums),
        'max': max(nums)
    }

def main():
    # 1. Get filename
    filename = input("Enter CSV filename: ")

    # 2. Read data
    data = read_csv(filename)
    columns = list(data[0].keys())

    # 3. Separate numeric vs non-numeric columns
    numeric_cols = []
    text_cols = []

    for col in columns:
        if is_numeric_column(data, col):
            numeric_cols.append(col)
        else:
            text_cols.append(col)

    # 4. Print HEADER
    print("\nCSV ANALYSIS REPORT")
    print("=" * 50)
    print(f"File: {filename}")
    print(f"Total rows: {len(data)}")
    print(f"Total columns: {len(columns)}\n")

    # 5. Print NUMERIC COLUMNS section
    print("NUMERIC COLUMNS:")
    print("-" * 40)

    for col in numeric_cols:
        col_values = [row[col] for row in data]
        stats = calculate_stats(col_values)

        print(f"\nColumn: {col} |")
        print("-" * 40)
        print(f"Count : {stats['count']}")
        print(f"Sum : {stats['sum']:.2f}")
        print(f"Mean : {stats['mean']:.2f}")
        print(f"Min : {stats['min']:.2f}")
        print(f"Max : {stats['max']:.2f}")

    # 6. Print NON-NUMERIC COLUMNS section
    print("\nNON-NUMERIC COLUMNS:")
    print("-" * 40)

    for col in text_cols:
        col_values = [row[col] for row in data]
        unique_count = len(set(col_values))
        print(f"\nColumn: {col} - {len(col_values)} values, {unique_count} unique")

if __name__ == "__main__":
    main()