# Билет 6. Текстовая RPG


class Item:
    title = "Предмет"
    wear = 5
    effect = ""

    def __init__(self, name, weight, durability):
        self.name = name
        self.weight = weight
        self.durability = durability
        self._broken = False

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Вес должен быть положительным числом")
        self._weight = value

    @property
    def durability(self):
        return self._durability

    @durability.setter
    def durability(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0 or value > 100:
            raise ValueError("Прочность должна быть числом от 1 до 100 %")
        self._durability = value

    @property
    def broken(self):
        return self._broken

    def use(self):
        if self._broken:
            return f"{self.name}: сломана, применить нельзя"
        self._durability = max(0, self._durability - self.wear)
        if self._durability == 0:
            self._broken = True
        result = f"{self.name}: {self.effect}, прочность {self.durability}%"
        if self._broken:
            result += " — предмет сломался!"
        return result

    def summary(self):
        state = "сломана" if self._broken else "в строю"
        return (
            f"{self.name} ({self.title}): вес {self.weight} кг, прочность {self.durability}%, "
            f"износ {100 - self.durability}%, {state}"
        )


class Sword(Item):
    title = "Меч"
    wear = 5
    effect = "добавляет 7 к атаке"


class Shield(Item):
    title = "Щит"
    wear = 10
    effect = "поглощает 12 урона"


def main():
    items = [
        Sword("Клинок", 3.5, 12),
        Shield("Бастион", 5.0, 25),
        Sword("Зубр", 4.2, 100),
        Shield("Оберег", 2.8, 30),
        Sword("Рапира", 1.6, 40),
    ]

    for battle in range(1, 4):
        print(f"Бой {battle}:")
        for item in items:
            print(" ", item.use())

    print("\nИнвентарь после трёх боёв:")
    for item in items:
        print(" ", item.summary())

    broken = [item for item in items if item.broken]
    names = ", ".join(item.name for item in broken) if broken else "нет"
    print(f"\nСломавшиеся предметы: {names}")

    print("\nПроверка ограничений:")
    try:
        Sword("Хрупкий", 0, 50)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
