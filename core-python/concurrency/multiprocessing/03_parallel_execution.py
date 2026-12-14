
"""
Experiment 03: Parallel Execution Using Multiprocessing
Concept: Distributing a CPU-bound task across multiple processes.

Key Terminologies:
- CPU-Bound Task: A task that primarily depends on CPU computation.
- Parallel Execution: Executing multiple tasks at the same time.
- Workload Distribution: Dividing a large task into smaller chunks.
- Process Management: Creating, starting, and joining multiple processes.
- Queue: Collecting results returned by individual processes.
"""

import multiprocessing
import time
import math


def is_prime(number):
    """Check whether a number is prime."""

    if number < 2:
        return False

    # Check divisors only up to the square root of the number.
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            return False

    return True


def count_primes(start, end):
    """Count prime numbers within the given range (end exclusive)."""

    count = 0

    for number in range(start, end):
        if is_prime(number):
            count += 1

    return count


def worker(start, end, result_queue):
    """Process a specific range and send its result to the queue."""

    result = count_primes(start, end)

    # Send the calculated result back to the main process.
    result_queue.put(result)


if __name__ == "__main__":

    # Divide the complete workload into three smaller ranges.
    ranges = [
        (2, 50_000),
        (50_000, 100_000),
        (100_000, 150_000)
    ]

    # Create a queue to collect results from child processes.
    result_queue = multiprocessing.Queue()

    # Maintain references to all created processes.
    processes = []

    # Start measuring execution time.
    start_time = time.perf_counter()

    # Create and start a separate process for each range.
    for start, end in ranges:

        process = multiprocessing.Process(
            target=worker,
            args=(start, end, result_queue)
        )

        processes.append(process)
        process.start()

    # Wait for all child processes to complete.
    for process in processes:
        process.join()

    # Collect individual results and calculate the final count.
    total = sum(result_queue.get() for _ in processes)

    # Calculate total execution time.
    elapsed = time.perf_counter() - start_time

    print("Prime count:", total)
    print(f"Multiprocessing time: {elapsed:.2f} seconds.")

    # Close the queue after all results have been collected.
    result_queue.close()


"""
Expected Output:

Prime count: 13848
Multiprocessing time: 0.82 seconds.
"""
