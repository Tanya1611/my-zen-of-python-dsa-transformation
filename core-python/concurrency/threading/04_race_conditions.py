"""
Experiment 04: Understanding Race Conditions in Python

Scenario:
Multiple threads are monitoring and updating a shared counter.

Both threads are responsible for incrementing the same counter 1000 times.

Expected result:
1000 + 1000 = 2000

However, multiple threads are accessing and modifying the same shared variable without synchronization.

Objective:
Understand race conditions, shared resources, and why concurrent access to shared mutable data can produce unexpected results.
"""

import threading
import time


# Shared resource accessible by both threads
counter = 0


def increment():
    global counter

    for _ in range(1000):

        # Read the current value of the shared counter
        current = counter

        # Yield execution opportunity to other threads
        time.sleep(0)

        # Update the shared counter
        counter = current + 1


# Create two worker threads
threads = [
    threading.Thread(target=increment),
    threading.Thread(target=increment)
]


# Start both threads
for thread in threads:
    thread.start()


# Wait for both threads to complete
for thread in threads:
    thread.join()


# Compare expected and actual results
print("Expected:", 2000)
print("Actual:", counter)


"""
================ OUTPUT ================

Expected:  2000
Actual:    1249

=========================================

OBSERVATION:

Both threads attempted to increment the same shared variable.

However, some updates were overwritten because both threads could read the same counter value before either thread completed its update.

This resulted in lost updates and an incorrect final value.

Note: The actual output can vary between executions.
"""
