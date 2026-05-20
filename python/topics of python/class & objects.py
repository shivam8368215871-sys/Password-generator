# class and objects

# A class is a blueprint or a template for creating objects, providing initial values
# for state (member variables or attributes), and implementations of behavior
# (member functions or methods). The jiser-defined objects are created using
# the class keyword.

class person:
    name = "unknown"
    occupation = "software developer"
    networth = 33

    def info(self):
        print("name:",self.name)
        print("occupation:",self.occupation)
        print("networth:",self.networth)

a = person()
a.name = "john"
a.occupation = "doctor"
print(a.name,a.occupation)
print(person.name,person.occupation)

a.info()


# self parameter

# The self parameter is a reference to the current instance of the class, and is
# used to access variables that belongs to the class.

# It must be provided as the extra parameter inside the method definition.

# Example:

class Details:
      name = "Rohan"
      age = 20

def desc(self):
       print("My name is", self.name1, "and I'm", self.age,
"years old.")

obj1 = Details()
obj1.desc() 