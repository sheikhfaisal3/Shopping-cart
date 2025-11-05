def cart():
    items = []

    shopping = True
    total = 0
    user = input("add product to your cart : ") 
    while shopping :
        if user == "leave" :
            print(f"{items}")
            break
        else:
            
            items.append(user)
            user = input("add product to your cart : ") 
    for item in items:
        print(item)
cart()
