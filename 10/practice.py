import math


# --- Geometry & Basic Arithmetic ---


def area_of_circle(radius: float) -> float:
    pi = 3.14
    return pi * (radius**2)


def triangle_area(a: float, b: float, c: float) -> float:
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def age_in_days(years: int) -> int:
    return years * 365


def chocolate_distribution(chocolates: int, students: int) -> tuple[int, int]:
    each = chocolates // students
    remaining = chocolates % students
    return (each, remaining)


def water_tank_fill_time(capacity: int, current: int, rate: int) -> int:
    needed = max(0, capacity - current)
    return math.ceil(needed / rate)


def clock_angle(hour: int, minute: int) -> float:
    hour = hour % 12
    minute_angle = minute * 6
    hour_angle = (hour * 30) + (minute * 0.5)
    diff = abs(hour_angle - minute_angle)
    return min(diff, 360 - diff)


# --- Billing & Financial Logic ---


def electricity_bill(units: int) -> int:
    if units <= 100:
        return units * 2
    elif units <= 200:
        return (100 * 2) + ((units - 100) * 3)
    else:
        return (100 * 2) + (100 * 3) + ((units - 200) * 5)


def shopping_discount(bill: float) -> float:
    discount_rate = 0.15 if bill > 2000 else 0.05
    return bill * (1 - discount_rate)


def parking_fee(hours: int) -> int:
    if hours <= 0:
        return 0
    fee = 20 + (hours - 1) * 10
    if hours > 5:
        fee = int(fee * 0.80)
    return fee


def atm_notes(amount: int) -> dict:
    notes = {}
    for denom in (500, 200, 100, 50):
        notes[denom] = amount // denom
        amount %= denom
    return notes


# --- Number Theory & Digit Manipulation ---


def is_neon_number(n: int) -> bool:
    square_digits = [int(d) for d in str(n**2)]
    return sum(square_digits) == n


def is_spy_number(n: int) -> bool:
    digits = [int(d) for d in str(abs(n))]
    return sum(digits) == math.prod(digits)


def is_automorphic_number(n: int) -> bool:
    return str(n**2).endswith(str(n))


def is_harshad_number(n: int) -> bool:
    if n == 0:
        return False
    digit_sum = sum(int(d) for d in str(abs(n)))
    return n % digit_sum == 0


def is_disarium_number(n: int) -> bool:
    digits = str(abs(n))
    total = sum(int(digit) ** idx for idx, digit in enumerate(digits, start=1))
    return total == n
