class Fighter:
    def move(self):
        raise NotImplementedError("This method should be overridden by subclasses.")


class Ninja(Fighter):
    def move(self):
        print("The Ninja moves silently in the shadows... 🥷🌑")


class Boxer(Fighter):
    def move(self):
        print("The Boxer bobs and weaves with sharp jabs... 🥊👊")


class Wrestler(Fighter):
    def move(self):
        print("The Wrestler charges in and grapples... 🤼‍♂️💥")


# Polymorphism in action
fighters = [Ninja(), Boxer(), Wrestler()]

for fighter in fighters:
    fighter.move()