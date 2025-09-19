lucky_numbers = [4, 8, 15, 16, 23, 42]
friends = ["Kevin", "Karen", "Jim"]
print(friends[1:])
friends[1] = "Mike"
for x in friends:
    print(x)

#List Functions:
friends.extend(lucky_numbers)
for x in friends:
    print(x)
friends.append("Creed")
friends.insert(1, "Kelly")
print(friends)
friends.remove("Creed")
print(friends)
# It clears the list -> friends.clear()
print(friends)
friends.pop()
print(friends)

lucky_numbers.sort()
print(lucky_numbers)
