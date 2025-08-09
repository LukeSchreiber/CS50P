# outdated.py

def main():
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    while True:
        date_str = input("Date: ").strip()

        try:
            # Try numeric format: M/D/YYYY
            if "/" in date_str:
                month, day, year = date_str.split("/")
                month = int(month)
                day = int(day)
                year = int(year)
                if 1 <= month <= 12 and 1 <= day <= 31:
                    print(f"{year:04}-{month:02}-{day:02}")
                    break

            # Try text format: Month D, YYYY
            elif "," in date_str:
                month_name, day_year = date_str.split(" ", 1)
                day_str, year_str = day_year.split(",")
                month = months.index(month_name) + 1  # 1-based index
                day = int(day_str.strip())
                year = int(year_str.strip())
                if 1 <= day <= 31:
                    print(f"{year:04}-{month:02}-{day:02}")
                    break

        except (ValueError, IndexError):
            pass  # Fall through to reprompt if parsing fails

        # if invalid
        continue


if __name__ == "__main__":
    main()
