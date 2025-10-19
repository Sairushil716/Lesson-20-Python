tuple1=(4,False,3.14,"hello")
tuple2=(1,2,3,4,5,6,7,8,9)
tuple3=tuple2+(9,)

print(tuple1)
print(tuple3)
print(tuple2)

count=tuple3.count(9)
print(count)

slice=tuple3[3:6]
print(slice)