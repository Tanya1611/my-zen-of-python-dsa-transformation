"""
Experiment 05: Running Multiple Coroutines with asyncio.gather()

Concept: Concurrent execution and collecting results from multiple coroutines.

Key Terminologies:
- asyncio.gather(): Runs multiple awaitables concurrently and collects results.
- Awaitable: An object that can be used with the await keyword.
- Coroutine: An asynchronous function that can suspend and resume execution.
- Concurrent Execution: Multiple tasks make progress during overlapping periods.
- Return Value: The result returned by a completed coroutine.
"""

import asyncio
import time


async def check_service(service: str):
    """Simulate checking the health of a service."""

    print(f"Checking {service}...")

    # Simulate a non-blocking service response delay.
    await asyncio.sleep(2)

    print(f"{service} is healthy.")

    return f"{service}: OK"


async def main():
    """Run multiple service checks concurrently."""

    start = time.perf_counter()

    # Run all three service checks concurrently.
    results = await asyncio.gather(
        check_service("Customer API 1"),
        check_service("Payment API 1"),
        check_service("Inventory API 1")
    )

    # Display the results returned by each coroutine.
    for result in results:
        print(result)

    end = time.perf_counter()

    print(f"Total time elapsed: {end - start:.2f} seconds")


# Execute the main coroutine using asyncio.run().
asyncio.run(main())


"""
Expected Output:

Checking Customer API 1...
Checking Payment API 1...
Checking Inventory API 1...
Customer API 1 is healthy.
Payment API 1 is healthy.
Inventory API 1 is healthy.
Customer API 1: OK
Payment API 1: OK
Inventory API 1: OK
Total time elapsed: approximately 2.00 seconds
"""