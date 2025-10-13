# Questions of the week

# 1. What is the difference between a list and a tuple in Python?


# 2. What is the result of this code snippet? Answer the questions in comments.

# Is this a list, tuple, set, or dictionary?
x = [1, 2, 3]

x.append(4)
print(x)

# What is the type of y?
y = x[3] % 5
print(y)

if(y != 0):
    print("Hello")
else:
    print("Goodbye")

# What is the length of x?
for value in x:
    print(value)

# What is the output of this code snippet?

# 3. How do you add items to a dictionary?

my_dict = {
    "name": "Alice",
    "age": 30,
    "occupation": "Engineer",
    "hobbies": ["reading", "traveling", "swimming"],
    "height": 5.5
}

# Choose from the following options
# my_dict["city"] = "New York"
# my_dict.update({"city": "New York"})
# my_dict.add("city", "New York")

print(my_dict)

# How would you access the value "swimming" from the dictionary above?

#4. Bonus: What will be the output of this code snippet?

a = 'Hello'
b = 'World'

if(a > b):
    print(a + ' is greater than ' + b)
elif(a < b):
    print(a + ' is less than ' + b)
else:
    print(a + ' is equal to ' + b)

## Practice Exercise (In Class) << then, like last week you customize + submit it
# We're gonna create hangman

# Ideas for expansion:
# 1. Allow the user to guess the whole word
# 2. Allow the user to choose difficulty 
# 3. Allow the user to choose the word
# 4. Have the game choose a random word from a list (maybe using a dictionary)
# 5. Have the game continue with new words until the user wants to stop (maybe using match/case)


## HW (Due SUNDAY):
# 1. Finish and submit this exercise (must have customizations)
# 2. Read through documentation on functions, OOP, Classes/Objects,
#    inheritance, iterators + polymorphism
# 3. Brainstorm 3 ideas for your first project that will use all of these concepts (last 3 weeks).
#    Submit to me before class and I'll put notes on them