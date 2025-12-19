import pytest
from main import Car, create_car


class TestCreateCar:
    """Класс для тестирования функции create_car"""

    @pytest.fixture
    def valid_car(self):
        return Car(
            brand="Toyota",
            model="Camry",
            year=2020,
            mileage=1200,
        )

    # Успешное создание
    def test_car_create_success(self, valid_car):
        result = create_car(valid_car)
        assert result["brand"] == "Toyota"
        assert result["model"] == "Camry"
        assert isinstance(result["id"], int)

    # Ошибка: год слишком маленький
    def test_car_create_fail_invalid_year_less(self):
        with pytest.raises(ValueError) as excinfo:
            my_car = Car(
                brand="Toyota",
                model="Camry",
                year=1200,
                mileage=1200
            )
            create_car(my_car)
        assert "Год не может быть меньше 1886" in str(excinfo.value)

    # Ошибка: год слишком большой
    def test_car_create_fail_invalid_year_more(self):
        with pytest.raises(ValueError) as excinfo:
            my_car = Car(
                brand="Toyota",
                model="Camry",
                year=2500,
                mileage=1200
            )
            create_car(my_car)
        assert "Год не может быть больше 2026" in str(excinfo.value)