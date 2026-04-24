def true_division(a : int, b: int) -> float | str:
    try:
        return a / b
    except ZeroDivisionError:
        return "Denominator Cannot Be Zero" 
        