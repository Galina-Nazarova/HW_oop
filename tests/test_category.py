from src.category import Category


def test_category_init(first_category):
    assert first_category.name == "Смартфоны"
    assert first_category.description == (
        "Смартфоны, как средство не только коммуникации, "
        "но и получения дополнительных функций для удобства жизни"
    )
    assert len(first_category.products) == 3
    assert first_category.products[0].name == "Samsung Galaxy S23 Ultra"


def test_category_count(first_category, second_category):
    assert Category.category_count == 2
    assert first_category.category_count == 2
    assert second_category.category_count == 2
