from src.category import Category


def test_product_init(product):
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.description == "256GB, Серый цвет, 200MP камера"
    assert product.price == 180000.0
    assert product.quantity == 5


def test_product_count(first_category, second_category):
    assert Category.product_count == 4
    assert first_category.product_count == 4
    assert second_category.product_count == 4
