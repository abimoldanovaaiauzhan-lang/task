import queue

q = queue.Queue()   # обычная очередь (FIFO)

for i in range(5):
    q.put(i)

while not q.empty():
    print(q.get(), end=' ')
