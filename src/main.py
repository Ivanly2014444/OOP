class Product:
    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            if value < self.__price:
                user = input("Вы уверены, что хотите понизить цену? (y/n): ")
                if user == "y":
                    self.__price = value
                else:
                    print("Ну нет ,так нет")
            elif value >= self.__price:
                self.__price = value

    @classmethod
    def new_product(cls, product_data, products_list):
        for p in products_list:
            if p.name == product_data["name"]:
                p.quantity += product_data["quantity"]
                p.price = max(p.price, product_data["price"])
                return p
        return cls(**product_data)


class Category:
    name: str
    description: str
    products: list
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def add_product(self, product):
        self.__products.append(product)
        Category.product_count += 1
        return self.__products

    @property
    def products(self):
        new_str = ""
        for p in self.__products:
            new_str += f"{p.name}, {p.price} руб. Остаток: {p.quantity} шт.\n"
        return new_str
