"""
Experiment 02: Inter-Process Communication (IPC)
Concept: Passing data from a child process to the main process using Queue.

Key Terminologies:
- IPC (Inter-Process Communication): Mechanism through which
  separate processes exchange data.
- Queue: A FIFO (First In, First Out) data structure used
  to transfer data between processes.
- put(): Adds an item to the queue.
- get(): Retrieves and removes an item from the queue.
"""

import multiprocessing


def analyze_image(image_name, result_queue):
    """Analyze an image and send the result to the main process."""

    print(f"Analyzing {image_name}...")

    # Simulate image analysis and detection.
    people_detected = 4

    # Send the analysis result to the shared queue.
    result_queue.put({
        "image": image_name,
        "people": people_detected
    })


if __name__ == "__main__":

    # Create a queue for communication between processes.
    results = multiprocessing.Queue()

    # Create a child process and pass the queue as an argument.
    process = multiprocessing.Process(
        target=analyze_image,
        args=("factory_01.png", results)
    )

    # Start the child process.
    process.start()

    # Wait until the child process finishes.
    process.join()

    # Retrieve the result sent by the child process.
    result = results.get()

    print("Result received by main process:", result)


"""
Output:

Analyzing factory_01.png...
Result received by main process: {'image': 'factory_01.png', 'people': 4}
"""
