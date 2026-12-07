# Given: my_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

# - Create a while loop that prints all elements of the my_list variable 3 times.

# - When printing the elements, use a for loop to print the elements

# - However, if the element of the for loop is equal to Monday, continue without printing

weeks = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

i = 0
while i < 3:
    i+=1
    for j in weeks:
        if j == "Monday":
            continue
        print(f"Weeks : {j}")