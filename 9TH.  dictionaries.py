answers = ("D", "B", "D", "B", "D")
num = (1, 2, 3, 4, 5)
result = dict(zip(num, answers))
print(result)





answers = ("D", "B", "D", "B", "D")
num = (1, 2, 3, 4, 5)
result = dict(map(lambda x: (x[0], x[1]), zip(num, answers)))
print(result)





answers = ("D", "B", "D", "B", "D")
num = (1, 2, 3, 4, 5)
result = {}
for n, a in zip(num, answers):
    result[n] = a
print(result)





answers = ("D", "B", "D", "B", "D")
num = (1, 2, 3, 4, 5)
result = {n: a for n, a in zip(num, answers)}
print(result)






import string

sentence = input("Enter a sentence: ").lower()

clean = str.maketrans("","",string.punctuation)
sentence = sentence.translate(clean).split()

word_dir = {}
for word in sentence:
    if word in word_dir:
        word_dir[word] += 1
    else:
        word_dir[word] = 1

for word, freq in word_dir.items():
    print(f"{word:10}: {freq}")




anime_seasons = {'MHA': 7,
                'demon slayer': 4,
                'Dr stone': 4,
                'fire force': 2,
                're zero': 3}

seasons_anime = {value: key for key, value in anime_seasons.items()}

print("anime_seasons", anime_seasons)
print("seasons_anime", seasons_anime)




item1 = {"a": 10, "b": 20, "c": 30}
item2 = {"b": 5, "c": 15, "d": 25}

combination = {}

for key, value in item1.items():
    combination[key] = value

for key, value in item2.items():
    if key in combination:
        combination[key] += value
    else:
        combination[key] = value

for key, value in combination.items():
     print(f"{key:5}: {value}")




phone_book = {'kami': '081-1234-4567',
                   'kaze': '070-2468-1357',
                   'sochi': '091-0987-6543',
                   'dad': '080-3371-6469',
                   'austin': '070-1231-4608',
                   'KAMIKAZE': '070-1000-6560',
                   'mom': '080-5528-2020'}

phone_book = {key.lower(): value for key, value in phone_book.items()}

while True:
    name = input("Enter name: ").lower()
    if phone_book.get(name):
             print(phone_book.get(name))
    else:
        print("Name not found.")
        break




phone_book = {'kami': '081-1234-4567',
                   'kaze': '070-2468-1357',
                   'sochi': '091-0987-6543',
                   'dad': '080-3371-6469',
                   'austin': '070-1231-4608',
                   'KAMIKAZE': '070-1000-6560',
                   'mom': '080-5528-2020'}

phone_book_list = list(phone_book.items())
print(phone_book_list)
print()
phone_book_list.sort()
#sorted_by_keys = sorted(items_list, key=lambda x: x[0])
#print("Sorted by keys:", sorted_by_keys)
#sorted_by_values = sorted(items_list, key=lambda x: x[1])
#print("Sorted by values:", sorted_by_values)

print(phone_book_list)





menu = {"banana": 2, "apple": 5, "cherry": 3, "date": 4}
cart = []
total = 0
invalid_count = 0

print()
print("-"*8,"MENU","-"*8)
for key, value in menu.items():
    print(f"{key:10}:${value}")
print("-"*22)
print()

while True:
    if invalid_count >= 5:
        print("Limit of invalid inputs reached, exiting order.")
        break

    food = input("What would you like to have: ").lower()
    if food == "q":
        break
    elif menu.get(food) is None:
        print("Sorry item is unavailable: ")
        invalid_count += 1
    else:
        cart.append(food)

print()
print("-"*6,"YOUR ORDER","-"*6)
for food in cart:
    total += menu.get(food)
    print(food, end=" ")
print()
print(f"YOUR TOTAL IS: ${total:.2f}")