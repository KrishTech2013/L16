def cube(n):
    return n*n*n
def Checker(n):
    if (n%3)==0 :
        return cube(n)
    else:
        return False
print(Checker(7,1))