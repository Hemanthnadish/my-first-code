items=["oil","sugar","rice"]
amount=[110,45,70]
print("avaliable item")
print(items,amount)
total=0

while True:
    item=input("Enter the item name: ")
    if item=="ok":
        break
    if item in items:
        index = items.index(item)
        no=int(input("Enter tne no of item: "))
        cost=amount[index]*no
        total+=cost  
        print("Amount:",cost)
    else:    
        print("item was not avaliable")
      
print("Total amount",total)