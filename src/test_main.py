import pytest

from .main import Category, Product, Smartphone, LawnGrass, BaseProduct


@pytest.fixture()
def sample_product():
    return Product(
        "Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5
    )


def test_product_init(sample_product):
    assert sample_product.name == "Samsung Galaxy S23 Ultra"
    assert sample_product.description == "256GB, Серый цвет, 200MP камера"
    assert sample_product.price == 180000.0
    assert sample_product.quantity == 5


@pytest.fixture()
def sample_category(sample_product):
    return Category(
        "Телевизоры",
        "Современный телевизор, который позволяет наслаждаться "
        "просмотром, станет вашим другом и помощником",
        [sample_product],
    )


def test_category_init(sample_category, sample_product):
    assert sample_category.name == "Телевизоры"
    assert (
        sample_category.description
        == "Современный телевизор, который позволяет наслаждаться "
        "просмотром, станет вашим другом и помощником"
    )
    expected_output = (
        f"{sample_product.name}, "
        f"{sample_product.price} руб. Остаток: "
        f"{sample_product.quantity} шт.\n"
    )
    assert sample_category.products == expected_output
    assert Category.category_count == 1
    assert Category.product_count == 1


def test_add_product(sample_category):
    new_product = Product(" Ultra", "6GB, Черный цвет, 2MP камера", 1800.0, 1)
    old_count = Category.product_count
    sample_category.add_product(new_product)
    assert Category.product_count == old_count + 1


def test_setter_negative(sample_product):
    sample_product.price = -100
    assert sample_product.price == 180000.0


def test_new_product_duplicate():
    old_product = Product("Samsung", "Старый", 100.0, 5)
    products_list = [old_product]
    product_data = {
        "name": "Samsung",
        "description": "Новый",
        "price": 150.0,
        "quantity": 3,
    }
    update_product = Product.new_product(product_data, products_list)

    assert update_product.quantity == 8
    assert update_product.price == 150


def test_summ_product():
    p1 = Product("Nokia", "Лучший", 100, 5)
    p2 = Product("Samsung", "Великолепный", 50, 10)
    assert p1 + p2 == 1000


def test_str_product():
    p1 = Product("Телефоны", "Лучшие", 100, 5)
    assert str(p1) == "Телефоны, 100 руб. Остаток: 5 шт."


def test_str_category():
    p1 = Product("Nokia", "Лучший", 100, 5)
    p2 = Product("Samsung", "Великолепный", 50, 10)
    category = Category("Смартфоны", "Описание", [p1, p2])
    assert str(category) == "Смартфоны, количество продуктов: 15 шт."


def test_add_product_error():
    s1 = Smartphone("Iphone", "Good", 10, 3, "High", "13", "128Gb", "Black")
    g1 = LawnGrass("Gazon", "Badgaz", 20, 5, "Russia", "14 days", "Green")
    with pytest.raises(TypeError):
        s1 + g1


def test_add_category_error():
    category = Category("Смартфоны", "Мобильные телефоны", [])
    with pytest.raises(TypeError):
        category.add_product(12)


def test_product_logging(capsys):
    _ = Product("Тест", "Описание", 1.0, 10)
    captured = capsys.readouterr()
    assert "Создан объект: Product('Тест', 'Описание', 1.0, 10)" in captured.out


def test_logging_smartphone(capsys):
    _ = Smartphone("Iphone", "Good", 10, 3, "High", "13", "128Gb", "Black")
    captured = capsys.readouterr()
    assert (
        "Создан объект: Smartphone('Iphone', 'Good', 10, 3, High, '13', 128Gb, 'Black')"
        in captured.out
    )


def test_base_product_abstract():
    with pytest.raises(TypeError):
        BaseProduct("Абстракт", "Тест", 1, 1)

def test_quantity_error():
    with pytest.raises(ValueError):
        Product("Что-то", "Тест", 1, 0)

def test_middle_price():
    p1 = Product("Товар 1", "Описание", 100.0, 5)
    p2 = Product("Товар 2", "Описание", 200.0, 10)
    category = Category("Электроника", "Устройства", [p1, p2])
    assert category.middle_price() == 150.0

def test_middle_price_empty_category():
    # Создаем категорию с пустым списком продуктов
    empty_category = Category("Пустая", "Нет товаров", [])
    assert empty_category.middle_price() == 0
