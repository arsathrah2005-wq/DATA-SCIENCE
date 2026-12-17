# #heads or tails

# import random
# import matplotlib.pyplot as plt
# def cointoss():
#     if(random.randint(0,1)==0):
#         return "Heads"
#     else:
#         return "tails"
# def sim():
#     n=1000
#     result={"Heads":0,"tails":0}
#     for _ in range(n):
#         result[cointoss()]+=1
#     print("Head toss : ",result["Heads"])
#     print("Tail toss : ",result["tails"])
#     head=result["Heads"]/n
#     tail=result["tails"]/n
#     print("Head prob : ",head*100)
#     print("Tail prob : ",tail*100)
#     labels=result.keys()
#     counts=result.values()
#     plt.bar(labels,counts,color=["blue","skyblue"])
#     plt.show()
# sim()



# #dice probability

# import random
# import matplotlib.pyplot as plt
# def diceroll():
#     return random.randint(1, 6)
# def sim():
#     n = 50
#     result = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}
#     for _ in range(n):
#         result[diceroll()] += 1
#     print("Dice Results:")
#     for number in result:
#         print(f"{number} count:", result[number])
#     print("\nProbability:")
#     for number in result:
#         probability = result[number] / n * 100
#         print(f"{number} probability: {probability:.2f}%")
#     labels = result.keys()
#     counts = result.values()
#     plt.bar(labels, counts, color="skyblue")
#     plt.xlabel("Dice Number")
#     plt.ylabel("Count")
#     plt.title("Dice Roll Simulation")
#     plt.xticks(range(1, 7))
#     plt.show()
# sim()


# #atm simulation
# import random
# import matplotlib.pyplot as plt
# def atm_simulation():
#     balance = 10000
#     n = 100
#     result = {
#         "Balance": 0,
#         "Deposit": 0,
#         "Withdraw":0
#     }
#     for i in range(n):
#         choice = random.choice(["Balance", "Deposit", "Withdraw"])
#         if choice == "Balance":
#             result["Balance"] += 1
#         elif choice == "Deposit":
#             amount = random.randint(500, 2000)
#             balance += amount
#             result["Deposit"] += 1
#         elif choice == "Withdraw":
#             amount = random.randinz00, 2000)
#             result["Withdraw"] += 1
#             if balance >= amount:
#                 balance -= amount
#     print("ATM Simulation Results")
#     print("----------------------")
#     print("Final Balance: Rs.", balance)
#     for transaction in result:
#         print(transaction, "Count:", result[transaction])
#     print("\nTransaction Probability")
#     for transaction in result:
#         probability = result[transaction] / n * 100
#         print(transaction, ":", round(probability, 2), "%")
#     labels = result.keys()
#     counts = result.values()
#     plt.bar(labels, counts, color=["blue", "green", "orange"])
#     plt.xlabel("Transaction Type")
#     plt.ylabel("Number of Transactions")
#     plt.title("ATM Transaction Simulation")
#     plt.show()
# atm_simulation()


#basket ball

import random
import matplotlib.pyplot as plt

def ball_simulation():
    balls = ["Red", "Blue", "Green", "Yellow", "violet"]

    n = int(input("How many times to pick a ball: "))

    result = {
        "Red": 0,
        "Blue": 0,
        "Green": 0,
        "Yellow": 0,
        "violet": 0
    }

    for i in range(n):
        ball = random.choice(balls)
        result[ball] += 1

    print("\nBall Results")

    for colour, count in result.items():
        print(colour, ":", count)

    print("\nProbability")

    for colour, count in result.items():
        probability = count / n * 100
        print(colour, ":", round(probability, 2), "%")

    plt.bar(result.keys(), result.values(),
            color=["red", "blue", "green", "gold", "gray"])

    plt.xlabel("Ball Colour")
    plt.ylabel("Number of Times Picked")
    plt.title("Colour Ball Probability Simulation")
    plt.show()

ball_simulation()
