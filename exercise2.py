def recursive(x):
    if x == 1:
        return 1
    else:
        return(x*recursive(x-1))
    
x=int(input("enter number "))
print(recursive(x))