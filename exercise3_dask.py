from dask import delayed

@delayed
def calculate_sum(start, end):
    total = 0

    for i in range(start, end + 1):
        total += i * i

    return total

task1 = calculate_sum(1, 25)
task2 = calculate_sum(26, 50)
task3 = calculate_sum(51, 75)
task4 = calculate_sum(76, 100)

final_result = task1 + task2 + task3 + task4

result = final_result.compute()

print("Final sum:", result)