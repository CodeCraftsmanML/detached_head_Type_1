def modulus(a: int, b: int) -> int | str:
    try:
        return a % b
    except ZeroDivisionError:
        return "Denominator Cannot Be Zero"