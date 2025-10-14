class Recipe:
    def __init__(self, name, ingredients, category):
        self.name = name
        self.ingredients = ingredients
        self.category = category

    def display(self):
        print(f"  Recipe Name: {self.name}")
        print(f" Category: {self.category}")
        print(" Ingredients:")
        for item in self.ingredients:
            print(f"   - {item}")
        print("------------------------------")


class RecipeManager:
    def __init__(self):
        self.recipes = []

    def add_recipe(self, recipe):
        self.recipes.append(recipe)
        print(f" '{recipe.name}' added successfully!\n")

    def list_all(self):
        if not self.recipes:
            print(" No recipes available yet.")
            return
        print("All Recipes:")
        for recipe in self.recipes:
            recipe.display()

    def find_by_category(self, category):
        found = False
        print(f"Recipes in category '{category}':")
        for recipe in self.recipes:
            if recipe.category.lower() == category.lower():
                recipe.display()
                found = True
        if not found:
            print("No recipes found in this category.\n")

    def find_by_ingredient(self, ingredient):
        found = False
        print(f"Recipes containing '{ingredient}':")
        for recipe in self.recipes:
            if ingredient.lower() in [i.lower() for i in recipe.ingredients]:
                recipe.display()
                found = True
        if not found:
            print("No recipes found with that ingredient.\n")


if __name__ == "__main__":
    manager = RecipeManager()

    r1 = Recipe("Chocolate Cake", ["flour", "sugar", "cocoa powder", "eggs"], "Dessert")
    r2 = Recipe("Chicken Soup", ["chicken", "carrots", "onions", "salt"], "Soup")
    r3 = Recipe("Beef Stew", ["beef", "potatoes", "onions", "tomato sauce"], "Main Course")

    manager.add_recipe(r1)
    manager.add_recipe(r2)
    manager.add_recipe(r3)

    manager.list_all()
    manager.find_by_category("Soup")
    manager.find_by_ingredient("beef")
