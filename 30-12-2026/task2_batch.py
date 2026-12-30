from Helper_functions import mongodb_connection

con = mongodb_connection.mongo("batch")

n = 100000
s=0
l=1000
while n>0:
    batch_size = 1000
    b = []
    n-=1000
    lst = [b.append(x) for x in range(s, l)]
    s = s + 1000
    l = l + 1000
    data = [
        {"number": i}
        for i in range(b[0], b[-1]+1)
    ]
    con.insert_many(data)
print("Task completed")