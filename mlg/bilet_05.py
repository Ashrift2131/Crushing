# Билет 5. Оранжерея «Флора»


class Plant:
    def __init__(self, latin, russian, portion, interval):
        self.latin = latin
        self.russian = russian
        self.portion = portion
        self.interval = interval

    @property
    def interval(self):
        return self._interval

    @interval.setter
    def interval(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value < 1 or value > 30:
            raise ValueError("Интервал полива должен быть от 1 до 30 дней")
        self._interval = value

    def monthly_water(self):
        return round(self.portion * 30 / self.interval, 1)

    def summary(self):
        return (
            f"{self.russian} ({self.latin}): {self.portion} мл каждые {self.interval} дн., "
            f"за месяц — {self.monthly_water():.1f} мл"
        )


class Succulent(Plant):
    def __init__(self):
        super().__init__("Echeveria elegans", "Суккулент эхеверия", 50, 7)


class Fern(Plant):
    def __init__(self):
        super().__init__("Nephrolepis exaltata", "Папоротник нефролепис", 200, 2)


class Orchid(Plant):
    def __init__(self):
        super().__init__("Phalaenopsis", "Орхидея фаленопсис", 150, 3)


def main():
    plants = [Succulent(), Fern(), Orchid()]

    print("Сводка по растениям:")
    for plant in plants:
        print(" ", plant.summary())

    print("\nПо расходу воды за месяц:")
    for plant in sorted(plants, key=lambda p: p.monthly_water()):
        print(f"  {plant.russian} — {plant.monthly_water():.1f} мл")

    print(f"\nОбщий расход воды за месяц: {sum(p.monthly_water() for p in plants):.1f} мл")

    print("\nПроверка ограничений:")
    try:
        plants[0].interval = 0
    except ValueError as e:
        print("Ошибка:", e)
    try:
        plants[1].interval = 31
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
