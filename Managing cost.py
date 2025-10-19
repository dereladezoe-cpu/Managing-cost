#This is for calculating the cost of a cake depending on the grams
#measured in grams
#1 pound = 453.6 grams
#753.5grams = 1 cake
#Therefore 1 cake should equal £1.66
# so if user wanted 8 cakes its 1.66 times 8

inp= int(input("How much cake do you want? "))

cost = inp * 1.66
total_cost = str(cost)

print(f"That will be £{cost:.2f}")

