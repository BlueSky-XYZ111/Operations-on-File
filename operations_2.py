# read the first line of the file 
file = open("demo.txt", "r")
print("Reading the first line ......")
print(file.readline())
file.close()

# read the first 3 lines of the file

file = open("demo.txt","r")
print("first 3 lines of the file (multiple lines)......")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

#looping through all the lines of the file

file = open("demo.txt" , "r")
print("......Looping through the lines....")

for line in file:
    print(line)
file.close()

# read all the lines of the file
file = open("demo.txt","r")
print("Reading all the lines.......")
print(file.readlines())
file.close()