import os
import subprocess

def execute_read(file_path) : 
    try :
        file = open(file_path, 'r', encoding='utf-8')
        return file.read()
    except FileNotFoundError :
        return "Error: The specified file could not be found."

def execute_write(file_path, content) :
    file = open(file_path, 'w', encoding='utf-8')
    length = file.write(content)
    return f"Sucessfully completed write operation to the file {file_path} with {length} characters."

def execute_command(command) : 
    try :
        output = subprocess.run(command, shell= True, capture_output=True, text= True, timeout= 10)
        return (
            "Command ran successfully"
            f"ExitCode: {output.returncode}"
            f"Stdout: {output.stdout}"
            f"Stderr: {output.stderr}"
        )
    except subprocess.TimeoutExpired:
        return f"Error: Comamnd Timeout out after 10 seconds."
    except Exception as e :
        return f"System Error executing command: {str(e)}" 