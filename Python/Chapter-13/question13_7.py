# 7. Create a list queue = ["Ravi", "Sana", "Tushar", "Uma"]. 
# Remove the first person in the queue using pop(0) and print the name of the removed person. 
# Then remove "Tushar" using remove() and print the final queue.

queue = ["Ravi", "Sana", "Tushar", "Uma"]

removed_person = queue.pop(0)
print("Removed person:", removed_person)

queue.remove("Tushar")
print("Final queue:", queue)