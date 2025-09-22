import random
def game():
    player=input("Input your name:")
    while True:
        r=random.randint(1,6)
        print(player,"Got number",r)
        answer=input("Do you want to replay a game?(Yes/No)")
        if answer=="Yes":
            continue
        else:
            print("Goodbye!")
            break
game()