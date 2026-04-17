import time
def partition_mod1e6():
    modded_partitions = [1]
    n = 1
    while True:  # Search until we find n satisfying 10^6 | p(n)
        p_n = 0
        k = 1
        while True:
            # Generalized pentagonal numbers: k(3k-1)/2, -k(-3k-1)/2 = k(3k+1)/2
            g_k = k * (3 * k - 1) // 2
            g_neg_k = k * (3 * k + 1) // 2

            if g_k > n:
                break  # if n<0, then p(n) = 0. Break so that we don't add infinitely many 0's.
            # Also since we are using lists, negative indexed elements are defined by default,
            # and we must not take them into account.

            # sign = sign((-1)^(k-1)) => k-1 even -> 1, odd -> -1
            sign = 1 if (k - 1) % 2 == 0 else -1
            p_n += sign * modded_partitions[n - g_k]  # Since modded_partition of n-g_k is already modded,
            # we don't need to mod that again.

            if g_neg_k <= n:  # Similar above, negative indexed elements are not defined as zero, but positive
                # whole number so they will affect addition.
                p_n += sign * modded_partitions[n - g_neg_k]

            k += 1

        p_n %= 1000000  # p'(n), modded partition, I discussed in paper.
        modded_partitions.append(p_n)
        if p_n == 0:
            return n
        n += 1


start = time.perf_counter()
n = partition_mod1e6()
print(n)
end = time.perf_counter()
print("Total time elapsed: ", end - start)
