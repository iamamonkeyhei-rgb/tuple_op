#tuple_op

tuplex = ("Hello", 39, 4.38, True)
print(tuplex)

tuplex = (2,38,12,93,27)
print(tuplex)

t1 = (42, 98, 86)
t2 = (28, 27, 34)
t3 = t1 + t2
tuplex = t3 + (9,)
print(tuplex)

tuple1 = (23,50,13,62,50)
print(tuple1.count(50))

slice_ = tuplex[3:5]
print(slice_)

slice_ = tuplex[:6]
print(slice_)