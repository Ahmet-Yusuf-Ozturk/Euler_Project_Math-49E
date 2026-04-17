import time

with open('./0067_triangle.txt', 'r') as f:
    lines = f.read().splitlines()

triangle = []  # Created a list for storing triangle row wise.
for line in lines:
    row = list(map(int, line.split()))
    triangle.append(row)
# If triangle is something like  1
#                               2 3
# it is stored as [[1],[2,3]]


def max_path_sum_ii(triangle):
    for i in range(len(triangle) - 2, -1, -1):  # We are incrementing -1 to go from bottom to top.
        for j in range(len(triangle[i])):  # Iterating through the whole row.
            triangle[i][j] += max(triangle[i + 1][j], triangle[i + 1][j + 1])  # Our trick discussed in pdf deeply.
    return triangle[0][0]  # After modifying whole triangle, very top element becomes the maximum path sum


start = time.perf_counter()
result = max_path_sum_ii(triangle)
end = time.perf_counter()
print(f"Total time spend: {end-start} seconds")
print(result)   # Returns -> 7273
