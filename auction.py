
def find_higgest_bidder(bidding_dictionary):
    winner = ""
    highest_bid = 0

    max(bidding_dictionary)

    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(f"The winner is {winner}with amount {highest_bid}.")

bids ={}

continue_bidding = True
while continue_bidding:
    name = input("What is your name? ")
    price = int(input("What is your price?: $  "))
    bids[name] = price
    should_continue =input("Are there any other bidders? ('yes'/'no'): \n").upper()

    if should_continue == "NO":
        continue_bidding = False
        find_highest_bid = bids
    elif should_continue == "YES":
        print("\n"*100)

