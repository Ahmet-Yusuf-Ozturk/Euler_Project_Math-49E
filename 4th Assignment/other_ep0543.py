import math
"""https://projecteuler.net/quote_post=450544"""

class Query:
    __slots__ = ['N', 'A', 'Sign'] # Memory optimization: bounds memory usage and speeds up object creation

    def __init__(self, N, A, Sign):
        self.N = N
        self.A = A
        self.Sign = Sign

    def __lt__(self, other):
        if self.N != other.N:
            return self.N < other.N
        return self.A < other.A


class FW:

    # Binary index tree: Similar optimization to binary seach I have performed
    def __init__(self, n):
        self.n = n
        self.tree = [0] * n

    def add(self, i, k):
        while i < self.n:
            self.tree[i] += k
            i |= (i + 1)

    def ask(self, r):
        res = 0
        while r >= 0:
            res += self.tree[r]
            r = (r & (r + 1)) - 1
        return res


class PrimeCounter:
    def __init__(self):
        self.primes = []
        self.mnprimes = []
        self.res = 0
        self.y = 0
        self.queries = []

    def count_primes(self, n):
        if n < 2: return 0
        self.y = int(math.pow(n, 0.64))  # O(N) -> O(N**0.64) Different way of sieve, I need to study deeper.
        if n < 100: self.y = n

        self.primes = []
        self.mnprimes = [-1] * (self.y + 1)
        self.res = 0

        # Linear Sieve but since the reason of inline comment above it searches only up to 650000 instead of 433*10**6
        for i in range(2, self.y + 1):
            if self.mnprimes[i] == -1:
                self.mnprimes[i] = len(self.primes)
                self.primes.append(i)
            for j in self.primes:
                if i * j > self.y: break
                self.mnprimes[i * j] = self.primes.index(j)  # Index of j
                if i % j == 0: break

        if n < 100: return len(self.primes)

        s = n // self.y
        for p in self.primes:
            if p > s: break
            self.res += 1

        ssz = self.res
        ptr = len(self.primes) - 1
        for i in range(ssz, len(self.primes)):
            while ptr >= i and self.primes[i] * self.primes[ptr] > n:
                ptr -= 1
            if ptr < i: break
            self.res -= (ptr - i + 1)

        self.queries = []
        self._phi(n, ssz - 1, 1)
        self.queries.sort()

        ind = 2
        sz = len(self.primes)
        fw = FW(sz)
        for q in self.queries:
            while ind <= q.N:
                fw.add(sz - 1 - self.mnprimes[ind], 1)
                ind += 1
            self.res += (fw.ask(sz - q.A - 2) + 1) * q.Sign

        return self.res - 1

    def _phi(self, n, a, sign):
        if n == 0: return
        if a == -1:
            self.res += n * sign
            return
        if n <= self.y:
            self.queries.append(Query(n, a, sign))
            return
        self._phi(n, a - 1, sign)
        self._phi(n // self.primes[a], a - 1, -sign)


def is_prime(x):
    if x < 2: return False
    if x % 2 == 0: return x == 2
    if x % 3 == 0: return x == 3
    d = 4
    i = 5
    while i * i <= x:
        if x % i == 0: return False
        d = 6 - d
        i += d
    return True


def S(n):
    if n <= 6:
        return [0, 0, 1, 2, 3, 5, 7][n]
    pc = PrimeCounter()
    e = (n & 1) == 0
    h = n >> 1
    adjust = 1 if is_prime(n - (0 if e else 0)) else 0  # Parity logic correction
    # Note: Refined logic to match the C# expression exactly
    ip_val = 1 if is_prime(n - (1 if e else 0)) else 0
    return (pc.count_primes(n) << 1) + h * h + h - (n - 3) * 2 - 4 - ip_val + (0 if e else h)


def main():
    import time
    start = time.perf_counter()
    n = 44
    total_sum = 0
    a, b = 1, 1
    for _ in range(n - 1):
        total_sum += S(b)
        a, b = b, a + b

    end = time.perf_counter()
    print(f"{total_sum}  {(end - start)} s")


if __name__ == "__main__":
    main()