
"""
Experiment 02: Creating Threads in Python

In the previous experiment, we observed how sequential execution increases the total execution time when tasks involve waiting.

In this experiment, we introduce threads to execute a task independently of the main thread.

Key concepts:
- Threads share the same process resources and memory space.
- Threads can help utilize waiting time during I/O-bound operations.
- thread.start() initiates execution in a separate thread.
- thread.join() makes the calling thread wait until the specified thread finishes execution.

"""

import threading
import time


def check_service(service_name):
    print(f"Checking {service_name}...")
    time.sleep(2)  # Simulate waiting for a service response
    print(f"{service_name} is responding")


# Creating a Thread object
thread = threading.Thread(
    target=check_service,  # Function to execute in the thread
    args=("Customer API",)  # Arguments passed to the function
)

# Start the thread
thread.start()

# Wait for the thread to finish execution
thread.join()

print("Monitoring check completed!")


"""
===============OUTPUT================

-------------------------------------
Using thread.join() ---->
-------------------------------------

Checking Customer API...
Customer API is responding
Monitoring check completed!

-------------------------------------
Without thread.join() ---->
-------------------------------------

Checking Customer API...
Monitoring check completed!
Customer API is responding

===================================
"""
