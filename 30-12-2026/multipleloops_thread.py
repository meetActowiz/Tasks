import threading, time

start_time = time.time()
def task1(count):
    for i in range(1,count+1):
        print(f"Task{i} started")
        time.sleep(0.5)
        print(f"Task{i} completed")

def task2(count):
    for i in range(101,count+1):
        print(f"Task{i} started")
        time.sleep(0.5)
        print(f"Task{i} completed")

t1 = threading.Thread(target = task1, args=(100,))
t2 = threading.Thread(target = task2, args=(200,))

t1.start()
t2.start()
t1.join()
t2.join()

end_time = time.time()
print("All Task Completed in time",(end_time-start_time))