# iot-11-2025-homework
my second repo for iot homework 

Laboratory work №6
Develop a class to work with a file. Class must contain basic methods, such as:  reading and writing into a file, also the ability to write up into the file (without removing previous file text). Path and name of a file is need to be transfered via class constructor. When creating an instance of a class, you need to check if the file exists.If there is no such file - generate an appropriate exception. When reading or writing to a file, if the file is corrupted or writing is impossible - generate an appropriate exception. As exceptions, you need to create your own exceptions. Additionally, develop a decorator for logging write, read, and file creation operations. Parameterized decorator logged, which accepts an exception and a mode as arguments. The mode can be "console" or "file". When an exception occurs in the decorated method, it is logged using the logging module. In console mode, logging occurs to the console, and in file mode, logging is written to a file.
Custom exceptions to clearly distinguish file-related problems:
File Not Found (FileNotFound).
File Corrupted (problems with accessing or reading the file itself) (FileCorrupted).

File type for event logging - tex

Variant: 12

Read/write file type: text

