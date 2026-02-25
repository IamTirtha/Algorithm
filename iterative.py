import time
def iterative_fib(n):
    if n<=1:
        return n
    a,b=0,1

    for _ in range(2,n+1):
        a,b=b,a+b;
    return b

n=10;
 
start=time.perf_counter()
x=iterative_fib(n)
end=time.perf_counter()
total=end-start
print("Answer :" ,iterative_fib(n),"and time :",total,"seconds")