"""
Experiment 01: Sequential Execution in Python

Scenario:
We are building a company monitoring service that needs to communicate with multiple external/internal systems:

1. Customer Database
2. External Weather API
3. AI Inference Server

Before returning a result, the application needs to retrieve information from all three services.

In this experiment, we simulate the execution time of each operation using time.sleep().

Objective:
Understand sequential execution and identify why it can become inefficient when dealing with I/O-bound operations.
"""

import time


# --------------------------------------------------
# Simulating I/O-bound operations
# --------------------------------------------------

def read_customer():
    print("Reading the customer record...")
    time.sleep(2)  # Simulate waiting for the database response
    print("Customer record received.")


def fetch_weather():
    print("Fetching weather...")
    time.sleep(3)  # Simulate waiting for the weather API response
    print("Weather received.")


def run_prediction():
    print("Reading AI prediction...")
    time.sleep(2)  # Simulate waiting for the AI server response
    print("Received prediction.")


# --------------------------------------------------
# Sequential execution
# --------------------------------------------------

if __name__ == "__main__":

    # Measure the total execution time
    start_time = time.perf_counter()

    # Each function completes before the next one begins
    read_customer()
    fetch_weather()
    run_prediction()

    end_time = time.perf_counter()

    total_time = end_time - start_time

    print(f"\nTotal execution time: {total_time:.2f} seconds")


"""
------------------------EXPECTED OUTPUT---------------------------

Reading the customer record...
Customer record received.
Fetching weather...
Weather received.
Reading AI prediction...
Received prediction.

Total execution time: 7.00 seconds

--------------------------OBSERVATION-----------------------------

Customer Database   -> 2 seconds
Weather API         -> 3 seconds
AI Inference Server -> 2 seconds

Total               -> 7 seconds

All three operations are executed one after another.
The next operation starts only after the previous one finishes.

------------------------------------------------------------------
"""
