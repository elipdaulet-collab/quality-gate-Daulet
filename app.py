

import os
import ast

student_Daulet_gh_tag = "Elib_Daulet_GH"


def get_api_key():
    return os.getenv("API_KEY", "")


def calculate(expression):
    return ast.literal_eval(expression)


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


def calculate_discount(price):
    return price * 0.90


def process_input(value):
    try:
        return int(value)
    except ValueError:
        return None


