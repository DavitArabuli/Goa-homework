def num():
    start = int(input("Enter number> "))
    stop = int(input("Enter number> "))
    step = int(input("Enter number> "))
    goof = False
    while not goof:
        if start < stop and step != 0:
            print("corect numbers")
        else:
            print("incorect")
        goof = True


num()
