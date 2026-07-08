def calculate_total(price, quantity):
    tax = 0.18
    return price * quantity * (1 + tax)


def greet_user(name):
    return f"Hello, {name}!"