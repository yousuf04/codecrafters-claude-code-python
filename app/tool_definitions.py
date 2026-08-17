from tool_executor import execute_read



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


TOOL_MAPPER = {
    'read' : execute_read
}