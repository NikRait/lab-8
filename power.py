def power(base: float, exp: int):
    if exp == 1:
        return base # base case
    elif exp == 0:
        return 1
    else:
        return base * power(base, exp - 1) #recursive step
