# // Exercise: Simple Stack
from collections import deque

# Initialize the queue
my_queue = deque()

# Add items (enqueue)
my_queue.append("first")
my_queue.append("second")

# Remove the front item (dequeue)
print(my_queue.popleft())  # Output: first

# REMOVE the last item using pop
removed_item = my_queue.pop()

# DISPLAY the removed item
print(removed_item)

# DISPLAY the updated stack
print(my_queue)