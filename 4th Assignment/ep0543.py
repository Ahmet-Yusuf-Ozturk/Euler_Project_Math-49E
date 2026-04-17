"""primes = {2,3}
def isPrime(n):
    global primes
    if n < 2:
        return False
    elif n == 2:
        return True
    elif n == 3:
        return True
    for prime in primes:
        if n == prime:
            return True
        elif n%prime == 0:
            return False
    primes.add(n)
    return True"""

"""for i in range(1,100,6):
    isPrime(i-2)
    isPrime(i)

print(isPrime(49))
print(primes)


# Will be changed!! We don't need to call function
def P(n,k):
    if n<2*k:
        return 0
    if k==1:
        a = isPrime(n)
        return 1 if a else 0
    elif k==2:
        if (n&1)==0:
            return 1
        else:
            return 1 if isPrime(n-2) else 0
    else:
        return 1 # already > 7 because n>=7 by first if statement"""



"""def prime_ct(n):
    return sum(1 for i in range(2, n + 1) if isPrime(i))"""

"""def S(n):
    sum_ = sum(i//2 - 2 for i in range(7, n+1))
    for k in [1,2,3]:
        if k == 1:
            sum_ += prime_ct(n)
        elif k == 2:
            sum_ += sum(P(i,2) for i in range(1, n+1))
        else:
            if n == 6:
                sum_ += 1
                break
    return sum_"""


"""def S(n):
    sum_ = ((n-4)**2//4) if n%2 == 0 else ((n-3)*(n-5)//4)
    for k in [1,2]:
        if k == 1:
            sum_ += prime_ct(n)
        else:
            sum_ += sum(P(i, 2) for i in range(1, n + 1))
    return sum_"""

import time
import bisect
import torch
start = time.perf_counter()

fib_n = [0]*44
fib_n[0] = 1
fib_n[1] = 1
for i in range(2,44):
    fib_n[i] = fib_n[i-1]+fib_n[i-2]

max_fib = fib_n[43]

sieve = torch.ones(max_fib + 1, dtype=torch.bool, device='cuda')  # Doing operations in vram may not only help if we parallel process but also torch is highly optimized library.
sieve[4::2] = False
for p in range(3, int(max_fib**(1/2)) + 1, 2):
    if sieve[p]:
        sieve[p*p :: 2*p] = False

primes_list = torch.nonzero(sieve).squeeze().cpu().tolist()
sum__ = 0

for i in range(2,44):
    target = fib_n[i]
    """a = S(fib_n[i])"""

    # k = 1 case
    pi_target = bisect.bisect_right(primes_list,target) # Binary search for opt

    # k = 2 case
    pi_minus_2 = bisect.bisect_right(primes_list, target - 2) if target >= 4 else 0
    p2_sum = (target // 2) + max(0, pi_minus_2 - 1) if target >= 4 else (1 if target >= 2 else 0)
    # k = 3 case
    geom_sum = ((target - 4) ** 2 // 4) if target % 2 == 0 else ((target - 3) * (target - 5) // 4) # Integer lattice part

    a = pi_target + p2_sum + (geom_sum if target >= 6 else 0) - 1

    sum__ += a

print(sum__)
end = time.perf_counter()

print("Total time:", end - start)