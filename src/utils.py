import re
from datetime import datetime


def validate_email(email):

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern, email)


def validate_phone(phone):

    pattern = r'^[6-9]\d{9}$'

    return re.match(pattern, phone)


def today():

    return datetime.now().strftime("%Y-%m-%d")


def current_datetime():

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def clear_entries(entries):

    for entry in entries:
        entry.delete(0, "end")