anime_list = ["One Piece", "Naruto", "Dr. Stone", "Black Clover"]
anime_list = [_.lower() for _ in anime_list]

if input("Enter an anime title: ").lower() in anime_list:
    print("it's on the list")
else:
    print("it's not on the list")




isekai = "Re Zero: Starting Life in Another World"

isekai = isekai.lower().replace(":", "")
print(isekai)

if input("Enter a keyword: ").lower().strip() in isekai:
    print("Word is in string")
else:
    print("Word is not in string")



pirates = ["Luffy", "Zoro", "Sanji", "Blackbeard", "Shanks", "Nami", "Usopp"]
straw_hats = ["Luffy", "Zoro", "Sanji", "Nami", "Usopp", "Chopper", "Robin", "Franky", "Brook", "Jinbe"]

straw_hats_pirates = [pirate for pirate in pirates if pirate in straw_hats]
print(straw_hats_pirates)



title = "Lord of the Rings"
first_letters = [word[0] for word in title.split()]
print(first_letters)



title = "Shadow Slave"
lowercase_title = "".join([chr(ord(c) + 32) if 'A' <= c <= 'Z' else c for c in title])

print("Converted to lowercase:", lowercase_title)



bounties = [3000000000, 1500000000, 12000000, 800000000, 35697, 500000000, 48763]
double_odds = [num * 2 for num in bounties if num % 2!= 0]
print(double_odds)



ranks = [[1, 2], [3, 4], [5, 6]]
ranks_list = [num for sub_ranks in ranks for num in sub_ranks]
print(ranks_list)



characters = ["Luffy", "Zoro", "Sanji", "Nami"]
bounties = [3000000000, 1500000000, 1032000000, 366000000]
character_bounties = {character: bounty for character, bounty in zip(characters, bounties)}

print(character_bounties)


numbers = [num for num in range(1, 101) if num % 3 == 0 and num % 5 == 0]
print(numbers)


title = "Omniscient Reader's Viewpoint"

change_title = "".join([word if word.isalpha()  else '_' for word in title])
print(change_title)



fibonacci = [0, 1]
[fibonacci.append(fibonacci[-1] + fibonacci[-2]) for _ in range(9)]
print(fibonacci)
