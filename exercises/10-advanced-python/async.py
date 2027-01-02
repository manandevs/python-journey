# // Exercise: Async Function

# IMPORT asyncio
import asyncio

# CREATE an async function
async def my_task():

# DISPLAY a starting message
    print("Task started")

# WAIT using asyncio.sleep
    await asyncio.sleep(2)

# DISPLAY a completion message
    print("Task completed")

# RUN the async function
asyncio.run(my_task())