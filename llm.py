from ollama import chat
from typing import Optional
from pydantic import BaseModel

class Country(BaseModel):
    order_id: Optional[str] = None
    email_id: Optional[str] = None

def model_output(text: str, memory: list) -> Country:
    response = chat(
        model='qwen2.5:7b',
        messages=[
    {
        "role": "system",
        "content": """
Extract the following fields from the user input:
- order_id: the order number
- email_id: the email address

Return ONLY valid JSON in this format:
{
  "order_id": "...",
  "email_id": "..."
}

If a field is missing, return null.
Do not add any explanation.
"""
    }
] + memory + [{'role': 'user', 'content': text}],
        format=Country.model_json_schema(),
    )

    try:
        country = Country.model_validate_json(response.message.content)
    except Exception as e:
        print("Invalid JSON from model:", e)
        return Country()

    return country

if __name__ == "__main__":
    print(model_output("Cancel order 12345", []))