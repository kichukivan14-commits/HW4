# Базовий клас
class Tvarina:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sound(self):
        print("Ця тварина видає звук.")

    def info(self):
        print(f"Ім'я: {self.name}, Вік: {self.age} років")

# Підклас Собака
class Sobaka(Tvarina):
    def sound(self):
        print("Гав-гав!")

# Підклас Кіт
class Kit(Tvarina):
    def sound(self):
        print("Мяу!")

# --- Приклад використання ---
sobaka = Sobaka("Бім", 3)
kit = Kit("Мурчик", 2)

sobaka.info()
sobaka.sound()

kit.info()
kit.sound()
