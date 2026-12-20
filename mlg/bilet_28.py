# Билет 28. Центр «Скилл-Ап»


class Lesson:
    format_name = "Занятие"
    limit = None

    def __init__(self, topic, duration, price):
        self.topic = topic
        self.duration = duration
        self.price = price
        self._participants = []

    @property
    def participants(self):
        return list(self._participants)

    @property
    def free_places(self):
        if self.limit is None:
            return None
        return self.limit - len(self._participants)

    @property
    def fill(self):
        if self.limit is None:
            return 0
        return len(self._participants) / self.limit * 100

    def enroll(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Имя участника должно быть непустой строкой")
        if self.limit is not None and len(self._participants) >= self.limit:
            raise ValueError(
                f"«{self.topic}»: свободных мест нет (лимит {self.limit} участников)"
            )
        self._participants.append(name.strip())

    def summary(self):
        if self.limit is None:
            places = "без лимита"
        else:
            places = f"мест всего {self.limit}, свободно {self.free_places}"
        return (
            f"{self.format_name} «{self.topic}»: {self.duration}, "
            f"стоимость {self.price} руб., {places}, "
            f"записано {len(self._participants)}"
        )


class Webinar(Lesson):
    format_name = "Вебинар"
    limit = 500


class OfflineGroup(Lesson):
    format_name = "Очная группа"
    limit = 12


class CourseRecording(Lesson):
    format_name = "Запись курса"
    limit = None


def main():
    lessons = [
        Webinar("Python для начинающих", "3 часа", 1500),
        OfflineGroup("Практикум по ООП", "5 занятий", 12000),
        CourseRecording("Веб-разработка с нуля", "доступ на 6 месяцев", 4990),
    ]
    batches = [
        ["Анна", "Борис", "Виктория"],
        ["Глеб", "Дина", "Егор"],
        ["Жанна", "Захар", "Ирина"],
    ]

    print("Запись на занятия:")
    for lesson, names in zip(lessons, batches):
        for name in names:
            lesson.enroll(name)
        print(" ", lesson.summary())
        print("   записаны:", ", ".join(lesson.participants))

    for name in [
        "Кирилл",
        "Лариса",
        "Максим",
        "Нина",
        "Олег",
        "Полина",
        "Роман",
        "Света",
        "Тимур",
    ]:
        lessons[1].enroll(name)
    print("\nОчная группа после набора:", lessons[1].summary())

    print("\nПо заполненности:")
    for lesson in sorted(lessons, key=lambda l: l.fill):
        print(
            f"  {lesson.format_name} «{lesson.topic}» — {lesson.fill:.1f}% "
            f"({len(lesson.participants)} чел.)"
        )

    print("\nПроверка ограничений:")
    try:
        lessons[1].enroll("Лишний участник")
    except ValueError as e:
        print("Ошибка:", e)
    try:
        lessons[0].enroll(42)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
