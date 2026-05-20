class person:
    def __init__(self , n , o):
        self.name = n
        self.occupation = o

    def info(self):
        print(f"name: {self.name} is a {self.occupation} ")

a = person("john", "doctor")
b = person("michael", "engineer")
a.info()
b.info()
