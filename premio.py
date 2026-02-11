P = int(input())
D = int(input())
B = int(input())

P = P * 1
D = D * 2
B = B * 3


if P + D + B >= 150:
    print("B")
    
elif P + D + B >= 120:
    print("B")
    
elif P + D + B >= 100:
    print("P")
    
else:
    print("N")