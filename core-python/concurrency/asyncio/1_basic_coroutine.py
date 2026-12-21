"""
Experiment 01: Introduction to Asyncio
Concept: Creating and executing an asynchronous coroutine.

Key Terminologies:
- async: Declares an asynchronous function.
- Coroutine Function: A function defined using the async keyword.
- Coroutine Object: An object created when a coroutine function is called.
- Event Loop: Manages and executes asynchronous tasks.
- asyncio.run(): Creates an event loop, executes the coroutine, and closes the event loop after completion.
"""

import asyncio


# Define an asynchronous function (coroutine function).
async def check_customer():
    print("Checking customer...")


# Calling the function creates a coroutine object.
result = check_customer()

# Execute the coroutine using asyncio.run().
asyncio.run(result)


"""
Expected Output:

Checking customer...
"""
