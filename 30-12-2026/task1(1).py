# n = [(1,1), (1,2), (1,3), (1,4), (1,1), (1,2), (1,3), (1,4)]
#
# Implement a Python program using the threading module to perform multiple addition
# operations concurrently. Create separate threads for each task, use start() to execute
# threads and join() to wait for all threads to complete before displaying  the final results.
#
# output like : [2, 3, 4, 2, 3, 5, 4, 5]

import threading

n = [(1,1), (1,2), (1,3), (1,4), (1,1), (1,2), (1,3), (1,4)]
output = []
def addition(n):
    for i in n:
        a = i[0] + i[1]
        output.append(a)

t = threading.Thread(target=addition(n))
t.start()
t.join()

print("output :",output)