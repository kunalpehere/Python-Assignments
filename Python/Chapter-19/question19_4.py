# 4. Write a function `student_details(name, course, city)` that prints all three details in one sentence. 
# Call it with positional arguments in the wrong order and write a comment about what happens. 
# Then fix the call using keyword arguments.

def student_details(name, course, city):
    print(f"{name} is enrolled in {course} from {city}.")


# Wrong positional order: arguments are assigned by position, not meaning
student_details("Pune", "B.Tech", "Kunal")
# Comment: Because positional arguments match parameters by order, "Pune" becomes
# name, "B.Tech" becomes course, and "Kunal" becomes city—producing a scrambled sentence.

# Fixed using keyword arguments: parameter names explicitly match each value
student_details(name="Kunal", course="B.Tech", city="Pune")