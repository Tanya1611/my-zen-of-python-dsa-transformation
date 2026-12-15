
"""
Experiment: Concurrent Execution Using ThreadPoolExecutor
Concept: Managing multiple concurrent tasks using a thread pool.

Key Terminologies:
- Executor: A high-level interface for managing asynchronous tasks.
- ThreadPoolExecutor: Manages a pool of worker threads.
- Worker Thread: A thread responsible for executing an assigned task.
- max_workers: Maximum number of worker threads in the pool.
- map(): Distributes a function across multiple input items.
- Future: Represents the result of a task that may complete later.
"""

from concurrent.futures import ThreadPoolExecutor
import time


def check_service(service_name):
    """Simulate checking the health of a service."""

    print(f"Checking {service_name}...")

    time.sleep(2)  # Simulate network waiting (I/O-bound task).

    return f"{service_name}: healthy"


# Services to be monitored concurrently.
services = [
    "Customer API",
    "Payment API",
    "Inventory API"
]


# Create a thread pool with a maximum of three worker threads.
with ThreadPoolExecutor(max_workers=3) as executor:

    # Submit tasks and collect their results.
    results = executor.map(check_service, services)

    # Retrieve and print results.
    for result in results:
        print(result)


# The context manager waits for submitted tasks to complete.
print("All checks completed.")


"""
Expected Output:

Checking Customer API...
Checking Payment API...
Checking Inventory API...
Customer API: healthy
Payment API: healthy
Inventory API: healthy
All checks completed.
"""
