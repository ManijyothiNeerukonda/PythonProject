# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

import art
print(art.logo)
bidders_dictionary={}

def highest_bidder(bidder_dictionary):
    #max_value = max(bidders, key=bidders.get)
    winner=""
    highestbid=0
    for bidder in bidder_dictionary:
        if bidder_dictionary[bidder] > highestbid:
            highestbid=bidder_dictionary[bidder]
            winner=bidder

    print(f"The winner is {winner} with a bid of ${bidder_dictionary[winner]}.")

are_other_bidders = True
while are_other_bidders:
    name=input("Whats your name?: ")
    bid=float(input("Whats your bid?: $"))
    bidders_dictionary[name]=bid
    are_other_bidders=input("Are there any other bidders? Type 'yes or 'no'.")
    print("\n"*100)
    if are_other_bidders=="no":
         are_other_bidders=False
#print(bidders_dictionary)

highest_bidder(bidder_dictionary=bidders_dictionary)



