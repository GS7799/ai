#set A ) 1

def hanoi(n,source,aux,dest):
    if n==1:
        
        print(source,"to",dest)
        return
    hanoi(n-1,source,dest,aux)
    print(source,"to",dest)
    hanoi(n-1,aux,source,dest)

n=int(input("Enter no.of Disks : "))
hanoi(n,'A','B','C')
print("Total Moves : ",2**n-1)