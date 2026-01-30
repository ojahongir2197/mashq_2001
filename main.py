# 1
numbers = [10, 20, 30, 40, 50]

print(len(numbers))
print(numbers[2])
print(30 in numbers)
print(numbers[-2:])
print(sum(numbers))

# 2
fruits = ['apple', 'banana', 'cherry']

fruits.append('kiwi')
fruits.remove('banana')
fruits.insert(fruits.index('cherry'), 'peach')
fruits.sort()

print(fruits)

# 3
scores = [85, 90, 78, 92, 88]

avg = sum(scores) / len(scores)
new_list = [x for x in scores if x > avg]
new_list.reverse()

print(sum(scores))
print(avg)
print(new_list)

# 4
items = [1, 2, 2, 3, 3, 4, 1]

new_list = list(set(items))

new_list.sort()

print("Birinchi element:", new_list[0])
print("Oxirgi element:", new_list[-1])

print("Uzunligi:", len(new_list))

print("Natija:", new_list)

# 5
list1 = [1, 3, 5]
list2 = [2, 4, 6]

new_list = list1 + list2

new_list.sort()

juftlar = []
for x in new_list:
    if x % 2 == 0:
        juftlar.append(x)

yigindi = sum(juftlar)

print(new_list)
print(juftlar)
print(yigindi)

# 6
values = [12, 5, 8, 19, 3, 15]

max_val = max(values)
min_val = min(values)

farq = max_val - min_val

max_index = values.index(max_val)

values.remove(min_val)

print("Eng katta:", max_val)
print("Eng kichik:", min_val)
print("Farqi:", farq)

# 7
words = ['apple', 'banana', 'cherry', 'date']

reverse_words = words[::-1]

reverse_words[0], reverse_words[-1] = reverse_words[-1], reverse_words[0]

reverse_words.sort()

length = len(reverse_words)

print("Yangi ro'yxat:", reverse_words)
print("Uzunligi:", length)

print("Eng katta indeks:", max_index)
print("Yakuniy ro'yxat:", values)

# 9
data = [10, 20, 30, 40, 50]

if 30 in data:
    index = data.index(30)
    print("30 indeksi:", index)

    data[index] = 35
else:
    print("30 mavjud emas")

if 60 not in data:
    data.append(60)

print("Yakuniy ro‘yxat:", data)

# 10
nums = [1, 2, 3, 4, 5, 6, 7, 8]

juft_sonlar = [x for x in nums if x % 2 == 0]

yigindi = sum(juft_sonlar)

juft_sonlar.sort()

juft_sonlar.append(10)

print("Juft sonlar:", juft_sonlar)
print("Juft sonlar yig‘indisi:", yigindi)
