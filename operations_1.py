#open file and read its contents
file = open('demo.txt','r')
print(file.read())
file.close()

# open file and read its beginning 8 characters

file = open('demo.txt','r')
print("\n Read the characters individually \n")
print(file.read(9))
file.close()

file = open("demo.txt","a")
file.write("Python is one of the most in-demand skills (Linkedin, Indeed , Glassdoor rank it #1). ")
file.write("Python powers Chatgpt , tensorflow , Pytorch and scikit-learn-key tools in AI.")
file.close()