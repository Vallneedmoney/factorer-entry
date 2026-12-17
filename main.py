import os
from math import gcd, isqrt, prod

# Prime gaps for the 168 primes below 1000, decoded once at startup.
_GAPS = b'\x02\x01\x02\x02\x04\x02\x04\x02\x04\x06\x02\x06\x04\x02\x04\x06\x06\x02\x06\x04\x02\x06\x04\x06\x08\x04\x02\x04\x02\x04\x0e\x04\x06\x02\n\x02\x06\x06\x04\x06\x06\x02\n\x02\x04\x02\x0c\x0c\x04\x02\x04\x06\x02\n\x06\x06\x06\x02\x06\x04\x02\n\x0e\x04\x02\x04\x0e\x06\n\x02\x04\x06\x08\x06\x06\x04\x06\x08\x04\x08\n\x02\n\x02\x06\x04\x06\x08\x04\x02\x04\x0c\x08\x04\x08\x04\x06\x0c\x02\x12\x06\n\x06\x06\x02\x06\n\x06\x06\x02\x06\x06\x04\x02\x0c\n\x02\x04\x06\x06\x02\x0c\x04\x06\x08\n\x08\n\x08\x06\x06\x04\x08\x06\x04\x08\x04\x0e\n\x0c\x02\n\x02\x04\x02\n\x0e\x04\x02\x04\x0e\x04\x02\x04\x14\x04\x08\n\x08\x04\x06\x06\x0e\x04\x06\x06\x08\x06'
PRIMES = []
_s = 0
for _g in _GAPS:
    _s += _g
    PRIMES.append(_s)
PRIMORIAL = prod(PRIMES)

_cache = {}


def is_prime(n):
    """Deterministic Miller-Rabin for n < 2**64 (n > 10**6 here)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 2152302898747:
        bases = (2, 3, 5, 7, 11)
    elif n < 341550071728321:
        bases = (2, 3, 5, 7, 11, 13, 17)
    else:
        bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """Pollard-Brent with batched gcd; deterministic restarts."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            i = r
            while i >= 4:
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                i -= 4
            while i:
                y = (y * y + c) % n
                i -= 1
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > 128:
                    lim = 128
                i = lim
                while i >= 4:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i -= 4
                while i:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i -= 1
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def factor(n):
    """Sorted tuple of prime factors of n, with multiplicity."""
    hit = _cache.get(n)
    if hit is not None:
        return hit
    orig = n
    out = []
    g = gcd(n, PRIMORIAL)
    if g > 1:
        rem = g
        for p in PRIMES:
            if p * p > rem:
                break
            if rem % p == 0:
                rem //= p
                while n % p == 0:
                    out.append(p)
                    n //= p
        if rem > 1:
            while n % rem == 0:
                out.append(rem)
                n //= rem
    if n > 1:
        if n < 1000000:
            out.append(n)
        else:
            r = isqrt(n)
            if r * r == n:
                out.extend(factor(r))
                out.extend(factor(r))
            elif is_prime(n):
                out.append(n)
            else:
                r = round(n ** (1 / 3))
                if r * r * r == n:
                    out.extend(factor(r))
                    out.extend(factor(r))
                    out.extend(factor(r))
                else:
                    d = rho(n)
                    out.extend(factor(d))
                    out.extend(factor(n // d))
    out.sort()
    res = tuple(out)
    _cache[orig] = res
    return res


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read().split()
    nums = list(map(int, data[1:1 + int(data[0])]))
    lines = []
    seen = {}
    for n in nums:
        line = seen.get(n)
        if line is None:
            line = ' '.join(map(str, factor(n)))
            seen[n] = line
        lines.append(line)
    out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
    with open('/output/' + out_name, 'w') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
