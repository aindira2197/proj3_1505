text = input("Matn kiriting: ")

words = text.split()

counter = {}

for word in words:
    if word in counter:
        counter[word] += 1
    else:
        counter[word] = 1

print("Sozlar statistikasi:")

for key, value in counter.items():
    print(key, value)

print("Jami soz:", len(words))
