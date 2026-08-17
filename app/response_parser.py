from tool_definitions import TOOL_MAPPER
import json

def parse_response(response_message) : 
    if not response_message.tool_calls :
        return response_message.content
    else : 
        tool_name = response_message.tool_calls[0].function.name
        tool_args = json.loads(response_message.tool_calls[0].function.arguments)
        return TOOL_MAPPER[tool_name](**tool_args)
