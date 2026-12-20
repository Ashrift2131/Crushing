# Билет 18. Студия «Кадр»


class Shoot:
    title = "Съёмка"
    frames = 0
    processing = ""
    hour_rate = 0

    def __init__(self, client, hours):
        self.client = client
        self.hours = hours

    @property
    def hours(self):
        return self._hours

    @hours.setter
    def hours(self, value):
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            or value > 8
        ):
            raise ValueError("Длительность съёмки должна быть целым числом от 1 до 8 часов")
        self._hours = value

    @property
    def cost(self):
        return self.hours * self.hour_rate

    def brief(self):
        return (
            f"Бриф: клиент {self.client}, {self.title.lower()} съёмка — {self.hours} ч, "
            f"{self.frames} кадров, обработка: {self.processing}, стоимость {self.cost} руб."
        )


class PortraitShoot(Shoot):
    title = "Портретная"
    frames = 20
    processing = "ретушь вручную"
    hour_rate = 2500


class ProductShoot(Shoot):
    title = "Предметная"
    frames = 100
    processing = "пакетная"
    hour_rate = 3000


class ReportageShoot(Shoot):
    title = "Репортажная"
    frames = 400
    processing = "только цветокоррекция"
    hour_rate = 4000


def main():
    shoots = [
        PortraitShoot("Анна", 2),
        PortraitShoot("Игорь", 1),
        ProductShoot("ООО «Вектор»", 3),
        ReportageShoot("Журнал «Город»", 4),
        ProductShoot("Кафе «Утро»", 2),
    ]

    print("Брифы съёмок:")
    for shoot in shoots:
        print(" ", shoot.brief())

    expensive = max(shoots, key=lambda s: s.cost)
    print(
        f"\nМаксимальная стоимость: {expensive.title} съёмка, {expensive.client} — "
        f"{expensive.cost} руб."
    )

    print("\nПо числу кадров:")
    for shoot in sorted(shoots, key=lambda s: s.frames):
        print(f"  {shoot.client} — {shoot.frames} кадров, {shoot.title.lower()} съёмка")

    print("\nПроверка ограничений:")
    try:
        PortraitShoot("Тест", 9)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
