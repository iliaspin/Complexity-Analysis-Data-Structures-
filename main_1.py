import time
from collections import deque

def simulate_queue_list(n):
    ls = []
    for i in range(n):
        ls.append(n)
    for i in range(n):
        ls.pop(0)
    
        


def simulate_queue_deque(n):
    ls = deque([])
    for i in range(n):
        ls.append(n)
    for i in range(n):
        ls.popleft()
    
x = int(input("Enter: "))

#basic list method

start_1 = time.perf_counter()
simulate_queue_list(x)
end_1 = time.perf_counter()
print("Elapsed time (basic list method):", (end_1-start_1)*1000, "ms")

#collections.deque method

start_2 = time.perf_counter()
simulate_queue_deque(x)
end_2 = time.perf_counter()
print("Elpsed time (collections.deque method):", (end_2-start_2)*1000, "ms")