list = [1,2,3,4,5,4,5,6,6,7]

list.append(90)
t = tuple(list)
# t.app
print(t)
# t.append(91)
# print(t)

# print(isinstance(t))


# list
dict1 = {
    "name":"avinash",
    "age":23,
    "lang":"python",
    "work":"fine"
}


list1 =[]
list2 = []

for key in dict1:
    list1.append(key)
    list2.append(dict1[key])

print(list1)
print(list2)



print(print(print("avinash")))