# Билет 11. Клуб «Заряд»


class Player:
    role = "Игрок"

    def __init__(self, name, number):
        self.name = name
        self.number = number

    @property
    def number(self):
        return self._number

    @number.setter
    def number(self, value):
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            or value > 99
        ):
            raise ValueError("Игровой номер должен быть целым числом от 1 до 99")
        self._number = value

    @property
    def rating(self):
        raise NotImplementedError

    def stats(self):
        raise NotImplementedError

    def profile(self):
        return (
            f"№{self.number:02d} {self.name} ({self.role}): {self.stats()}, "
            f"рейтинг {self.rating:g}"
        )


class Goalkeeper(Player):
    role = "вратарь"

    def __init__(self, name, number, saves):
        super().__init__(name, number)
        self.saves = saves

    @property
    def rating(self):
        return self.saves * 0.5

    def stats(self):
        return f"сейвы: {self.saves}"


class Defender(Player):
    role = "защитник"

    def __init__(self, name, number, tackles):
        super().__init__(name, number)
        self.tackles = tackles

    @property
    def rating(self):
        return self.tackles * 0.5

    def stats(self):
        return f"отборы мяча: {self.tackles}"


class Forward(Player):
    role = "нападающий"

    def __init__(self, name, number, goals, assists):
        super().__init__(name, number)
        self.goals = goals
        self.assists = assists

    @property
    def rating(self):
        return self.goals * 2 + self.assists

    def stats(self):
        return f"голы: {self.goals}, передачи: {self.assists}"


def main():
    squad = [
        Goalkeeper("Игорь Соколов", 1, 14),
        Defender("Павел Дёмин", 4, 18),
        Forward("Артём Волков", 9, 5, 3),
        Goalkeeper("Максим Орлов", 12, 9),
        Defender("Илья Крылов", 5, 12),
        Forward("Денис Смирнов", 17, 3, 5),
    ]

    print("Профили игроков:")
    for player in squad:
        print(" ", player.profile())

    mvp = max(squad, key=lambda p: p.rating)
    print(f"\nПриз MVP: {mvp.name} (№{mvp.number}) — рейтинг {mvp.rating:g}")

    print("\nСостав по рейтингу:")
    for player in sorted(squad, key=lambda p: p.rating, reverse=True):
        print(f"  {player.name} — {player.rating:g}")

    print("\nПроверка ограничений:")
    try:
        Forward("Новичок", 100, 1, 0)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
