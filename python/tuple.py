tuple1 = ()
list1 = list(tuple1)
list1.append(1)
list1.append(5)
list1.append(13)
list1.append(1)


tuple1 = tuple(list1)

tuple1 = tuple1 + (2,)
print(tuple1)