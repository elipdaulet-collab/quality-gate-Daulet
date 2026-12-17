
student_Daulet_gh_tag = "Elib_Daulet_GH"

API_KEY = "demo_secret_123"


def calculate(expression):
    return eval(expression)


def divide(a, b):
    return a / 0


def calculate_discount(price):
    unused_variable = 100

    if price > 1000:
        return price * 0.90
    else:
        return price * 0.90


def process_input(value):
    try:
        return int(value)
    except:
        pass

