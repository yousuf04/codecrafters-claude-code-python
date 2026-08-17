from tool_executor import execute_read, execute_write, execute_command

READ_TOOL_SPEC = {
  "type": "function",
  "function": {
    "name": "read",
    "description": "Read and return the contents of a file",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "The path to the file to read"
        }
      },
      "required": ["file_path"]
    }
  }
}

WRITE_TOOL_SPEC = {
  "type": "function",
  "function": {
    "name": "write",
    "description": "Write content to a file",
    "parameters": {
      "type": "object",
      "required": ["file_path", "content"],
      "properties": {
        "file_path": {
          "type": "string",
          "description": "The path of the file to write to"
        },
        "content": {
          "type": "string",
          "description": "The content to write to the file"
        }
      }
    }
  }
}

BASH_TOOL_SPEC = {
  "type": "function",
  "function": {
    "name": "bash",
    "description": "Execute a shell command",
    "parameters": {
      "type": "object",
      "required": ["command"],
      "properties": {
        "command": {
          "type": "string",
          "description": "The command to execute"
        }
      }
    }
  }
}


TOOL_MAPPER = {
    'read' : execute_read,
    'write' : execute_write,
    'bash' : execute_command
}