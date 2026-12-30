from concurrent.futures import ThreadPoolExecutor

n = [(1,1), (1,2), (1,3), (1,4), (1,1), (1,2), (1,3), (1,4)]
output = []
def add(i,j):
    output.append(i+j)

i = [i for i,j in n]
j = [j for i,j in n]

with ThreadPoolExecutor(max_workers=2) as e:
    e.map(add, i,j)

print("Output :",output)