# Билет 12. Аптечная сеть «Фарм-Лайн»


class Medicine:
    form = "Лекарство"
    min_age = 0

    def __init__(self, name, substance):
        self.name = name
        self.substance = substance

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Название позиции должно быть непустой строкой")
        self._name = value.strip()

    def instruction(self):
        raise NotImplementedError

    def card(self):
        return (
            f"{self.name} ({self.form}), действующее вещество — {self.substance}: "
            f"{self.instruction()}; разрешено с {self.min_age} лет"
        )


class Tablets(Medicine):
    form = "Таблетки"
    min_age = 12

    def instruction(self):
        return "внутрь после еды, по 1 таблетке 2 раза в день"


class Syrup(Medicine):
    form = "Сироп"
    min_age = 3

    def instruction(self):
        return "внутрь по 5 мл 3 раза в день"


class Ointment(Medicine):
    form = "Мазь"
    min_age = 18

    def instruction(self):
        return "наружно, тонким слоем на поражённый участок 2 раза в день"


def main():
    kit = [
        Tablets("Анальгин", "метамизол натрия"),
        Syrup("Панадол", "парацетамол"),
        Ointment("Индовазин", "индометацин + троксерутин"),
        Tablets("Но-Шпа", "дротаверин"),
        Syrup("Амбробене", "амброксол"),
        Ointment("Тетрациклиновая мазь", "тетрациклин"),
    ]

    kit[1].name = "Панадол для детей"

    print("Аптечка:")
    for med in kit:
        print(" ", med.card())

    child_ok = [med for med in kit if med.min_age <= 10]
    print(f"\nРазрешено ребёнку 10 лет ({len(child_ok)}):")
    for med in child_ok:
        print(f"  {med.name} — с {med.min_age} лет")

    print("\nПроверка ограничений:")
    for bad in ["", "   ", 123]:
        try:
            kit[0].name = bad
        except ValueError as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
