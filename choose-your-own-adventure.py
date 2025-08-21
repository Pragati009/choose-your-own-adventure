name = input("Type your name: ")
print("Welcome", name, " to new adventure")

answer = input("You are on dirt road, you have come to an end and you can go either left or right. which way do you want to go: ")

if answer == "left":
    answer = input("you come to the river, you can walk it or swin it? Type walk to walk around and swin to swin around").lower()

    if answer == "swim":
        print("you swim across and eaten by alligator")

    elif answer == "walk":
        print("you walked many miles, ran out of water and you lose the game ")

    else:
        print("Not a valid option")
elif answer == "right":
    answer= input("you have came to a bridge, would youlike to go back or croos the bridge: ").lower()
        
    if answer == "back":
        print("you go back and you lose")
    
    elif answer == "cross":
        answer = input("you cross the bridge and met and stranger, do you want to talk to stranger(yes/no): ")
        if answer == "yes":
            print("you met an stranger, give a gold and you won")
        elif answer == "no":
            print("you ingored a stranger and offended and you lose a game")
        else:
            print("Not a valid option, you loss")
else:
    print("not a valid option. You lose")

print("Thank you for playing!")





