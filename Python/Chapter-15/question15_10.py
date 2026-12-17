# 10. Create a set guest_list = {"Anil", "Bina", "Chetan"}. 
# Add "Deepa" using add(), add {"Esha", "Farhan"} using update(), 
# remove "Bina" using remove(), and try to remove "Gaurav" using discard(). 
# Print the set after every step. 
# Finally, clear the set and print it.

guest_list = {"Anil", "Bina", "Chetan"}

guest_list.add("Deepa")
print("After add('Deepa'):", guest_list)

guest_list.update({"Esha", "Farhan"})
print("After update({'Esha', 'Farhan'}):", guest_list)

guest_list.remove("Bina")
print("After remove('Bina'):", guest_list)

guest_list.discard("Gaurav")
print("After discard('Gaurav'):", guest_list)

guest_list.clear()
print("After clear():", guest_list)