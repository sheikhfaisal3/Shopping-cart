lists = {
    "bag":12,
    "toy":9,
    "apple":9.3,
    "coffe":5,
    "shirt":12,
    "shorts":7.55,
    "sweater":50,
    "football":84,
    "shoe":150, 
}
print("------------list of items--------------")
for key,value in lists.items():
    print(f"{key} = ${value}")
print()    
print("------------End of list----------------")    
total = 0 
items=[]    
while True:  
    user = input("Enter the name of product yo want to add in to your cart or 'Q' to quit : ").lower() 
    if user in lists.keys():
        quantity = int(input("enter quantity : "))
        price = lists.get(user)
        items.append(f"{user} * {quantity} = ${price * quantity}")
        total += quantity * price
    elif user == "q":
        print("----List of your items----- ")
        i =1
        for item in items :
            print(f"{i}. {item}")
            i+=1   
        break
    else :
        print(f"{user} is not available")
print("------------------------------")
print(f"Your total = ${total:.2f}") 
print("------------------------------")
buy = input("Do you want to buy these products press Y for 'YES' and N for 'NO' :").lower()
if buy == "y":
    print("Thank you for shopping.bye")
else:
    print("You have'nt purchased anything. bye")

