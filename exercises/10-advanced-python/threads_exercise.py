# Exercise: Threads

# IMPORT threading
import threading
import time

# CREATE a function that displays numbers
def display_numbers(thread_name):
    for number in range(1, 6):
        print(f"{thread_name}: {number}")
        time.sleep(0.75)

# CREATE multiple threads
thread1 = threading.Thread(target=display_numbers, args=("Thread 1",))
thread2 = threading.Thread(target=display_numbers, args=("Thread 2",))
thread3 = threading.Thread(target=display_numbers, args=("Thread 3",))
thread4 = threading.Thread(target=display_numbers, args=("Thread 4",))

# START the threads
thread1.start()
thread2.start()
thread3.start()
thread4.start()

# WAIT for all threads using join
thread1.join()
thread2.join()
thread3.join()
thread4.join()

# DISPLAY a final completion message
print("All threads completed")