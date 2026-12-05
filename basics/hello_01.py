class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def speak(self):
        print("Generic animal sound")

#Create and print

animal1 = Animal("Fluffy", 5)
animal2 = Animal("Buddy", 3)

print(f"{animal1.name} is {animal1.age} years old")
print(f"{animal2.name} is {animal2.age} years old")