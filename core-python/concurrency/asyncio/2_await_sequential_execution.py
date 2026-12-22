"""
Experiment 02: Using await in Asyncio
Concept: Executing multiple coroutines sequentially using await.

Key Terminologies:
- await: Suspends the current coroutine until the awaited operation completes.
- Sequential Execution: Executing tasks one after another.
- main(): The main coroutine responsible for coordinating execution.
- Coroutine: An asynchronous function that can be paused and resumed.
"""

import asyncio


# Define an asynchronous function (coroutine function).
async def check_customer(var_x):
    print(f"Checking customer {var_x}...")
    print(f"Customer {var_x} check completed.")


async def main():
    """Coordinate the sequential execution of coroutines."""

    # Each coroutine completes before the next one starts.
    await check_customer(1)
    await check_customer(2)
    await check_customer(3)


# Execute the main coroutine using asyncio.run().
asyncio.run(main())


"""
Expected Output:

Checking customer 1...
Customer 1 check completed.
Checking customer 2...
Customer 2 check completed.
Checking customer 3...
Customer 3 check completed.
"""
