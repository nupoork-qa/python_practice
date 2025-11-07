file = open('text.txt')
# #read n number of charcter by passing parameter
# print(file.read(10)) #to read all the content of the file 

# print(file.readline()) # to read the file line by line uysing readline()
# print(file.readline())

# #print line by line using readline method
# line = file.readline()
# while line !="" :
#       print(line)
#       line = file.readline()


#readlines method
for line in file.readlines():
    print(line)


file.close()
