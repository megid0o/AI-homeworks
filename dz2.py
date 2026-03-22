#шпора
# 1. Структуры данных
# list
nums = [10, 20, 30]
nums.append(40) # добавление в конец

# tuple
point = (10, 5) # неизменяемый

# dict
student = {"name": "Ali", "age": 16} # доступ по ключу
# freq.get(x, 0) # подсчет частоты

# set
unique = {1, 2, 3} # уникальность

# 2. Вложенные структуры
# список словарей
users = [
    {"id": 1, "name": "Ali", "city": "Almaty"},
    {"id": 2, "name": "Dana", "city": "Astana"}
]

# 3. ООП
# Инкапсуляция
class Bank:
    def __init__(self):
        self._balance = 0 # скрытие данных
    def deposit(self, amount):
        if amount > 0: self._balance += amount

# Наследование
class Model:
    def predict(self, x): raise NotImplementedError

# Полиморфизм
class SumModel(Model):
    def predict(self, x): return sum(x) # своя реализация

# Абстракция
class Preprocessor:
    def transform(self, text): raise NotImplementedError

# 4. Pipeline
class TextDataset:
    def __init__(self, texts): self.texts = texts # хранение

class Analyzer:
    def __init__(self):
        self.freq = {} # частота
        self.unique = set() # уникальные
    def fit(self, texts):
        for text in texts:
            for w in text.split():
                self.unique.add(w) # уникальность
                self.freq[w] = self.freq.get(w, 0) + 1 # подсчет