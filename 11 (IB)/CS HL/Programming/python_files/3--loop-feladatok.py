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

feladat13()