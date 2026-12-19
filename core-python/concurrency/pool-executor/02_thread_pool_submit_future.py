"""
Experiment 02: Task Submission Using ThreadPoolExecutor
Concept: Submitting individual tasks and retrieving results using Future.

Key Terminologies:
- submit(): Schedules a function for execution.
- Future: Represents the result of an asynchronous task.
- done(): Checks whether a task has completed.
- result(): Retrieves the task result and waits if necessary.
- Asynchronous Execution: Allows the main thread to continue while a submitted task executes in the background.
"""

from concurrent.futures import ThreadPoolExecutor
import time


def check_service(service_name):
    """Simulate checking the health of a service."""

    print(f"Checking {service_name}...")

    time.sleep(2)  # Simulate network waiting (I/O-bound task).

    return f"{service_name}: healthy"


if __name__ == "__main__":

    # Create a thread pool with a maximum of three worker threads.
    with ThreadPoolExecutor(max_workers=3) as executor:

        # Submit an individual task for execution.
        future = executor.submit(check_service, "Customer API")

        print("The job has been submitted.")

        # Check whether the task has completed.
        print("Is it finished?", future.done())

        # Retrieve the result (waits if the task is still running).
        result = future.result()

        print("Result:", result)

    print("All checks completed.")


"""
Expected Output:

Checking Customer API...
The job has been submitted.
Is it finished? False
Result: Customer API: healthy
All checks completed.
"""