"""
Experiment 04: Introducing Tasks with asyncio.create_task()

Concept: Scheduling multiple coroutines to run concurrently.

Key Terminologies:
- Coroutine: An asynchronous function that can suspend and resume execution.
- Task: An object that schedules and manages a coroutine on the event loop.
- create_task(): Schedules a coroutine to run as an asyncio Task.
- await: Waits for an awaitable to complete.
- Event Loop: Manages and executes asynchronous tasks.
"""

import asyncio
import time


# Define an asynchronous function (coroutine function).
async def check_customer(var_x):
    print(f"Checking customer {var_x}...")

    # Simulate a non-blocking waiting operation.
    await asyncio.sleep(2)

    print(f"Customer check completed: {var_x}")


async def main():
    """Schedule and execute customer checks concurrently."""

    start_time = time.perf_counter()

    # Create and schedule tasks on the event loop.
    customer_task_1 = asyncio.create_task(check_customer(1))
    customer_task_2 = asyncio.create_task(check_customer(2))

    # Wait for both scheduled tasks to complete.
    await customer_task_1
    await customer_task_2

    end_time = time.perf_counter()

    print(f"Total execution time: {end_time - start_time:.2f} seconds")


# Execute the main coroutine using asyncio.run().
asyncio.run(main())


"""
Expected Output:

Checking customer 1...
Checking customer 2...
Customer check completed: 1
Customer check completed: 2
Total execution time: approximately 2 seconds
"""