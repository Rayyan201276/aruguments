def create_profile(first_name, last_name. age= "Not given"):
    profile = f"{first_name} {last_name}, Age: {age}"
    return profile

# Positional arguments - order matters!
result = create_profile("Jhon", "Doe", 30)
print(result)   #Output: John Doe, Age:25

# Wrong order = wrong result
result2 = create_profile(25, "Jhon", "Doe")
print(result2) 


#Keyword argument
def create_profile(first_name, last_name. age= "Not given"):
    profile = f"{first_name} {last_name}, Age: {age}"
    return profile

# Keyword arguments - order dosen't matter
result = create_profile(age=25, first_name="John", last_name="Doe")
print(result)

# Mix positional and keyword
result2 = create_profile("John", last_name="Doe", age=25)
print(result2) 



#Default Argument
def send_email(recipient, subject="No subject", priority="Normal"):
    message = f"To: {recipient}, Subject: {subject}, Priority: {priority}"
    return message 

# Using all default 
print (send_email("alice@email.com"
# Override some defaults
print(send_email("bob@email.com", "Meeting at 3PM"))
# Override all
print(send_email("charlie@email.com", "Urgent", "High"))

def add_all(*numbers) :
    """Add any number of numbers together"""
    total = 0
    for num in numbers:
        total += num
    return total

print(add_all(5))   #5
print(add_all(5, 3)) # 8
print(add_all(5, 3, 2, 10)) # 20
print(add_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)) #55



