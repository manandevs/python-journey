# // Exercise: Multiple Processes

# IMPORT multiprocessing
import multiprocessing

# CREATE a function that performs a task
def perform_task(task_name):
    for num in range(1, 6):
        print(f"Number: {num}")

if __name__ == "__main__":
    # CREATE multiple processes
    process1 = multiprocessing.Process(target=perform_task, args=("Process 1",))
    process2 = multiprocessing.Process(target=perform_task, args=("Process 2",))

    # START the processes
    process1.start()
    process2.start()

    # WAIT for them to finish
    process1.join()
    process2.join()

    # DISPLAY a completion message
    print("All processes completed")