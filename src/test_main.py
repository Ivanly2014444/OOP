import pytest

from .main import Category, Product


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
