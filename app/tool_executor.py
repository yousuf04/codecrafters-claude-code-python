import os

def execute_read(file_path) : 
    try :
        file = open(file_path, 'r', encoding='utf-8')
        return file.read()
    except FileNotFoundError :
        return "Error: The specified file could not be found."

def execute_write(file_path, content) :
    file = open(file_path, 'w', encoding='utf-8')
    length = file.write(content)
    return "Sucessfully completed write operation to the file "+file_path+" with "+length+" characters."