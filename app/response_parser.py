from tool_definitions import TOOL_MAPPER
import json

def parse_tools_response(tool_calls) : 
    messages = []
    for tool in tool_calls:
        tool_name = tool.function.name
        tool_args = json.loads(tool.function.arguments)
        content = TOOL_MAPPER[tool_name](**tool_args)
        messages.append({'role': 'tool', 'tool_call_id' : tool.id, 'content' : str(content)})
    return messages
        
