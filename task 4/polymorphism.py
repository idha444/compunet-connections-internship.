class Dog:                    #class
    def sound(self):
        print("Dog barks")

class Cat:                    #class 
    def sound(self):
        print("Cat meows")

class Cow:                    #class
    def sound(self):
        print("Cow moos")


dog = Dog()
cat = Cat()
cow = Cow()

dog.sound()
cat.sound()
cow.sound()

class Animal:                  #method overriding
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

dog = Dog()
dog.sound()


class Dogs:                    #duck typing
    def sound(self):
        print("Barks")
class Cats:
    def sound(self):
        print("Meows")

def make_sound(animal):
    animal.sound()

make_sound(Dogs())
make_sound(Cats())


