"""
Experiment 03: Asynchronous Waiting Using asyncio.sleep()
Concept: Understanding non-blocking delays and sequential coroutine execution.

Key Terminologies:
- asyncio.sleep(): Suspends the current coroutine without blocking the event loop.
- Non-blocking: Allows the event loop to perform other work while a coroutine waits.
- await: Suspends the current coroutine until an awaitable completes.
- Sequential Execution: Executes coroutines one after another.
- Event Loop: Manages and schedules asynchronous operations.
"""

import asyncio


# Define an asynchronous function (coroutine function).
async def check_customer(var_x):
    print(f"Checking customer {var_x}...")

    # Simulate a non-blocking waiting operation.
    await asyncio.sleep(2)

    print(f"Customer check completed: {var_x}")


async def main():
    """Execute customer checks sequentially."""

    await check_customer(1)
    await check_customer(2)


# Execute the main coroutine using asyncio.run().
asyncio.run(main())


"""
Expected Output:

Checking customer 1...
Customer check completed: 1
Checking customer 2...
Customer check completed: 2

"""