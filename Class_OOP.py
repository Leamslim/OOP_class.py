
class MartialArtist:
    def __init__(self, name, style, belt_rank):
        self.name = name
        self.style = style
        self._belt_rank = belt_rank  # protected attribute for encapsulation

    def introduce(self):
        print(f"I'm {self.name}, a {self._belt_rank} belt in {self.style}.")

    def train(self):
        print(f"{self.name} is training hard in {self.style}... 🥋💥")

    # Getter for belt rank
    def get_belt_rank(self):
        return self._belt_rank


# Child class with inheritance
class Kickboxer(MartialArtist):
    def __init__(self, name, belt_rank, knockouts):
        super().__init__(name, "Kickboxing", belt_rank)
        self.knockouts = knockouts

    def introduce(self):
        print(
            f"I'm {self.name}, a {self._belt_rank} belt Kickboxer with {self.knockouts} KOs! 🥊💥"
        )

    def fight(self):
        print(f"{self.name} is throwing fast combos in the ring... 🥊⚡")


# Example usage
fighter1 = MartialArtist("Bruce", "Karate", "Black")
fighter2 = Kickboxer("Ivy", "Red", 12)

fighter1.introduce()
fighter1.train()

fighter2.introduce()
fighter2.train()
fighter2.fight()