# - Create a list of 5 animals called zoo

# - Delete the animal at the 3rd index.

# - Append a new animal at the end of the list

# - Delete the animal at the beginning of the list.

# - Print all the animals

# - Print only the first 3 animals


animal_list = ["Lion","Tiger","Cow","Cat","Deer"]
print(f"Animals :  {animal_list}")
print(f"Delete the animal at the 3rd index :  {animal_list.pop(3)}, {animal_list}")
print(f"Append a new animal at the end of the list : {animal_list.append("Goat")}")
print(f"Delete the animal at the beginning of the list :  {animal_list.pop(0)} , {animal_list}")
print(f"Slicing : {animal_list[0:3]}")