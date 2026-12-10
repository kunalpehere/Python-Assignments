# 9. Create a list ages = [34, 18, 52, 27, 45, 19]. 
# Sort it in ascending order using sort() and print it. 
# Then sort it in descending order and print the top three ages using slicing.

ages = [34, 18, 52, 27, 45, 19]

print("Original List:", ages)

ages.sort()
print("Ascending Order:", ages)

ages.sort(reverse=True)
print("Descending Order:", ages)
print("Top 3 ages are:", ages[:3])