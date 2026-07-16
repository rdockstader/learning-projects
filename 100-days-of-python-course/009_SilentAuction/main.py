bids = {}

print("Welcome to the secret auction program.")

bid_again = True
while bid_again:
    name = input("What is your name?: ").strip()

    while True:
        try:
            bid = int(input("What is your bid?: $").strip())
            break
        except ValueError:
            print("Please enter a valid number.")

    bids[name] = bid

    other_bidders = input("Are there any other bidders in the room (yes/no)").lower()

    if other_bidders == "yes":
        bid_again = True
        print("\n" * 100)
    else:
        bid_again = False


# my attempt
"""
highest_bid = 0
highest_bid_key = ""
for key in bids:
    cur_bid = bids[key]
    if cur_bid > highest_bid:
        highest_bid = cur_bid
        highest_bid_key = key


print(f"{highest_bid_key} won the bid, with a value of ${highest_bid}")
"""

# AI recommendation
highest_bid_key = max(bids, key=bids.get)
print(f"{highest_bid_key} won the bid, with a value of ${bids[highest_bid_key]}")
    

