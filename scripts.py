def calculate_years(year):

    last_digit = year % 10
    last_two_digits = year % 100
    if last_two_digits >= 10 and last_two_digits <= 20:
        return f'{year} лет'
    elif last_digit == 1:
        return f'{year} год'
    elif last_digit >= 2 and last_digit <= 4:
        return f'{year} года'
    else:
        return f'{year} лет'



