import multiprocessing
import time


# 1. Create a function that performs a task
def worker_task(task_id: int, duration: float) -> None:
    pid = multiprocessing.current_process().pid
    print(f"[Task {task_id}] Started on PID {pid} (sleeping {duration}s)")
    time.sleep(duration)
    print(f"[Task {task_id}] Finished on PID {pid}")


if __name__ == "__main__":
    # 2. Create multiple processes
    tasks = [
        (1, 1.5),
        (2, 1.0),
        (3, 2.0),
        (4, 0.5),
    ]
    processes = [
        multiprocessing.Process(target=worker_task, args=(task_id, duration))
        for task_id, duration in tasks
    ]

    # 3. Start the processes
    for process in processes:
        process.start()

    # 4. Wait for them to finish
    for process in processes:
        process.join()

    # 5. Display a completion message
    print("All processes have finished.")