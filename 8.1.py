dictionary={"россия": "москва", "германия": "берлин", "италия": "рим"}
for key in dictionary:
    print(key, "-", dictionary[key])
print(dictionary["россия"])
list_keys=list(dictionary.keys())
list_keys.sort()
for i in list_keys:
    print(i, ":", dictionary[i] )