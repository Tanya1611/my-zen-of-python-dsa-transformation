"""
Experiment 01: Introduction to Multiprocessing
Concept: Creating and executing a separate process.

Key Terminologies:
- Main Process: The process that starts the Python program.
- Child Process: A separate process created by the main process.
- Process: An independent instance of a running program.
- start(): Starts the child process.
- join(): Makes the main process wait until the child process finishes.
"""

import multiprocessing
import time


def process_job():
    """Function executed by the child process."""

    print("Child Process: Job started.")
    time.sleep(2)
    print("Child Process: Job completed.")


if __name__ == "__main__":

    # Create a new process and assign the function it should execute.
    process = multiprocessing.Process(
        target=process_job
    )

    # Start the child process.
    process.start()

    print("Main Process: I can continue working...")

    # Wait for the child process to finish execution.
    process.join()

    print("Main Process: Child has finished.")


"""
Expected Output:

Main Process: I can continue working...
Child Process: Job started.
Child Process: Job completed.
Main Process: Child has finished.
"""
