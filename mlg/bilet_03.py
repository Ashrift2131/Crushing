# Билет 3. Мастерская «Резонанс»


class Instrument:
    title = "Инструмент"

    def __init__(self, owner):
        self.owner = owner

    @property
    def owner(self):
        return self._owner

    @owner.setter
    def owner(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Имя владельца должно быть непустой строкой")
        self._owner = value.strip()

    def sound(self):
        raise NotImplementedError

    def tuning(self):
        raise NotImplementedError

    def interval(self):
        raise NotImplementedError

    def card(self):
        return (
            f"{self.title}: владелец — {self.owner}, звучание — {self.sound()}, "
            f"настройка — {self.tuning()} (каждые {self.interval()} дн.)"
        )


class Guitar(Instrument):
    title = "Гитара"

    def sound(self):
        return "щипок струн"

    def tuning(self):
        return "ежедневно"

    def interval(self):
        return 1


class Violin(Instrument):
    title = "Скрипка"

    def sound(self):
        return "смычок"

    def tuning(self):
        return "раз в неделю"

    def interval(self):
        return 7


class Drum(Instrument):
    title = "Барабан"

    def sound(self):
        return "удар мембраны"

    def tuning(self):
        return "раз в месяц"

    def interval(self):
        return 30


def main():
    tools = [Guitar("Игорь"), Violin("Анна"), Drum("Сергей")]

    print("Инструменты мастерской:")
    for tool in tools:
        print(" ", tool.card())

    print("\nПо интервалу настройки:")
    for tool in sorted(tools, key=lambda t: t.interval()):
        print(f"  {tool.title} — {tool.owner}: {tool.tuning()}")

    tools[0].owner = "Павел"
    print(f"\nПосле передачи: {tools[0].card()}")

    print("\nПроверка ограничений:")
    for bad in ["", "   ", 42]:
        try:
            tools[1].owner = bad
        except ValueError as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
