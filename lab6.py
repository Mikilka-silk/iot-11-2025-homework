import os
from functools import wraps
from datetime import datetime

class CustomFileNotFoundError(OSError):
    """
    Exception, when file is not found
    """
    def __init__(self, filepath, message=None):
        self.filepath = filepath
        base_msg = f"File not found: {filepath}"
        if message:
            base_msg += f" ({message})"
        super().__init__(base_msg)

class FileCorruptedError(OSError):
    """
    Exception, when file is corrupted
    """
    def __init__(self, filepath, reason=""):
        self.filepath = filepath
        self.reason = reason
        message = f"File corrupted: {filepath}"
        if reason:
            message += f" ({reason})"
        super().__init__(message)

def logged(target_exception=OSError):
    """
    Decorator for logging operations
    
    Args:
        target_exception: exception type for searching
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            file_name = "operations.log"
            
            with open(file_name, "a", encoding="utf-8") as log_file:
                log_file.write(f"{timestamp} - {func.__name__} - INFO - Method started {func.__name__}\n")
            
            try:
                result = func(*args, **kwargs)
                log_file.write(f"{timestamp} - {func.__name__} - INFO - Method {func.__name__} is done successfully\n")
            except target_exception as e:
                log_file.write(f"{timestamp} - {func.__name__} - ERROR - error {type(e).__name__}: {str(e)}\n")
                raise
            return result
        return wrapper
    return decorator


class TextFileHandler:
    """
    Class to work with files
    """
    
    def __init__(self, filepath):
        """
        Initilize file operator
        
        Args:
            filepath: Path to file
            
        Raises:
            CustomFileNotFoundError: if file does not exist
            FileCorruptedError: if not a file
        """
        self.filepath = filepath

        if not os.path.exists(filepath):
            raise CustomFileNotFoundError(filepath, "no path to this file")
        
        if not os.path.isfile(filepath):
            raise FileCorruptedError(filepath, "Found a folder, not a file")
    
    
    @logged()
    def read(self):
        """
        Reading file's content
        
        Returns:
            str: File content
            
        Raises:
            FileCorruptedError: if file can not be read
        """
        try:
            with open(self.filepath, 'r', encoding='utf-8') as file:
                content = file.read()
            return content
        except PermissionError:
            raise FileCorruptedError(self.filepath, "No right to read the file")
        except UnicodeDecodeError as e:
            raise FileCorruptedError(self.filepath, str(e))
        except OSError as e:
            raise FileCorruptedError(self.filepath, str(e))

    
    
    @logged()
    def write(self, content):
        """
        Writing into a file (overwriting)
        
        Args:
            content: text to write
            
        Raises:
            FileCorruptedError: if writing isnt possible
        """
        try:
            with open(self.filepath, 'w', encoding='utf-8') as file:
                file.write(content)
        except PermissionError:
            raise FileCorruptedError(self.filepath, "No rights to wirte")
        except OSError as e:
            raise FileCorruptedError(self.filepath, str(e))
    
    
    @logged()
    def append(self, content):
        """
        Appending into a file (saving the previous content)
        
        Args:
            content: text to append
            
        Raises:
            FileCorruptedError: If appending is not possible
        """
        try:
            with open(self.filepath, 'a', encoding='utf-8') as file:
                file.write(content)
        except PermissionError:
            raise FileCorruptedError(self.filepath, "No rights to append")
        except OSError as e:
            raise FileCorruptedError(self.filepath, str(e))

def main():
    print("TextFileHandler class demonstration\n")
    
    if os.path.exists("operations.log"):
        os.remove("operations.log")
    
    test_file = "test_file.txt"
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write("First file content.\n")
    
    # 1: Aprroved work with file
    print("1. Work with alr exiting file:")
    try:
        handler = TextFileHandler(test_file)
        
        print("   Reading file...")
        content = handler.read()
        print(f"   Content: {content.strip()}")
        
        print("   Writing new content...")
        handler.write("New content in file.\n")
        
        print("   Text appending...")
        handler.append("new line.\n")
        
        print("   Reading existing file...")
        content = handler.read()
        print("   Updated content:")
        for line in content.split('\n'):
            if line:
                print(f"     {line}")
        
    except Exception as e:
        print(f"   Error: {e}")
    
    
    # 2: File is not found
    print("\n2. Trying to open alr existing file:")
    try:
        handler = TextFileHandler("nonexistent_file.txt")
    except CustomFileNotFoundError as e:
        print(f"   Got an exception: {e}")
    
    
    # 3: Loggs review
    print("\n3. Log-file review:")
    if os.path.exists("operations.log"):
        print("  operations.log content:")
        print("   " + "-" * 50)
        with open("operations.log", 'r', encoding='utf-8') as log_file:
            for line in log_file:
                print("   " + line.rstrip())
        print("   " + "-" * 50)
    else:
        print("   Log-file was not created")
    
    
    # deleting existing files
    print("\n4. Deleting existing files...")
    if os.path.exists(test_file):
        os.remove(test_file)
        print("   test_file.txt deleted")
    if os.path.exists("operations.log"):
        os.remove("operations.log")
        print("   operations.log deleted")
    
    print("\nDemonstation is done")


if __name__ == "__main__":
    main()