# while loop in python
# It keeps running WHILE the condition is true
# it = 10

# while it > 1 :
#     if it == 9:
#             it = it - 1
#             continue
#     if it ==3:
#        break
#     print(it)
#     it = it -1
# print('while loop is done')

# while loop in python
# It keeps running WHILE the condition is true
it = 10

while it > 1:
    if it == 9:
        it = it - 1   # decrement first
        continue       # skip the rest of this iteration
    if it == 3:
        break          # stop the loop completely
    print(it)
    it = it - 1
print('while loop is done')
