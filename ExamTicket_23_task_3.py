class Note:
    def __init__(self, text):
        self.text = text

    def preview(self):
        return self.text[:10]

# Створення об'єкта з новим текстом
my_note = Note("Сьогодні чудовий день для навчання!")
result = my_note.preview()

print("Повний текст:", my_note.text)
print("Результат preview():", result)
