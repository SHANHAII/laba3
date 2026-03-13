class FileHandler:
    def __init__(self, filename):
        self.filename = filename
    
    def write(self, text):
        with open(self.filename, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Файл {self.filename} перезаписан")
    
    def append(self, text):
        with open(self.filename, 'a', encoding='utf-8') as f:
            f.write(text + '\n')
        print(f"Текст добавлен в файл {self.filename}")
    
    def read(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"\nСодержимое файла {self.filename}:")
            print(content)
            return content
        except FileNotFoundError:
            print(f"Файл {self.filename} не найден")
            return None
    
    def delete(self):
        import os
        try:
            os.remove(self.filename)
            print(f"Файл {self.filename} удалён")
        except FileNotFoundError:
            print(f"Файл {self.filename} не найден")

filename = input("Введите имя файла: ")
file = FileHandler(filename)

while True:
    print("\n1. Записать (перезаписать файл)")
    print("2. Добавить текст")
    print("3. Прочитать файл")
    print("4. Удалить файл")
    print("5. Выход")
    choice = input("Выберите действие: ")
    
    if choice == "1":
        text = input("Введите текст для записи: ")
        file.write(text)
    
    elif choice == "2":
        text = input("Введите текст для добавления: ")
        file.append(text)
    
    elif choice == "3":
        file.read()
    
    elif choice == "4":
        file.delete()
    
    elif choice == "5":
        print("Выход из программы")
        break
    
    else:
        print("Неверный ввод. Попробуйте снова.")