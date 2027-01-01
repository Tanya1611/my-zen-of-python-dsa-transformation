"""
Experiment 07: Task Cancellation and Cleanup

Concept: Cancelling an asynchronous task and handling its termination.

Key Terminologies:
- asyncio.create_task(): Schedules a coroutine as an asyncio Task.
- Task Cancellation: Requests a task to stop its execution.
- cancel(): Requests cancellation of a Task.
- CancelledError: Exception raised inside a coroutine when cancellation is delivered.
- finally: Block that executes during normal completion or termination, including cancellation.
- Cleanup: Releasing resources or performing final operations before exit.
"""

import asyncio

async def monitor_service():
    """Simulate continuous service monitoring."""

    try:
        print("Monitoring started.")

        # Simulate a long-running monitoring operation.
        await asyncio.sleep(30)

    finally:
        # This block executes even when the task is cancelled.
        print("Cleaning up monitoring task...")


async def main():
    """Create, run, and cancel the monitoring task."""

    # Schedule the monitoring coroutine as a Task.
    task = asyncio.create_task(monitor_service())

    # Allow the monitoring task to run for one second.
    await asyncio.sleep(1)

    # Request cancellation of the monitoring task.
    task.cancel()

    try:
        # Wait for the task to finish cancellation.
        await task

    except asyncio.CancelledError:
        print("Monitoring was cancelled.")


# Execute the main coroutine using asyncio.run().
asyncio.run(main())


"""
Expected Output (Approximate execution time: 1 second):

Monitoring started.
Cleaning up monitoring task...
Monitoring was cancelled.
"""