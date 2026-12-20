# Билет 25. Сервис «Мотор-Док»


class Request:
    title = "Работа"
    hours = 0
    tools = ""
    hour_rate = 0

    def __init__(self, car, mileage):
        self.car = car
        self._mileage = 0
        self.mileage = mileage

    @property
    def mileage(self):
        return self._mileage

    @mileage.setter
    def mileage(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0:
            raise ValueError("Пробег не может быть отрицательным")
        if value < self._mileage:
            raise ValueError("Пробег может только увеличиваться")
        self._mileage = value

    @property
    def cost(self):
        return self.hours * self.hour_rate

    def work_order(self):
        return (
            f"{self.title} — {self.car}, пробег {self.mileage} км: норматив {self.hours} ч, "
            f"инструменты: {self.tools}, стоимость {self.cost:.0f} руб."
        )


class TireService(Request):
    title = "Шины (балансировка)"
    hours = 1
    tools = "балансировочный станок, домкрат"
    hour_rate = 1500


class EngineService(Request):
    title = "Двигатель (диагностика сканером)"
    hours = 1.5
    tools = "диагностический сканер"
    hour_rate = 2500


class ElectricService(Request):
    title = "Электрика (цепи)"
    hours = 2
    tools = "мультиметр, электропроводка"
    hour_rate = 2000


def main():
    queue = [
        TireService("Lada Vesta", 45200),
        EngineService("Toyota Camry", 128000),
        ElectricService("Kia Rio", 67300),
        TireService("Skoda Octavia", 89100),
        EngineService("Volkswagen Polo", 154500),
        ElectricService("Ford Focus", 112300),
    ]
    queue[0].mileage = 46100

    print("Наряд-заказы:")
    for request in queue:
        print(" ", request.work_order())

    print("\nПо нормативу времени:")
    for request in sorted(queue, key=lambda r: r.hours):
        print(f"  {request.title} ({request.car}) — {request.hours} ч")

    print(f"\nЗагрузка сервиса: {sum(r.hours for r in queue):g} ч")

    print("\nПроверка ограничений:")
    try:
        queue[0].mileage = -5
    except ValueError as e:
        print("Ошибка:", e)
    try:
        queue[1].mileage = 100000
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
