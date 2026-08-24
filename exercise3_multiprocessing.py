from multiprocessing import Process, Queue

def calculate_sum(start, end, queue):
    total = 0

    for i in range(start, end + 1):
        total += i * i

    queue.put(total)

if __name__ == "__main__":
    queue = Queue()

    ranges = [
        (1, 25),
        (26, 50),
        (51, 75),
        (76, 100)
    ]

    processes = []

    for start, end in ranges:
        process = Process(
            target=calculate_sum,
            args=(start, end, queue)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    total = 0

    for _ in processes:
        total += queue.get()

    print("Final sum:", total)