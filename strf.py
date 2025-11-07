str = "nupoorkedare.com"
str1 = "Hello"
str2 = "nupoor kedare"
print(str[1])
print(str[0:9]) #if want substring in python 
print(str + str1) #concatination
print ( str2 in str) #to check substring check

# print(str[0:7])  #substring

#IMP Split & trim

var = str.split(".")
print(var)
print(var[0])
str3 = " great "
print(str3.strip())
print(str3.lstrip())
print(str3.rstrip())