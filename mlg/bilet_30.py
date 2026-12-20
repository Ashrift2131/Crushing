# Билет 30. Прокат «Ключ-Кар»


class Car:
    title = "Автомобиль"
    deposit = 0
    daily_limit = 0
    extra_rate = 0

    def __init__(self, plate, mileage):
        self.plate = plate
        self._mileage = 0
        self.mileage = mileage

    @property
    def mileage(self):
        return self._mileage

    @mileage.setter
    def mileage(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0:
            raise ValueError("Пробег не может быть отрицательным")
        if value < self._mileage:
            raise ValueError("Пробег может только увеличиваться")
        self._mileage = value

    def contract(self, days):
        if days <= 0:
            raise ValueError("Срок аренды должен быть больше нуля")
        return (
            f"Договор: {self.title} {self.plate}, пробег {self.mileage} км, {days} дн., "
            f"депозит {self.deposit} руб., лимит {self.daily_limit} км/день "
            f"(до {self.daily_limit * days} км за срок)"
        )

    def drive(self, km_per_day, days):
        total = km_per_day * days
        self.mileage = self.mileage + total
        excess = max(0, km_per_day - self.daily_limit) * days
        return excess * self.extra_rate


class EconomyCar(Car):
    title = "Эконом"
    deposit = 5000
    daily_limit = 100
    extra_rate = 12


class ComfortCar(Car):
    title = "Комфорт"
    deposit = 15000
    daily_limit = 200
    extra_rate = 18


class PremiumCar(Car):
    title = "Премиум"
    deposit = 50000
    daily_limit = 300
    extra_rate = 30


def main():
    fleet = [
        EconomyCar("А123ВС 25", 45200),
        EconomyCar("В456ЕК 25", 78100),
        ComfortCar("Е789МН 25", 32400),
        ComfortCar("К321ОР 25", 56900),
        PremiumCar("М555ТУ 25", 12300),
        PremiumCar("Н888ХХ 25", 21700),
    ]

    print("Договоры на 3 дня:")
    for car in fleet:
        print(" ", car.contract(3))

    print("\nПробег 150 км в день и доплаты за превышение лимита:")
    for car in fleet:
        extra = car.drive(150, 3)
        print(
            f"  {car.title} {car.plate}: пробег {car.mileage} км, "
            f"доплата за превышение — {extra:.0f} руб."
        )

    print("\nПроверка ограничений:")
    try:
        fleet[0].mileage = -50
    except ValueError as e:
        print("Ошибка:", e)
    try:
        fleet[1].mileage = 70000
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
