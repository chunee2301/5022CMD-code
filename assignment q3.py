import threading
import time

# Factorial Function
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


# Thread Task
def factorial_task(number, results):
    start_time = time.perf_counter_ns()

    value = factorial(number)

    end_time = time.perf_counter_ns()

    results[number] = {
        "factorial": value,
        "start": start_time,
        "end": end_time
    }


# Multithreading Experiment
def multithreading_test():
    rounds = 10
    total_times = []

    for round_num in range(1, rounds + 1):
        results = {}

        thread1 = threading.Thread(
            target=factorial_task,
            args=(50, results)
        )

        thread2 = threading.Thread(
            target=factorial_task,
            args=(100, results)
        )

        thread3 = threading.Thread(
            target=factorial_task,
            args=(200, results)
        )

        # Start Threads
        thread1.start()
        thread2.start()
        thread3.start()

        # Wait for Threads to Finish
        thread1.join()
        thread2.join()
        thread3.join()

        # Calculate Total Time
        start_time = min(
            results[num]["start"]
            for num in results
        )

        end_time = max(
            results[num]["end"]
            for num in results
        )

        elapsed = end_time - start_time

        total_times.append(elapsed)

        print(f"Round {round_num}")
        print(f"Total Time: {elapsed} ns")

    average = sum(total_times) / rounds

    print("\nAverage Time (Multithreading)")
    print(f"{average:.2f} ns")


# Sequential Experiment
def sequential_test():
    rounds = 10
    total_times = []

    for round_num in range(1, rounds + 1):
        start_time = time.perf_counter_ns()

        factorial(50)
        factorial(100)
        factorial(200)

        end_time = time.perf_counter_ns()

        elapsed = end_time - start_time

        total_times.append(elapsed)

        print(f"Round {round_num}")
        print(f"Total Time: {elapsed} ns")

    average = sum(total_times) / rounds

    print("\nAverage Time (Sequential)")
    print(f"{average:.2f} ns")


# Main Program
print("MULTITHREADING TEST")

multithreading_test()

print("\n")

print("SEQUENTIAL TEST")

sequential_test()