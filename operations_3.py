# program to remove lines starting with any prefix

file1 = open('demo.txt' ,"r")
file2 = open("updated.txt","w")   # writing mode can create a new file if it doesn't exist already 

# reading each line from original text file

for line in file1.readlines():

    # reading all lines that do not 
    if not (line.startswith("What")):
        
        #printing all those lines
        print(line)

        # storing only those lines that do not begin with "What"
        file2.write(line)

#close and save the files

file2.close()
file1.close()

