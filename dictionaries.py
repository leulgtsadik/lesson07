#dictionaries
band = {
    "vocals": "plant",
    "guitar": "page"
}

band2 =dict(vocals="plant", guitar="page")

print(band)
print(band2)
print(type(band))
print(len(band))

#access item
print(band["vocals"])
print(band.get("guitar"))

#list all keys
print(band.keys())

#list all keys
print(band.values())

#list of key/value
print(band.items())

#verify a key exist
print("guitar" in band)
print("triangle" in band)

#change value
band["vocals"] ="converdale"
band.update({"bass": "jpj"})

print (band)

#remove
print(band.pop("bass"))
print(band)

band["drums"] = "bonham"
print(band)

print(band.popitem())
print(band)

# delere and clear

band["drum"] = "bonham"
del band["drum"]
print(band)

band2.clear()
print(band2)

del band2

#copy

# band2 = band
# print("bad copy!")
# print(band2)
# print(band)

# band2["drums"] = "dave"
# print(band)

band2 = band.copy()
band2["drums"] = "dave"
print("good copy!")
print(band)
print(band2)

# construction fun
band3 = dict(band)
print("good copy!")
print(band3)

#nested dictionaries

member1 ={
    "name": "plant",
    "instrument": "vocals"
}
member2 ={
    "name": "plant",
    "instrument": "guitar"
}
band ={
    "member1": member1,
    "member2": member2
}
print(band)
print(band["member1"]["name"])

num =[1,2,3,4]

num2 =set((1,2,3,4))

print(num)
print(num2)
print(type(num))
print(len(num))

# no duplicate
num ={1, 2, 2, 3}
print(num)

#true is a dupe of 1,false is a dupe of zero
num = {1,True,2,False,3,4,0}
print(num)

#check if the value is in a set
print(2 in num)

#but you can not reffer to an element
#add a new element
num.add(8)
print(num)

#add element from one set to an other
morenum ={5,6,7}
num.update(morenum)
print(num)

#you can use update with lists, tuples, and dictionary to.

#murge 2 set to creat a new one
one = {1,2,3}
two = {5,6,7}

mynewset = one.union(two)
print(mynewset)

#keep only the duplicate
one ={1,2,3}
two ={2,3,4}

one.intersection_update(two)
print(one)

#keep everyyting except the duplicate
one ={1,2,3}
two ={2,3,4}

one.symmetric_difference_update(two)
print(one)

