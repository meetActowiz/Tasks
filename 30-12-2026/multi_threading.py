import threading, time
import time

start_time = time.time()
def task1():
    print("Task1  started")
    time.sleep(2)
    print("Task1 completed")

def task2(count):
    for i in range(2,count+1):
        print(f"Task{i} started")
        time.sleep(2)
        print(f"Task{i} completed")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2,args=(6,))

t1.start()
t2.start()

t1.join()
t2.join()
end_time = time.time()
print("Time taken :",(end_time-start_time))