from datetime import datetime


def input_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def input_int(prompt, lo, hi):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and lo <= int(value) <= hi:
            return int(value)
        print(f"Enter a number between {lo} and {hi}.")


def input_choice(prompt, options):
    while True:
        value = input(prompt).strip().upper()
        if value in options:
            return value
        print(f"Choose one of: {', '.join(options)}")


def input_phone(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and len(value) == 10:
            return value
        print("Phone must be exactly 10 digits.")


def input_date(prompt):
    while True:
        value = input(prompt).strip()
        try:
            datetime.strptime(value, "%d-%m-%Y")
            return value
        except ValueError:
            print("Invalid date. Use DD-MM-YYYY.")


def input_time(prompt):
    while True:
        value = input(prompt).strip()
        try:
            datetime.strptime(value, "%H:%M")
            return value
        except ValueError:
            print("Invalid time. Use HH:MM (24-hour).")
