# import random

# with open("/Users/narteh/Downloads/Numpy/randomtext/names.txt", "r") as file:
#     allText = file.read()
#     words = list(map(str,allText.split()))

#     print(random.choice(words))


generalName = open("/Users/narteh/Downloads/Numpy/randomtext/names.txt")
# print(generalName.read())
print(generalName.readlines())

