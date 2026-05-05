beams = ["B1", "B2", "B3", "B4"]

print(beams[0])       # B1
print(beams[-1])      # B4
print(beams[1:3])     # ['B2', 'B3']

beams.append("se")


print(beams.index("B3"))

beams.insert(4, "B5")

print(beams[4])

print(len(beams))

print(beams[2:])

print(beams[2:4])

beams = str(beams)

print(beams)

print(beams[4:8] + " 집에 가고싶노")

print(len(beams))

# 여기부터 딕셔너리 연습

x ={ "1": 6, "2" : 2, "3" : 3, "4" : 1000}

print(x)
print(x["1"])

print(x.pop("4"))


print(x)

x[5] = "민둥"

print(x)

print(x.keys())

y = list(x.values())

print(y)


print(x.clear())

print(x)

x = (1, 2, 3, 4)

k1 = set((2,3,4,5))
k1.update((6,4,5))

print(k1)

k1 = list(k1)

while k1 :
    print(k1.pop())

a = [1, 2, 3]
b = a

a[0] = 10

print(a)
print(b)

b = a[:]

a.append(5)

print(a)
print(b)

a,b = [1,2]

print(a)
print(b)

