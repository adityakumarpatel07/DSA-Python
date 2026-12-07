# Day 6: Object-Oriented Programming (OOPs) in Python

# Part 1: Class Variables & Encapsulation (Private Attributes)
class BankAccount:
    bank = "State Bank of India"

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


print(BankAccount.bank)
acc = BankAccount(1000)
acc.deposit(500)
print(acc.get_balance())


# Part 2: Inheritance & Polymorphism (Method Overriding)
class Animals:
    kingdom = "Animalia"

    def __init__(self, name, species):
        self.name = name
        self.species = species

    def info(self):
        print(self.name)
        print(self.species)
        print(self.kingdom)

    def speak(self):
        return "This animal makes sound!"


class Dog(Animals):
    def __init__(self, name, species):
        super().__init__(name, species)

    def speak(self):
        return "Bark"


class Cat(Animals):
    def __init__(self, name, species):
        super().__init__(name, species)

    def speak(self):
        return "Meow"


ani = Animals("Janvar", "Janvar")
cat = Cat("Kittu", "Billi")
dog = Dog("Sheru", "Kutta")

ani.info()
dog.info()
cat.info()

print(ani.speak())
print(dog.speak())
print(cat.speak())