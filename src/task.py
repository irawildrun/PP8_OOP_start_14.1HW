class Product:
    """Класс продукта"""

    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name, description, price, quantity):
        """метод инициализации класса"""

        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """ ""Класс категории продукта"""

    name: str
    description: str
    products: list

    category_count = 0
    product_count = 0

    def __init__(self, name, description, products):
        """метод инициализации класса"""

        self.name = name
        self.description = description
        self.products = products

        Category.category_count += 1
        Category.product_count += len(products)
