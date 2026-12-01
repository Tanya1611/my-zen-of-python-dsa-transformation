"""
Experiment 03: Creating Multiple Threads in Python

Scenario:
Our company monitoring service needs to monitor multiple independent services:
1. Customer API
2. Payment API
3. Inventory API

Instead of checking each service sequentially, we create a separate thread for each service.

Objective:
Understand how multiple threads can execute concurrently and reduce the overall execution time for I/O-bound tasks.
"""

import threading
import time


def check_service(service_name):
    print(f"Checking {service_name}...")
    time.sleep(2)  # Simulate waiting for a service response
    print(f"{service_name} is responding")


# Record the starting time
start = time.perf_counter()

# Store all created thread objects
threads = []

# List of services to monitor
services = [
    "Customer API",
    "Payment API",
    "Inventory API"
]

# Create and start multiple threads
for service in services:

    # Create a separate thread for each service
    thread = threading.Thread(
        target=check_service,  # Function to execute in the thread
        args=(service,)  # Arguments passed to the target function
    )

    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

# Measure the total execution time
end = time.perf_counter()

print(f"Total time taken: {end - start:.2f} seconds")
print("Monitoring check completed!")


"""
================ OUTPUT ================

Checking Customer API...
Checking Payment API...
Checking Inventory API...
Customer API is responding
Inventory API is responding
Payment API is responding
Total time taken: 2.00 seconds
Monitoring check completed!

=========================================

OBSERVATION:

Customer API  -> 2 seconds
Payment API   -> 2 seconds
Inventory API -> 2 seconds

Sequential execution  -> Approximately 6 seconds
Concurrent execution  -> Approximately 2 seconds

All three operations are independent and can make progress concurrently instead of waiting for one another.
=========================================
"""
