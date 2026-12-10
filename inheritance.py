#parent classs/super class/base class
class Animal:
    isMammal =True
    age = 3

    def movement(self):
        print("Animal is moving")

#child class/sub class/derived class

class Dog(Animal):

    def bark(self):
        print("woof!!woof!!")

class Cat:
    def meow(self):
        print("meow!! meow!!")

dog1 = Dog()
dog1.movement()
print(dog1.age)