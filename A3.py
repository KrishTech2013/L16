def f(x):
    '''Factorial of 
    different numbers'''
    if x==0 or x==1:
        return 1
    else:
        return x*f(x-1)
print(f.__doc__)
print("Factorial of 0 =",f(0))
print("Factorial of 1 =",f(1))
print("Factorial of 2 =",f(2))
print("Factorial of 3 =",f(3))
print("Factorial of 4 =",f(4))
