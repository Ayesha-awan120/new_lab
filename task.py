
def show(n, a, b, c):
    print("Name:", n)

    if a >= 50:
        print("Subject 1: Pass")
    else:
        print("Subject 1: Fail")

    if b >= 50:
        print("Subject 2: Pass")
    else:
        print("Subject 2: Fail")

    if c >= 50:
        print("Subject 3: Pass")
    else:
        print("Subject 3: Fail")

    t = a + b + c

    print("Total:", t)
    print("Percentage:", t / 300 * 100)


show("Ali", 80, 40, 90)