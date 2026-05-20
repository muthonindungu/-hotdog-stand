def total_cost(hotdog,ketchup, mustard,onion):
    topping_count = ketchup + mustard + onion
    cost = (hotdog * 2.00) + (topping_count * 0.50)
    return cost

name=input("Welcome to Soni's Hotdog Stand, what is your name?")
print("Hello,",name," ! Lets take your order.")
hotdogs=int(input("How many hotdogs would you like," +name+"?"))
ketchup = input("Would you like ketchup? (yes/no) ") == "yes"
mustard = input("Would you like mustard? (yes/no) ") == "yes"
onion = input("Would you like onion? (yes/no) ") == "yes"


bill = total_cost(hotdogs, ketchup, mustard, onion)
print("Thank you,", name, "!")
print("Your total is $", bill)