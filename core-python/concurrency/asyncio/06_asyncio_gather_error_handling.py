"""
Experiment 06: Handling Errors with asyncio.gather()

Concept: Collecting successful results and handling returned exceptions.

Key Terminologies:
- asyncio.gather(): Runs multiple awaitables concurrently.
- Exception Object: An object representing an error condition.
- return: Returns a value from a coroutine, including an exception object.
- isinstance(): Checks whether an object belongs to a specified type.
- Error Handling: Identifying and managing unsuccessful operations.
"""

import asyncio


async def check_service(service: str):
    """Simulate checking the health of a service."""

    await asyncio.sleep(2)

    # Simulate a failed service check by returning an exception object.
    if service == "Payment API":
        return ConnectionError("Service is unreachable")

    return f"{service}: Healthy"


async def main():
    """Check multiple services concurrently and process their results."""

    results = await asyncio.gather(
        check_service("Customer API"),
        check_service("Payment API"),
        check_service("Inventory API")
    )

    # Identify and handle exception objects in the returned results.
    for result in results:
        if isinstance(result, Exception):
            print(f"Check failed: {result}")
        else:
            print(result)


# Execute the main coroutine using asyncio.run().
asyncio.run(main())


"""
Expected Output:

Customer API: Healthy
Check failed: Service is unreachable
Inventory API: Healthy
"""