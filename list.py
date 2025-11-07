#list = [square brackets]
#it is mutable we can change th evalue in it
values = [1, 2, "nupoor", 4, 5]

print(values[1])

#refrence to last index value use -1
print(values[-1])

#to insert new value into string
values.insert(3,"kedare")
print(values)

# to add value at the end
values.append("hello")
print(values)

#to assign new value at the particular index
values[2] = "NUPOOR"
print(values)

#to delete value
del values[0]
print(values)