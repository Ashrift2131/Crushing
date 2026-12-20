# Билет 21. Магазин «СборкаPRO»


class Computer:
    title = "Сборка"
    purpose = ""
    power = 0
    warranty = 0

    def __init__(self, model, ram):
        self.model = model
        self.ram = ram

    @property
    def ram(self):
        return self._ram

    @ram.setter
    def ram(self, value):
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value <= 0
            or value % 2 != 0
        ):
            raise ValueError("Объём памяти должен быть положительным чётным числом")
        self._ram = value

    @property
    def psu_power(self):
        return self.power * 1.5

    def spec(self):
        return (
            f"{self.title} «{self.model}»: назначение — {self.purpose}, "
            f"потребление {self.power} Вт, блок питания {self.psu_power:.0f} Вт, "
            f"ОЗУ {self.ram} ГБ, гарантия {self.warranty} мес."
        )


class OfficePC(Computer):
    title = "Офисный ПК"
    purpose = "документы, почта"
    power = 300
    warranty = 24


class GamingPC(Computer):
    title = "Игровой ПК"
    purpose = "игры, стрим"
    power = 600
    warranty = 36


class Workstation(Computer):
    title = "Рабочая станция"
    purpose = "рендер, ML"
    power = 900
    warranty = 48


def main():
    builds = [
        OfficePC("Офис-1", 8),
        OfficePC("Офис-2", 16),
        GamingPC("Игровой Pro", 32),
        GamingPC("Игровой Ultra", 64),
        Workstation("Рендер-Мастер", 64),
        Workstation("ML-Станция", 128),
    ]

    print("Характеристики сборок:")
    for build in builds:
        print(" ", build.spec())

    print("\nПо мощности блока питания:")
    for build in sorted(builds, key=lambda b: b.psu_power):
        print(f"  {build.model} — {build.psu_power:.0f} Вт")

    best = max(builds, key=lambda b: b.warranty)
    print(f"\nМаксимальная гарантия: {best.model} — {best.warranty} мес.")

    print("\nПроверка ограничений:")
    for bad in [7, 0, -4, 16.5]:
        try:
            GamingPC("Тест", bad)
        except ValueError as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
