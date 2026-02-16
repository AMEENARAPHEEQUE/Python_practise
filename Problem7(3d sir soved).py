x= int(input("Enter the value of x: "))
y= int(input("Enter the value of y: "))
z= int(input("Enter the value of z: "))

print([[i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if i+j+k != 2])

# Alternative solution using nested loops
#most efficient solution