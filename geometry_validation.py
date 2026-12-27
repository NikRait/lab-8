from math import isfinite


def validate_lengths(*lengths: float) -> None:
    """Вызывает ValueError для отрицательных или неконечных размеров."""
    for length in lengths:
        if not isfinite(length) or length < 0:
            raise ValueError("Размеры фигуры должны быть конечными и неотрицательными.")
