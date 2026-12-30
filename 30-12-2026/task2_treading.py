import threading
from Helper_functions import mongodb_connection

con = mongodb_connection.mongo("Threading")
print(con)
def insertion(i):
    if con==False:
        print("Connection Failed")
    else:
        data = [
            {"number": i}
            for i in range(1, 100001)
        ]
        con.insert_many(data)

lst = [(x,) for x in range(1, 100001)]
t = threading.Thread(target=insertion,args=(lst,))
t.start()
t.join()

print("Task Completed")
