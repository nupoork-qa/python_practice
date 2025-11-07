# file = open('text.txt')

# file.close()

#read the file and store all the line in list

with open('text.txt','r') as reader :
    content =   reader.readlines()
    reversed(content)
    with open('text.txt', 'w') as writer:
        for line in content:
            writer.write(line)