from math import log, sin

def calc(x: int) -> float:
    return str(log(abs(12 * sin(int(x)))))

def get_sum(a: int, b: int) -> str:
    return str(a + b)