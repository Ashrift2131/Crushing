# Билет 16. Клиника «Дента-Люкс»


class Service:
    title = "Услуга"
    duration = 0
    materials = "не требуются"
    base_price = 0

    def __init__(self, patient):
        self.patient = patient
        self._permanent = False

    @property
    def permanent(self):
        return self._permanent

    def make_permanent(self):
        if self._permanent:
            raise ValueError(f"Пациент {self.patient} уже постоянный")
        self._permanent = True

    @property
    def price(self):
        if self._permanent:
            return round(self.base_price * 0.9, 2)
        return self.base_price

    def slot(self):
        status = "постоянный пациент, скидка 10%" if self._permanent else "обычный пациент"
        return (
            f"{self.title} — {self.patient}: {self.duration} мин, материалы: {self.materials}, "
            f"стоимость {self.price:.2f} руб. ({status})"
        )


class Inspection(Service):
    title = "Осмотр"
    duration = 20
    materials = "не требуются"
    base_price = 500


class Cleaning(Service):
    title = "Чистка"
    duration = 45
    materials = "полировочная паста, щётки"
    base_price = 3500


class RootCanal(Service):
    title = "Лечение канала"
    duration = 90
    materials = "анестетик, гуттаперча, пломбировочный материал"
    base_price = 6500


def main():
    day = [
        Inspection("Иванов"),
        Cleaning("Петрова"),
        RootCanal("Сидоров"),
        Inspection("Кузнецова"),
        Cleaning("Смирнов"),
    ]
    day[0].make_permanent()
    day[1].make_permanent()
    day[3].make_permanent()

    print("Расписание дня:")
    current = 9 * 60
    for service in day:
        start = current
        current += service.duration
        print(
            f"  {start // 60:02d}:{start % 60:02d}–{current // 60:02d}:{current % 60:02d}"
            f" | {service.slot()}"
        )

    print(f"\nСуммарная длительность приёма: {sum(s.duration for s in day)} мин")
    expensive = max(day, key=lambda s: s.price)
    print(
        f"Самая дорогая услуга: {expensive.title} ({expensive.patient}) — "
        f"{expensive.price:.2f} руб."
    )

    print("\nПроверка ограничений:")
    try:
        day[0].make_permanent()
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
