# Билет 20. Клуб «Игровед»

import re
from datetime import datetime


class Match:
    title = "Партия"

    def __init__(self, player1, player2, date):
        self.player1 = player1
        self.player2 = player2
        self.date = date

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if not isinstance(value, str) or not re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", value):
            raise ValueError("Дата партии должна быть в формате ДД.ММ.ГГГГ")
        try:
            datetime.strptime(value, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Дата партии не существует")
        self._date = value

    @property
    def points(self):
        raise NotImplementedError

    def result_text(self):
        raise NotImplementedError

    @property
    def total(self):
        return sum(self.points)

    @property
    def diff(self):
        return abs(self.points[0] - self.points[1])

    def result_line(self):
        first, second = self.points
        return (
            f"{self.date} | {self.title}: {self.player1} — {self.player2} | "
            f"{self.result_text()} | очки {first:g} + {second:g} = {self.total:g}"
        )


class ChessMatch(Match):
    title = "Шахматы"
    scores = {"1:0": (1, 0), "0.5:0.5": (0.5, 0.5), "0:1": (0, 1)}

    def __init__(self, player1, player2, date, result):
        super().__init__(player1, player2, date)
        if result not in self.scores:
            raise ValueError("Результат шахматной партии: 1:0, 0.5:0.5 или 0:1")
        self.result = result

    @property
    def points(self):
        return self.scores[self.result]

    def result_text(self):
        if self.result == "0.5:0.5":
            return "ничья 0.5:0.5"
        winner = "первого" if self.result == "1:0" else "второго"
        return f"победа {winner} игрока ({self.result})"


class GoMatch(Match):
    title = "Го"

    def __init__(self, player1, player2, date, territory1, territory2):
        super().__init__(player1, player2, date)
        self.territory1 = territory1
        self.territory2 = territory2

    @property
    def points(self):
        return (self.territory1, self.territory2)

    def result_text(self):
        return f"территория {self.territory1}:{self.territory2}"


class BackgammonMatch(Match):
    title = "Нарды"

    def __init__(self, player1, player2, date, checkers1, checkers2):
        super().__init__(player1, player2, date)
        self.checkers1 = checkers1
        self.checkers2 = checkers2

    @property
    def points(self):
        return (self.checkers1, self.checkers2)

    def result_text(self):
        return f"соотношение шашек {self.checkers1}:{self.checkers2}"


def main():
    matches = [
        ChessMatch("Иванов", "Петров", "12.12.2026", "1:0"),
        ChessMatch("Сидоров", "Кузнецов", "13.12.2026", "0.5:0.5"),
        GoMatch("Смирнов", "Волков", "14.12.2026", 34, 28),
        BackgammonMatch("Морозов", "Соколов", "15.12.2026", 15, 9),
        GoMatch("Павлов", "Орлов", "16.12.2026", 41, 40),
    ]

    print("Результаты партий:")
    for match in matches:
        print(" ", match.result_line())

    print("\nПо сумме очков:")
    for match in sorted(matches, key=lambda m: m.total):
        print(
            f"  {match.date} {match.title}: {match.player1} — {match.player2}, "
            f"сумма {match.total:g}"
        )

    best = max(matches, key=lambda m: m.diff)
    print(
        f"\nМаксимальная разница счёта: {best.title}, {best.player1} — {best.player2}, "
        f"{best.result_text()} (разница {best.diff:g})"
    )

    print("\nПроверка ограничений:")
    for bad in ["2026-12-12", "1.12.2026", "32.13.2026"]:
        try:
            ChessMatch("А", "Б", bad, "1:0")
        except ValueError as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
