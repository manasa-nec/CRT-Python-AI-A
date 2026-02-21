import random

class OutfitGenerator:
    def generate(self, preferences):
        colors = ["Black", "White", "Blue", "Red", "Beige"]
        categories = ["Top", "Bottom", "Jacket", "Shoes"]

        outfit = {
            "Top": random.choice(colors),
            "Bottom": random.choice(colors),
            "Shoes": random.choice(colors)
        }

        return {
            "style": preferences["occasion"],
            "outfit": outfit
        }


if __name__ == "__main__":
    generator = OutfitGenerator()
    preferences = {"occasion": "casual"}
    result = generator.generate(preferences)
    print("Generated Outfit:")
    print(result)