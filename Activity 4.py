class Parrot:

    # Class Attribute
    species = "bird"

    # instance attribute
    def __init__(self,name,age):
          self.name = name
          self.age = age


# instantiate the Parrot class
blu = Parrot("Blu" , 10)
woo = Parrot("Woo" , 15)
Poo = Parrot("Poo" , 18)

# acess the class attribute
print("Blu is a {}" . format(blu.species))
print("Woo is  a {}" . format(woo.species))
print("Poo is a {}" . format(Poo.species))

# acess the instance attributes
print("{} is {} years old" . format(blu.name,blu.age))
print("{} is {} years old" . format(woo.name,woo.age))
print("{} is {} years old" . format (Poo.name, Poo.age))