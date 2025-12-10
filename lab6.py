import os
from functools import wraps
from datetime import datetime

class CustomFileNotFoundError(OSError):
    """
    Виняток, коли файл не знайдено
    """
    def __init__(self, filepath):
        self.filepath = filepath
        super().__init__(f"Файл не знайдено: {filepath}")

class FileCorruptedError(OSError):
    """
    Виняток, коли файл пошкоджено
    """
    def __init__(self, filepath, reason=""):
        self.filepath = filepath
        self.reason = reason
        message = f"Файл пошкоджено: {filepath}"
        if reason:
            message += f" ({reason})"
        super().__init__(message)

def logged(target_exception=OSError):
    """
    Параметризований декоратор для логування операцій
    
    Args:
        target_exception: Тип винятку для відстеження
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            file_name = "operations.log"
            
            try:
                log_text = f"{timestamp} - {func.__name__} - INFO - Виконання методу {func.__name__}\n"
                with open(file_name, "a", encoding="utf-8") as log_file:
                    log_file.write(log_text)
                
                result = func(*args, **kwargs)
                
                log_text = f"{timestamp} - {func.__name__} - INFO - Метод {func.__name__} виконано успішно\n"
                with open(file_name, "a", encoding="utf-8") as log_file:
                    log_file.write(log_text)
                
                
            except target_exception as e:
                log_text = f"{timestamp} - {func.__name__} - ERROR - Помилка {type(e).__name__}: {str(e)}\n"
                with open(file_name, "a", encoding="utf-8") as log_file:
                    log_file.write(log_text)
                raise
        
            return result
        return wrapper
    return decorator

class TextFileHandler:
    """
    Клас для роботи з текстовими файлами
    """
    
    def __init__(self, filepath):
        """
        Ініціалізація обробника файлу
        
        Args:
            filepath: Шлях до файлу
            
        Raises:
            CustomFileNotFoundError: Якщо файл не існує
            FileCorruptedError: Якщо це не файл
        """
        self.filepath = filepath

        if not os.path.exists(filepath):
            raise CustomFileNotFoundError(filepath)
        
        if not os.path.isfile(filepath):
            raise FileCorruptedError(filepath, "Це не файл, а папка")
    
    
    @logged()
    def read(self):
        """
        Читання вмісту файлу
        
        Returns:
            str: Вміст файлу
            
        Raises:
            FileCorruptedError: Якщо файл неможливо прочитати
        """
        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                content = file.read()
            return content
        except PermissionError:
            raise FileCorruptedError(self.filepath, "Немає прав на читання")
        except UnicodeDecodeError:
            raise FileCorruptedError(self.filepath, "Помилка декодування тексту")
        except OSError as e:
            raise FileCorruptedError(self.filepath, str(e))
    
    
    @logged()
    def write(self, content):
        """
        Запис у файл (перезаписування)
        
        Args:
            content: Текст для запису
            
        Raises:
            FileCorruptedError: Якщо запис неможливий
        """
        try:
            with open(self.filepath, 'w', encoding='utf-8') as file:
                file.write(content)
        except PermissionError:
            raise FileCorruptedError(self.filepath, "Немає прав на запис")
        except OSError as e:
            raise FileCorruptedError(self.filepath, str(e))
    
    
    @logged()
    def append(self, content):
        """
        Дописування у файл (зберігаючи попередній вміст)
        
        Args:
            content: Текст для дописування
            
        Raises:
            FileCorruptedError: Якщо запис неможливий
        """
        try:
            with open(self.filepath, 'a', encoding='utf-8') as file:
                file.write(content)
        except PermissionError:
            raise FileCorruptedError(self.filepath, "Немає прав на запис")
        except OSError as e:
            raise FileCorruptedError(self.filepath, str(e))

def main():
    print("Демонстрація роботи класу TextFileHandler\n")
    
    if os.path.exists("operations.log"):
        os.remove("operations.log")
    
    test_file = "test_file.txt"
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write("Початковий вміст файлу.\n")
    
    # Приклад 1: Успішна робота
    print("1. Робота з існуючим файлом:")
    try:
        handler = TextFileHandler(test_file)
        
        print("   Читання файлу...")
        content = handler.read()
        print(f"   Вміст: {content.strip()}")
        
        print("   Запис нового вмісту...")
        handler.write("Новий текст у файлі.\n")
        
        print("   Дописування тексту...")
        handler.append("Додатковий рядок.\n")
        
        print("   Читання оновленого файлу...")
        content = handler.read()
        print("   Оновлений вміст:")
        for line in content.split('\n'):
            if line:
                print(f"     {line}")
        
    except Exception as e:
        print(f"   Помилка: {e}")
    
    
    # Приклад 2: Файл не знайдено
    print("\n2. Спроба відкрити неіснуючий файл:")
    try:
        handler = TextFileHandler("nonexistent_file.txt")
    except CustomFileNotFoundError as e:
        print(f"   Перехоплено виняток: {e}")
    
    
    # Приклад 3: Перегляд логів
    print("\n3. Перегляд лог-файлу:")
    if os.path.exists("operations.log"):
        print("   Вміст operations.log:")
        print("   " + "-" * 50)
        with open("operations.log", 'r', encoding='utf-8') as log_file:
            for line in log_file:
                print("   " + line.rstrip())
        print("   " + "-" * 50)
    else:
        print("   Лог-файл не створено")
    
    
    # Очищення тестових файлів
    print("\n4. Очищення тестових файлів...")
    if os.path.exists(test_file):
        os.remove(test_file)
        print("   test_file.txt видалено")
    if os.path.exists("operations.log"):
        os.remove("operations.log")
        print("   operations.log видалено")
    
    print("\nДемонстрацію завершена")


if __name__ == "__main__":
    main()