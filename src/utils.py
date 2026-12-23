import json
import os
from src.task import Category, Product


def read_json(path: str) -> dict:
    path = os.path.abspath(path)
    with open(path, "r", encoding="UTF-8") as file:
        raw_data = json.load(file)
    return raw_data


def create_objects_from_json(raw_data: dict) -> list:
    categories = []
    for category in raw_data:
        products = []
        for product in category["products"]:
            # делаем распаковку класса, как в уроке
            products.append(Product(**product))

        category["products"] = products
        categories.append(Category(**category))

    return categories


if __name__ == "__main__":
    data = read_json("../data/products.json")
    products_objects = create_objects_from_json(data)

    print("\nСозданные категории и товары:")

    for category in products_objects:
        print(f"\nКатегория: {category.name}")
        print(f"Описание: {category.description}")
        print(f"Количество товаров: {len(category.products)}")

        for product in category.products:
            print(f"  Товар: {product.name}")
            print(f"  Цена: {product.price}")
            print(f"  Количество: {product.quantity}")

    print("\nПроверка счётчиков:")
    print(f"Количество категорий: {Category.category_count}")
    print(f"Количество товаров: {Category.product_count}")
