# Билет 29. Клуб «Фраг»


class Tournament:
    title = "Турнир"
    slots = 0
    shares = ()

    def __init__(self, name, prize_fund):
        if (
            not isinstance(prize_fund, (int, float))
            or isinstance(prize_fund, bool)
            or prize_fund < 0
        ):
            raise ValueError("Призовой фонд не может быть отрицательным")
        self.name = name
        self._prize_fund = prize_fund

    @property
    def prize_fund(self):
        return self._prize_fund

    def add_sponsor(self, amount):
        if (
            not isinstance(amount, (int, float))
            or isinstance(amount, bool)
            or amount <= 0
        ):
            raise ValueError("Спонсорская сумма должна быть положительной")
        self._prize_fund += amount

    def announcement(self):
        parts = ", ".join(
            f"{int(share * 100)}% — {self.prize_fund * share:.0f} руб."
            for share in self.shares
        )
        return (
            f"{self.title} «{self.name}»: слотов — {self.slots}, "
            f"призовой фонд {self.prize_fund:.0f} руб.; распределение: {parts}"
        )


class DuelTournament(Tournament):
    title = "Дуэльный турнир"
    slots = 32
    shares = (1.0,)


class TeamTournament(Tournament):
    title = "Командный турнир 5×5"
    slots = 16
    shares = (0.5, 0.3, 0.2)


class BattleRoyale(Tournament):
    title = "Королевская битва"
    slots = 100
    shares = (0.4, 0.25, 0.15)


def main():
    season = [
        DuelTournament("Осенний кубок", 50000),
        TeamTournament("Лига 5×5", 100000),
        BattleRoyale("Фраг-фест", 150000),
        DuelTournament("Зимний кубок", 80000),
        TeamTournament("Кубок города", 120000),
    ]
    season[0].add_sponsor(10000)
    season[1].add_sponsor(20000)
    season[2].add_sponsor(30000)

    print("Анонсы турниров сезона:")
    for tournament in season:
        print(" ", tournament.announcement())

    print("\nПо числу слотов:")
    for tournament in sorted(season, key=lambda t: t.slots):
        print(f"  {tournament.name} — {tournament.slots} слотов")

    print(
        f"\nСуммарный призовой фонд сезона: "
        f"{sum(t.prize_fund for t in season):.0f} руб."
    )

    print("\nПроверка ограничений:")
    try:
        DuelTournament("Отрицательный", -1000)
    except ValueError as e:
        print("Ошибка:", e)
    try:
        season[0].add_sponsor(-500)
    except ValueError as e:
        print("Ошибка:", e)
    try:
        season[0].prize_fund = 10
    except AttributeError:
        print("Призовой фонд нельзя изменить напрямую — только через спонсора")


if __name__ == "__main__":
    main()
