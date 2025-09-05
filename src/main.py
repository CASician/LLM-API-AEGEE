import json
from llm import ask_llm
from myaegee_api import get_events
from datetime import datetime

def format_date(date_str):
    """Convert ISO date to European format %d-%m-%y """
    if date_str == '??' or not date_str:
        return '??'
    try:
        if isinstance(date_str, str) and 'T' in date_str:
            dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            return dt.strftime("%d/%m/%Y")
        else:
            return str(date_str)
    except (ValueError, TypeError):
        return str(date_str)

functions = [
    {
        "type": "function",
        "function": {
            "name": "get_events",
            "description": "Obtain list of events from MyAEGEE with specific dates.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "Name of the city (optional)"},
                    "start_date": {"type": "string", "description": "Start date in format YYYY-MM-DD"},
                    "end_date": {"type": "string", "description": "End date in format YYYY-MM-DD"},
                },
                "required": [],
            },
        },
    }
]

def run():
    while True:
        query = input("\n Prompt: ")

        response = ask_llm(query, functions)

        tool_call = response.choices[0].message.tool_calls
        if tool_call:
            args = json.loads(tool_call[0].function.arguments)
            events = get_events(**args)

            if not events:
                print("No event found.")

            if events:
                formatted = "\n".join([
                    f"({format_date(e.get('starts', '??'))} → {format_date(e.get('ends', '??'))})"
                    f" - {e.get('name', 'No name')}"
                    f" - {e.get('locations', [{}])[0].get('name', 'Location not specified') if e.get('locations') else 'Location not specified'}"
                    for e in events
                ])
                print("Events found:\n", formatted)
        else:
            print(response.choices[0].message.content)

if __name__ == "__main__":
    run()
