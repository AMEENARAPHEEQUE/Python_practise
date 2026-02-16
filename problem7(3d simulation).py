

coord = [X,Y,Z] = list (map (int, input("Enter the coordinates:").split()))

for x in range (X+1):
    for y in range (Y+1):
        for z in range (Z+1):
            if x+y+z != 2:
                print([x,y,z])