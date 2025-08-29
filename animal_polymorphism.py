class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def move(self):
        pass

    def make_sound(self):
        pass


class Bird(Animal):
    def __init__(self, name, wingspan):
        super().__init__(name, "Bird")
        self.wingspan = wingspan

    def move(self):
        return f"{self.name} is flying through the air with a wingspan of {self.wingspan} inches! 🦅"

    def make_sound(self):
        return f"{self.name} says: Tweet! Tweet! 🎵"


class Fish(Animal):
    def __init__(self, name, habitat):
        super().__init__(name, "Fish")
        self.habitat = habitat

    def move(self):
        return f"{self.name} is swimming in the {self.habitat}! 🐠"

    def make_sound(self):
        return f"{self.name} says: Blub! Blub! 💭"


class Cheetah(Animal):
    def __init__(self, name, top_speed):
        super().__init__(name, "Cheetah")
        self.top_speed = top_speed

    def move(self):
        return f"{self.name} is sprinting at {self.top_speed} mph! 🐆"

    def make_sound(self):
        return f"{self.name} says: Roar! 🗣️"


# Example usage
if __name__ == "__main__":
    # Create different animals
    eagle = Bird("Eddie", 72)
    nemo = Fish("Nemo", "coral reef")
    chester = Cheetah("Chester", 70)

    # List of animals
    animals = [eagle, nemo, chester]

    # Demonstrate polymorphism
    print("Animal Movement Demonstration:")
    print("-" * 30)
    for animal in animals:
        print(animal.move())
        print(animal.make_sound())
        print()
