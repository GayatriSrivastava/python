word = "batman superman"
dict = {}
for i in word:
    if i != " ":
        if i in dict:
            dict[i] += 1
        else:
            dict[i] = 1
print(dict)