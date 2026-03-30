'''import heapq
min_heap=[]
n=int(input("enter number of nodes:"))
for i in range(n):
    val=int(input("enter value:"))
    heapq.heappush(min_heap,val)
print("\n minimum heap:",min_heap)
print("minimum element:",min_heap[0])'''


'''import heapq
def Tree(heap):
    n=len(heap)
    level=0
    i=0
    while i<n:
        nodes=2**level
        spaces=" "*(2**(4-level))
        print(spaces,end=" ")
        count=0
        while count<nodes and i<n:
            print(heap[i],end=spaces)
            i+=1
            count+=1
        print("\n")
        level+=1
min_heap=[]
n=int(input("enter number of nodes:"))
for i in range(n):
    val=int(input("enter values:"))
    heapq.heappush(min_heap,val)
print("\n min heap:",min_heap)
Tree(min_heap)
print(min_heap[0])'''


#after deleting minimum value min heap
'''import heapq
min_heap=[]
n=int(input("enter number of nodes:"))
for i in range(n):
    val=int(input("enter value:"))
    heapq.heappush(min_heap,val)
print("\n before deletion min heap",min_heap)
removed=heapq.heappop(min_heap)
print("\n after deletion min heap",min_heap)'''