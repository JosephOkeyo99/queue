# ZONE 1: Setup (Must exist first)
billing_queue = [1,2,3]

# ZONE 2: Input (Collect data before checking it)
name = input("Visitor name: ")
service = input("Service needed: ")

# ZONE 3: Logic (Make decisions using the inputs above)
if service == "billing":
    billing_queue.append(name)

# ZONE 4: Output (Show the updated result last)
print("Current billing line:", billing_queue)
