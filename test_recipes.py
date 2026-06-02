import pytest
from main import Ingredient, Recipe, DietaryRecipe, ShoppingList


def test_create_ingredient():
    ingredient = Ingredient("Мука", 500, "г")

    assert ingredient.name == "Мука"
    assert ingredient.quantity == 500.0
    assert ingredient.unit == "г"


def test_str():
    ingredient = Ingredient("Мука", 500, "г")

    assert str(ingredient) == "Мука: 500.0 г"


def test_equal_ingredients():
    ing1 = Ingredient("Мука", 500, "г")
    ing2 = Ingredient("Мука", 1000, "г")

    assert ing1 == ing2


def test_not_equal_name():
    ing1 = Ingredient("Мука", 500, "г")
    ing2 = Ingredient("Сахар", 500, "г")

    assert ing1 != ing2


def test_not_equal_unit():
    ing1 = Ingredient("Мука", 500, "г")
    ing2 = Ingredient("Мука", 500, "кг")

    assert ing1 != ing2
# 
def test_create_recipe():
    recipe = Recipe("Пицца")

    assert recipe.title == "Пицца"
    assert recipe.ingredients == []


def test_add_new_ingredient():
    recipe = Recipe("Пицца")
    ingredient = Ingredient("Мука", 500, "г")

    recipe.add_ingredient(ingredient)

    assert len(recipe.ingredients) == 1
    assert recipe.ingredients[0] == ingredient


def test_add_same_ingredient():
    recipe = Recipe("Пицца")

    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe.add_ingredient(Ingredient("Мука", 200, "г"))

    assert len(recipe.ingredients) == 1
    assert recipe.ingredients[0].quantity == 700


def test_scale_recipe():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))

    new_recipe = recipe.scale(2)

    assert new_recipe is not recipe
    assert new_recipe.ingredients[0].quantity == 1000
    assert recipe.ingredients[0].quantity == 500


def test_scale_invalid_ratio():
    recipe = Recipe("Пицца")

    with pytest.raises(ValueError):
        recipe.scale(0)


def test_recipe_len():
    recipe = Recipe("Пицца")

    recipe.add_ingredient(Ingredient("Мука", 500, "г"))
    recipe.add_ingredient(Ingredient("Сыр", 200, "г"))

    assert len(recipe) == 2
# 
def test_add_recipe():
    shopping = ShoppingList()

    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))

    shopping.add_recipe(recipe, 2)

    assert len(shopping._items) == 1


def test_add_recipe_invalid_portions():
    shopping = ShoppingList()

    recipe = Recipe("Пицца")

    with pytest.raises(ValueError):
        shopping.add_recipe(recipe, 0)


def test_remove_recipe():
    shopping = ShoppingList()

    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))

    shopping.add_recipe(recipe, 1)
    shopping.remove_recipe("Пицца")

    assert len(shopping._items) == 0


def test_remove_recipe_not_exists():
    shopping = ShoppingList()

    shopping.remove_recipe("Не существует")

    assert len(shopping._items) == 0


def test_get_list_sum():
    shopping = ShoppingList()

    recipe1 = Recipe("Пицца")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))

    recipe2 = Recipe("Хлеб")
    recipe2.add_ingredient(Ingredient("Мука", 300, "г"))

    shopping.add_recipe(recipe1, 1)
    shopping.add_recipe(recipe2, 1)

    result = shopping.get_list()

    assert result[0].quantity == 800


def test_get_list_sorted():
    shopping = ShoppingList()

    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Сыр", 200, "г"))
    recipe.add_ingredient(Ingredient("Мука", 500, "г"))

    shopping.add_recipe(recipe, 1)

    result = shopping.get_list()

    assert result[0].name == "Мука"


def test_add_shopping_lists():
    list1 = ShoppingList()
    list2 = ShoppingList()

    recipe1 = Recipe("Пицца")
    recipe1.add_ingredient(Ingredient("Мука", 500, "г"))

    recipe2 = Recipe("Хлеб")
    recipe2.add_ingredient(Ingredient("Сахар", 100, "г"))

    list1.add_recipe(recipe1, 1)
    list2.add_recipe(recipe2, 1)

    new_list = list1 + list2

    assert len(new_list._items) == 2
    assert len(list1._items) == 1
    assert len(list2._items) == 1