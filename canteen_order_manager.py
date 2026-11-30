food = []

for i in range(1, 6):
    foods = str(input(f"Enter Order {i}: "))
    food.append(foods)

print(f"Original Orders: {food}")

Add = str(input("Enter additional order: "))
food.append(Add)
print(f"Updated Orders: {food}")

priority = str(input("Enter Priority Order: "))
food.insert(0, priority)
print(f"Updated Orders: {food}")

search = str(input("Search for an order: "))
if search in food:
    print(f"Number of Occurrences: {food.count(search)}")
    print(f"First Index: {food.index(search)}")
else:
    print("Order not found.")
remove_order = str(input("Enter Order to cancel: "))



if remove_order in food:
    food.remove(remove_order)
    print(f"Updated Orders: {food}")
else:
    print("Order not found.")

if len(food) > 0:
    removed = food.pop()
    print(f"Last Order Removed: {removed}")

food.sort()

print("===== FINAL ORDER REPORT =====")
print(f"Orders: {food}")
print(f"Total Remaining Orders: {len(food)}")
