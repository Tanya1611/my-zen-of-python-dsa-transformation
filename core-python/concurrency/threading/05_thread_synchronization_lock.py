"""
Experiment 05: Thread Synchronization using Locks

Scenario:
Multiple threads need to update the same shared counter.

In the previous experiment, we observed a race condition because multiple threads accessed and modified the counter without synchronization.

Solution:
We introduce threading.Lock() to ensure that only one thread can execute the critical section at a time.

Objective:
Understand mutual exclusion, thread synchronization, and how locks prevent race conditions.
"""

import threading
import time


# Shared resource
counter = 0

# Create a Lock object for synchronization
counter_lock = threading.Lock()


def increment():
    global counter

    for _ in range(1000):

        # Acquire the lock before accessing the shared resource
        with counter_lock:

            # Critical section: only one thread can execute
            # this section at a time
            current = counter

            time.sleep(0)  # Give other threads an execution opportunity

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


# Verify the final counter value
print("Expected:", 2000)
print("Actual:", counter)


"""
================ OUTPUT ================

Expected: 2000
Actual:   2000

=========================================

OBSERVATION:

Both threads attempted to increment the same shared counter.

However, the Lock ensures that only one thread can access the critical section at a time.

This prevents simultaneous read-modify-write operations and avoids lost updates.

The final counter value matches the expected result.
"""
