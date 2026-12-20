# Билет 10. Зоопарк «Сафари-парк»


class Animal:
    kind = "Животное"
    food = ""
    coef = 0
    schedule = ""

    def __init__(self, name, weight):
        self.name = name
        self._weight = 0
        self.weight = weight

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Вес животного должен быть положительным")
        if value < self._weight:
            raise ValueError("Вес животного может только увеличиваться")
        self._weight = value

    @property
    def daily_norm(self):
        return self.weight * self.coef

    def menu(self):
        return (
            f"{self.name} ({self.kind}, {self.weight} кг): {self.food} — "
            f"{self.daily_norm:.0f} г в день, {self.schedule}"
        )


class Predator(Animal):
    kind = "хищник"
    food = "мясо"
    coef = 50
    schedule = "2 кормления в день"


class Herbivore(Animal):
    kind = "травоядное"
    food = "растения"
    coef = 30
    schedule = "4 кормления в день"


class Reptile(Animal):
    kind = "рептилия"
    food = "насекомые"
    coef = 10
    schedule = "1 кормление раз в 2 дня"


def main():
    animals = [
        Predator("Тигр", 200),
        Herbivore("Зебра", 300),
        Reptile("Питон", 12),
        Predator("Волк", 45),
        Herbivore("Слон", 4000),
        Reptile("Игуана", 3),
    ]

    animals[0].weight = 215

    print("Дневные меню:")
    for animal in animals:
        print(" ", animal.menu())

    print(f"\nОбщий вес животных: {sum(a.weight for a in animals):g} кг")

    print("\nПроверка ограничений:")
    try:
        animals[1].weight = 280
    except ValueError as e:
        print("Ошибка:", e)
    try:
        animals[1].weight = -50
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
