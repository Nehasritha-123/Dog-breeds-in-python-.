class Dog:
    species = "canine"
    def __init__(self, breed, name):  
        self.breed = breed  
        self.name = name  
dog1 = Dog("Corgi", "Peanut")
dog2 = Dog("Dachshund", "Luna")

print("Peanut is a {}".format(dog1.species))
print("Luna is also a {}".format(dog2.species))

print("{} is a {}.".format(dog1.name, dog1.breed))
print("{} is a {}.".format(dog2.name, dog2.breed))
