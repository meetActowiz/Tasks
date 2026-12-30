from concurrent.futures import ThreadPoolExecutor
import time
def tasks(name):
    print(name, "started")
    time.sleep(1)
    print(name, "completed")

with ThreadPoolExecutor(max_workers=5) as e:
    t_names = []
    for i in range(1,1001):
        t_names.append(i)
    for j in t_names:
        e.submit(tasks,j)

print("Main thread completed")
