import ollama
import json
import re

from ai.prompts import PROMPT


def process_message(message):

    response = ollama.chat(
        model='llama3.2',
        messages=[
            {
                'role': 'user',
                'content': PROMPT.format(
                    message=message
                )
            }
        ]
    )

    content = response['message']['content']

    print("\nRAW AI RESPONSE:")
    print(content)

    try:

        # EXTRACT JSON
        json_match = re.search(
            r'\{.*',
            content,
            re.DOTALL
        )

        if json_match:

            json_text = json_match.group()

            # AUTO FIX MISSING }
            if not json_text.strip().endswith("}"):

                json_text += "}"

            return json.loads(json_text)

        else:

            return {
                "error": "No JSON found"
            }

    except Exception as e:

        return {
            "error": str(e),
            "raw_response": content
        }