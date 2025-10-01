# months_simple.py
# A tiny script to display months and (optionally) parse a date to show its month

from datetime import datetime

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

def show_months():
    print("Months of the year:")
    for i, name in enumerate(MONTHS, start=1):
        print(f"{i:2d}. {name}")

def month_name_from_index(index: int) -> str:
    if 1 <= index <= 12:
        return MONTHS[index - 1]
    raise ValueError("Month index must be in 1..12")

def parse_date_and_show_month(date_str: str) -> None:
    try:
        dt = datetime.fromisoformat(date_str)
        name = month_name_from_index(dt.month)
        print(f"Parsed date: {dt.date()} -> Month: {name}")
    except Exception as e:
        print(f"Could not parse date '{date_str}': {e}")

def main():
    print("Months (simple one-file tool)")
    show_months()
    print()
    date_input = input("Optional: enter an ISO date (YYYY-MM-DD) to show its month, or press Enter to skip: ").strip()
    if date_input:
        parse_date_and_show_month(date_input)

if __name__ == "__main__":
    main()
