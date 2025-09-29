from math import sqrt

# LISTA DE PRIMO ATÉ N
def compute_primes(n: int):
    n = int(n)
    if n < 2:
        return []
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0:2] = b'\x00\x00'
    for p in range(2, int(sqrt(n)) + 1):
        if sieve[p]:
            step = p
            start = p * p
            sieve[start:n+1:step] = b'\x00' * (((n - start) // step) + 1)
    return [i for i, ok in enumerate(sieve) if ok]

# FATORIAL
def factorial(n: int):
    n = int(n)
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r

# FIBONACCI
def fibonacci(n: int):
    n = int(n)
    if n < 0:
        raise ValueError("Fibonacci não definido para negativos")
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

# MÁXIMO DIVISOR COMUM
def gcd(a: int, b: int):
    a, b = int(a), int(b)
    while b:
        a, b = b, a % b
    return a

# POTÊNCIA MODULAR
def modexp(base: int, exp: int, mod: int):
    base, exp, mod = int(base), int(exp), int(mod)
    if mod <= 0:
        raise ValueError("Módulo deve ser positivo")
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp //= 2
        base = (base * base) % mod
    return result
