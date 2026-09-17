from abc import ABC, abstractmethod


class LogMixin:
    """Класс-миксин для логирования создания объекта"""

    def log_creation(self):
        print(f"Создан объект: {repr(self)}")


class BaseProduct(ABC):
    """Базовый абстрактный класс для всех продуктов"""

    @abstractmethod
    def __init__(self, name, description, price, quantity, *args, **kwargs):
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
        else:
            self.quantity = quantity
        self.name = name
        self.description = description
        self.price = price
        super().__init__(*args, **kwargs)


class Product(BaseProduct, LogMixin):
    """Основной класс продукта, который теперь наследует и миксин, и абстрактный класс"""

    def __init__(self, name, description, price, quantity, *args, **kwargs):
        super().__init__(name, description, price, quantity, *args, **kwargs)
        if type(self) is self.__class__:
            self.log_creation()

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}', '{self.description}', {self.price}, {self.quantity})"

    def __str__(self):
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Разная продукция")
        else:
            p1 = self.price * self.quantity
            p2 = other.price * other.quantity
            return p1 + p2

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return

        current_price = getattr(self, f"_{self.__class__.__name__}__price", None)
        if current_price is None:
            self.__price = value
        else:
            if value < self.__price:
                user = input("Вы уверены, что хотите понизить цену? (y/n): ")
                if user == "y":
                    self.__price = value
                else:
                    print("Ну нет, так нет")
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


class Category(LogMixin):
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)
        self.log_creation()

    def __repr__(self):
        return f"{self.__class__.__name__}('{self.name}', '{self.description}', {self.__products})"

    def __str__(self):
        total_quantity = 0
        for product in self.__products:
            total_quantity += product.quantity
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def add_product(self, product):
        if isinstance(product, Product):
            self.__products.append(product)
            Category.product_count += 1
            return self.__products
        else:
            raise TypeError

    def avg_price(self):
        total_price = 0
        try:
            for p in self.__products:
                total_price += p.price
            avg_pr = total_price / len(self.__products)
            return avg_pr
        except ZeroDivisionError:
            print("В категории нет товаров")
            return 0



    @property
    def products(self):
        new_str = ""
        for p in self.__products:
            new_str += f"{p.name}, {p.price} руб. Остаток: {p.quantity} шт.\n"
        return new_str


class Smartphone(Product):

    def __init__(
        self, name, description, price, quantity, efficiency, model, memory, color, *args, **kwargs
    ):
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        super().__init__(name, description, price, quantity, *args, **kwargs)


    def __repr__(self):
        return (
            f"{self.__class__.__name__}('{self.name}', '{self.description}', {self.price}, {self.quantity}, "
            f"{self.efficiency}, '{self.model}', {self.memory}, '{self.color}')"
        )


class LawnGrass(Product):
    def __init__(
        self, name, description, price, quantity, country, germination_period, color, *args, **kwargs
    ):
        self.country = country
        self.germination_period = germination_period
        self.color = color
        super().__init__(name, description, price, quantity, *args, **kwargs)

    def __repr__(self):
        return (
            f"{self.__class__.__name__}('{self.name}', '{self.description}', {self.price}, {self.quantity}, "
            f"'{self.country}', {self.germination_period}, '{self.color}')"
        )

if __name__ == '__main__':
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    print(product1.name)
    print(product1.description)
    print(product1.price)
    print(product1.quantity)

    print(product2.name)
    print(product2.description)
    print(product2.price)
    print(product2.quantity)

    print(product3.name)
    print(product3.description)
    print(product3.price)
    print(product3.quantity)

    category1 = Category("Смартфоны",
                         "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций для удобства жизни",
                         [product1, product2, product3])

    print(category1.name == "Смартфоны")
    print(category1.description)
    print(len(category1.products))
    print(category1.category_count)
    print(category1.product_count)

    product4 = Product("55\" QLED 4K", "Фоновая подсветка", 123000.0, 7)
    category2 = Category("Телевизоры",
                         "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
                         [product4])

    print(category2.name)
    print(category2.description)
    print(len(category2.products))
    print(category2.products)

    print(Category.category_count)
    print(Category.product_count)