import argparse
import os
import sys
from openai import OpenAI

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from tool_definitions import READ_TOOL_SPEC, WRITE_TOOL_SPEC, BASH_TOOL_SPEC
from response_parser import parse_tools_response
from parse_skills import parse_skills_frontmatter, get_skill_body

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()
    prompt = args.p.strip()
    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    skill_system_prompt = f"You have access to the following skills:\n\n{parse_skills_frontmatter()}"

    if prompt.startswith("/") : 
        skill_name = prompt[1:].split(maxsplit=1)[0]
        skill_body = get_skill_body(skill_name)
        prompt=skill_body
        print(f"Skill {skill_name} invoked", file=sys.stderr)
    else :
        print("No skill invoked. Regular Prompt", file=sys.stderr)
    messages = [
        {"role": "system", "content":skill_system_prompt},
        {"role": "user", "content": prompt}
        ]
    limit = 100
    while limit > 0:
        chat = client.chat.completions.create(
            model="anthropic/claude-haiku-4.5",
            messages=messages,
            tools = [READ_TOOL_SPEC, WRITE_TOOL_SPEC, BASH_TOOL_SPEC]
        )
        if not chat.choices or len(chat.choices) == 0:
            raise RuntimeError("no choices in response")
        messages.append(chat.choices[0].message)
        print(chat.choices[0].message, file=sys.stderr)
        if not chat.choices[0].message.tool_calls:
            print(chat.choices[0].message.content)
            return
        else :
            messages.extend(parse_tools_response(chat.choices[0].message.tool_calls))
        print(messages, file=sys.stderr)
        limit -= 1


if __name__ == "__main__":
    main()
