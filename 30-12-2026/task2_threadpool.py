from concurrent.futures import ThreadPoolExecutor
from Helper_functions import mongodb_connection

con = mongodb_connection.mongo("Thread_Pool_Executor")

def insertion(i):
    if con==False:
        print("Connection Failed")
    else:
        data = [
            {"number": i}
        ]
        con.insert_many(data)

lst = [x for x in range(1, 100001)]
with ThreadPoolExecutor(max_workers=10) as e:
    e.map(insertion,lst)

print("Task Completed")