from art import logo

bid = {}

again = True

print(logo)

while again:
    winner = ""
    highest_amount = 0
    user_name = input("Enter your name: ")
    bid_amount = int(input("Enter your bid: $"))
    want_to_add = input("Would you like to add another bid? (Y/N): ").lower()
    bid[user_name] = bid_amount
    if want_to_add == "n":
        again = False
        for key in bid:
            if highest_amount < bid[key]:
                highest_amount = bid[key]
                winner = key
        print(f"Thank you for playing!\nHighest bid was ${highest_amount} from {winner}.")
    elif want_to_add == "y":
        print("\n" * 100)
