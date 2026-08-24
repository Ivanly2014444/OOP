import pytest
from .main import Product, Category

@pytest.fixture()
def sample_product():
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)

def test_product_init(sample_product):
    assert sample_product.name == "Samsung Galaxy S23 Ultra"
    assert sample_product.description == "256GB, Серый цвет, 200MP камера"
    assert sample_product.price == 180000.0
    assert sample_product.quantity == 5

@pytest.fixture()
def sample_category(sample_product):
    return Category("Телевизоры",
                     "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником",
                     [sample_product])

def test_category_init(sample_category):
    assert sample_category.name == "Телевизоры"
    assert sample_category.description == "Современный телевизор, который позволяет наслаждаться просмотром, станет вашим другом и помощником"
    assert len(sample_category.products) == 1
    assert Category.category_count == 1
    assert Category.product_count == 1

