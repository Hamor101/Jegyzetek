def feladat1():
    for i in range(20):
        if i % 2 == 0:
            print(i)


def feladat2():
    for i in range(10, 0, -1):
        print(i)
    else:
        print("Launch")



def feladat3():
    for i in range(0, 11):
        print(i/10)



def feladat4():
    n = int(input("Number:"))
    for i in range(1,n+1):
        print(i**2)



def feladat5():
    n = int(input("Number:"))
    osszeg = 0
    for i in range(1, n+1):
        osszeg += i
        print(i)
    print(f"Sum: {osszeg}")



def feladat6():
    n = int(input("Number:"))
    for i in range(1, 11):
        print(n*i)



def feladat7():
    n = int(input("First element of arithmetic sequence:"))
    d =  int(input("Common difference:"))
    for i in range(21):
        print(n + i*d)



def feladat8():
    n = int(input("Number:"))
    product = 1
    for i in range(1,n+1):
        product *= i
    print(product)



def feladat9():
    n = int(input("Number:"))
    for i in range(1, n+1):
        for j in range(1,i+1):
            print(j, end=" ")
        print("\n", end="")


def feladat10():
    n = int(input("Number:"))
    for i in range(n,0, -1):
        print(str(i)*i, end="\n")

def feladat11():
    n = int(input("Number:"))
    for i in range(n,0, -1):
        print(chr(65+(n-i))*i)

def feladat12():
    minute = 0
    hour = 0
    for i in range(24):
        for j in range(5):
            minute += 15*i
        hour += 1

def feladat13():
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    for i in range(1, len(days)+1):
        for j in range(1,days[i-1]+1):
            print(f"{int(i):02d}.{int(j):02d}")

def feladat14():
    n = int(input("Number:"))
    print(" ", end="")
    for i in range(1, n+1):
        for j in range(1, n+1):
            print(f"{i}*{j}={i*j}", end="\t")
        print("\n", end=" ")
        
def feladat15():
    n = int(input("Number:"))
    print(n*"*")
    for i in range(1, n-1):
        print("*" + str((n-2)*" ") + "*")
    print(n*"*")

def feladat15a():
    n1 = int(input("Number:"))
    n2 = int(input("Number:"))
    for _ in range(n1):
        print(n2*"*")
    
def feladat15b():
    n1 = int(input("Number:"))
    n2 = int(input("Number:"))

    print(n2*"*")
    for _ in range(1, n1-1):
        print("*" + str((n2-2)*" ")+"*")
    print(n2*"*")

def feladat15c():
    n1 = int(input("Number:"))
    n2 = int(input("Number:"))
    print(n2*"*")
    spaces = str(((n2-1)-len("Hello"))//2*" ")
    for i in range(1, n1-1):
        if i == n1 // 2 and n1 % 2 == 0:
            print("*" + spaces + "Hello" + spaces + "*")
            continue
        print("*" + str((n2-2)*" ")+"*")
    print(n2*"*")

import math
def feladat16():
    iStart = int(input("Interval start:"))
    iEnd = int(input("Interval end:"))
    for i in range(iStart, iEnd+1):
        if math.sqrt(i) % 1 == 0:
            print(i)


def feladat17():
    n = int(input("Number:"))
    if n < 2:
        print(1)
    else:
        print(1)
        fib(1,1, n-1)

def fib(prev, curr, i):
    if i == 0:
        return curr
    else:
        print(curr)
        return fib(curr, prev+curr, i-1)

def feladat18():
    n = int(input("Number less than 5:"))
    assert n < 5
    l = []
    s = 0
    for i in range(n):
        inp = (int(input(">")))
        l.append(inp)
        s += inp
    print(*l, sep=", ")
    print(f"sum: {s}")
    print(f"Mean: {s/len(l)}")

def feladat19a(f = False):
    divs = []
    n = int(input("Number:"))
    for i in range(1, n):
        if n % i == 0:
            divs.append(i)
    if not f:
        print(*divs, sep=", ")
    else:
        return divs
def feladat19b(n):
    global divs
    print(len(divs))

def feladat20():
    # n = int(input("Number:"))
    divs = feladat19a(True)
    if len(divs) != 2:
        print("Not a prime.")
    else:
        print("Prime.")

def feladat21():
    d1 = feladat19a(True)
    d2 = feladat19a(True)
    gcd = 0
    for div in d1:
        if (div in d2) and (div > gcd):
            gcd = div
        else:
            continue
    return div



print(feladat21())