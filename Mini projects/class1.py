class Superhero:
    def __init__(self, name, superpower, strength_level):
        self.name = name
        self.superpower = superpower
        self.strength_level = strength_level

    def introduce(self):
        print("I am " + self.name+ " and my power is " +self.superpower+"!")
        


spiderman = Superhero("Spider-Man", "Web-slinging", 85)
elsa = Superhero("Elsa", "Ice magic", 80)


spiderman.introduce()
elsa.introduce()
print(spiderman.strength_level)