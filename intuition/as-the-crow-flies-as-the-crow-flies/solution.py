def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    # return ((b[1]-a[1])**2 + (b[0]-a[0])**2)**(1/2)

    # for multi dimenson

    total = 0

    if(len(a) != len(b)):
         return -1

    a_col = len(a)

    for i in range(a_col):
        total += (b[i] - a[i])**2
    
    return (total)**(1/2)
    pass
