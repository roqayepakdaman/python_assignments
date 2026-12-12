import random
your_input = input("pls enter a number:\n1:ston\n 2:paper\n3:scissors\n\n")
print(type(your_input))
computer = random.choice(["1", "2", "3"])
print("your choice:", your_input)
print("computer choice:", computer)
if your_input == computer:
    print("draw!")
elif your_input == "1" and computer == "3":
    print("you won!")
elif your_input == "2" and computer == "1":
    print("you won")
elif your_input == "3" and computer == "2":
    print("you won")
elif your_input in ["1", "2", "3"]:
    print("compuer wins")

else:
    print("invalid")
