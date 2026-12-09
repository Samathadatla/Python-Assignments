def area_of_square(side: float) -> float:
    """Returns the area of a square."""
    return side * side
print(area_of_square(7))

def area_of_rectangle(length: float, breadth: float) -> float:
    """Returns the area of a rectangle."""
    return length * breadth
print(area_of_rectangle(7,4))

def area_of_triangle(base: float, height: float) -> float:
    """Returns the area of a triangle."""
    return 0.5 * base * height
print(area_of_triangle(7,4))

def perimeter_of_square(side: float) -> float:
    """Returns the perimeter of a square."""
    return 4 * side
print(area_of_square(7))

def perimeter_of_rectangle(length: float, breadth: float) -> float:
    """Returns the perimeter of a rectangle."""
    return 2 * (length + breadth)


def perimeter_of_triangle(side1: float, side2: float, side3: float) -> float:
    """Returns the perimeter of a triangle."""
    return side1 + side2 + side3


def break_amount(amount: int) -> tuple[int, int, int]:
    """
    Breaks an amount into 1000-unit notes, 500-unit notes, and remaining change.
    Returns (count_1000, count_500, remainder).
    """
    notes_1000, remainder = divmod(amount, 1000)
    notes_500, remaining_change = divmod(remainder, 500)
    return (notes_1000, notes_500, remaining_change)


def convert_seconds(total_seconds: int) -> tuple[int, int, int]:
    """
    Converts total seconds into (hours, minutes, seconds).
    """
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return (hours, minutes, seconds)


def sum_marks(maths: int, physics: int, chemistry: int) -> int:
    """Returns the sum of three subject marks."""
    return maths + physics + chemistry


def average_marks(maths: int, physics: int, chemistry: int) -> float:
    """Returns the average of three subject marks rounded to 2 decimal places."""
    total = sum_marks(maths, physics, chemistry)
    return round(total / 3, 2)
