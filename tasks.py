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
