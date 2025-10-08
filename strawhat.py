def crew_roles(character):
    match character.lower().strip():
        case "luffy":
            return "captain"
        case "zoro":
            return "Swordsman"
        case "sanji":
            return "Cook"
        case "nami":
            return "Navigator"
        case "usopp":
            return "Sniper"
        case "chopper":
            return "Doctor"
        case "brook":
            return "Musician"
        case "franky":
            return "Shipwright"
        case "jinbe":
            return "Helmsman"
        case "robin":
            return "Archaeologist"
        case _:
            return "Crew Member"

def main():
    crew = []
    count = 0
    while True:
        members = input("Enter a character: ").capitalize()
        crew.append(members)
        count += 1
        if count % 5 == 0:
            end = input("would you like to continue (y/n): ").lower().strip()
            if end == "y":
                continue
            else:
                break
        if count >= 12:
            print("That is all the known strawhats")
            break
    print("\nThe Roles of the STRAW HATS!!")
    print("-" * 15)
    print()
    print(crew)
    for member in crew:
        print(f"{member:8}: {crew_roles(member)}")


if __name__ == '__main__':
    main()
