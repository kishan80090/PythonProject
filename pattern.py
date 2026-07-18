n=7
mid=n/2+1
for i in range (n):
    for j in range(n):
        condition=(i==0 or i==n-1 or j==0 or j==n-1 or i==j or i+j==n-1)
        if condition:
            print("*", end="")
        else:
            print(" ", end="")
    print()