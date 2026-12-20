# Билет 14. Сервис «Быстрая ложка»


class Courier:
    title = "Курьер"

    def __init__(self, name, zone, max_weight, speed, max_distance):
        self.name = name
        self.zone = zone
        self.max_weight = max_weight
        self.speed = speed
        self.max_distance = max_distance

    @property
    def zone(self):
        return self._zone

    @zone.setter
    def zone(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Зона курьера должна быть непустой строкой")
        self._zone = value.strip()

    def delivery_time(self, weight, distance):
        if weight > self.max_weight:
            raise ValueError(
                f"{self.title} {self.name}: заказ {weight} кг превышает лимит {self.max_weight} кг"
            )
        if self.max_distance is not None and distance > self.max_distance:
            raise ValueError(
                f"{self.title} {self.name}: расстояние {distance} км превышает радиус {self.max_distance} км"
            )
        return distance / self.speed


class Walker(Courier):
    title = "Пеший курьер"

    def __init__(self, name, zone):
        super().__init__(name, zone, 5, 5, 2)


class Cyclist(Courier):
    title = "Велосипедист"

    def __init__(self, name, zone):
        super().__init__(name, zone, 10, 15, 5)


class Driver(Courier):
    title = "Водитель"

    def __init__(self, name, zone):
        super().__init__(name, zone, 100, 60, None)


def main():
    couriers = [
        Walker("Пётр", "Центр"),
        Cyclist("Олег", "Центральный и Северный районы"),
        Driver("Сергей", "Весь город"),
    ]

    def deliver(weight, distance):
        print(f"\nЗаказ: {weight} кг, {distance} км")
        for courier in couriers:
            try:
                hours = courier.delivery_time(weight, distance)
                print(
                    f"  {courier.title} {courier.name} (зона: {courier.zone}): "
                    f"{hours:.2f} ч ({round(hours * 60)} мин)"
                )
            except ValueError as e:
                print("  Отказ —", e)

    deliver(7, 4)
    deliver(120, 4)

    print("\nПроверка ограничений:")
    try:
        couriers[0].zone = 123
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
