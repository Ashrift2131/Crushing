# Билет 15. Бюро «Прогулка»


class Tour:
    title = "Тур"
    group_limit = 0

    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price
        self._evening_markup = 0

    @property
    def evening_markup(self):
        return self._evening_markup

    @evening_markup.setter
    def evening_markup(self, value):
        if (
            not isinstance(value, (int, float))
            or isinstance(value, bool)
            or value < 0
            or value > 30
        ):
            raise ValueError("Вечерняя наценка должна быть в пределах 0–30 %")
        self._evening_markup = value

    @property
    def price(self):
        return round(self.base_price * (1 + self.evening_markup / 100), 2)

    def voucher(self):
        return (
            f"Ваучер: {self.name} ({self.title}), группа до {self.group_limit} чел., "
            f"цена {self.price:.2f} руб. (наценка {self.evening_markup}%)"
        )


class WalkingTour(Tour):
    title = "Пешая экскурсия"
    group_limit = 10


class BusTour(Tour):
    title = "Автобусная экскурсия"
    group_limit = 40


class BoatTour(Tour):
    title = "Лодочная экскурсия"
    group_limit = 15


def main():
    tours = [
        WalkingTour("Старый город", 800),
        BusTour("Золотое кольцо", 2500),
        BoatTour("Морская прогулка", 1500),
        WalkingTour("Ночные огни", 1000),
        BusTour("Загородные усадьбы", 3200),
        BoatTour("Закат на заливе", 1800),
    ]
    tours[0].evening_markup = 10
    tours[1].evening_markup = 20
    tours[2].evening_markup = 15
    tours[3].evening_markup = 30
    tours[4].evening_markup = 25

    print("Туры бюро «Прогулка»:")
    for tour in tours:
        print(" ", tour.voucher())

    print("\nПо размеру группы:")
    for tour in sorted(tours, key=lambda t: t.group_limit):
        print(f"  {tour.name} — до {tour.group_limit} чел., {tour.price:.2f} руб.")

    cheapest = min(tours, key=lambda t: t.price)
    print(f"\nСамый дешёвый тур: {cheapest.name} — {cheapest.price:.2f} руб.")

    print("\nПроверка ограничений:")
    try:
        tours[0].evening_markup = 35
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
