import os
from typing import List, Dict
import openai

openai.api_key = os.getenv('OPENAI_API_KEY')

async def generate_code_snippet(prompt: str) -> str:
    """
    Generates a code snippet using the GPT-5.3-Codex model based on the provided prompt.

    :param prompt: The prompt describing the functionality of the desired code.
    :return: A code snippet as a string.
    """
    try:
        response = await openai.ChatCompletion.create(
            model="gpt-5.3-codex",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150,
            temperature=0.5
        )
        return response.choices[0].message['content']
    except openai.error.OpenAIError as e:
        raise RuntimeError(f"Failed to generate code snippet: {str(e)}")

async def main() -> None:
    """
    Main function to demonstrate responsible AI integration with GPT-5.3-Codex.
    """
    prompts: List[str] = [
        "Create a function to fetch user data from a database and handle potential errors.",
        "Write a script to parse a JSON file and return specific key-value pairs."
    ]

    code_snippets: Dict[str, str] = {}
    for prompt in prompts:
        try:
            code_snippet = await generate_code_snippet(prompt)
            code_snippets[prompt] = code_snippet
        except RuntimeError as e:
            print(f"Error generating code for prompt '{prompt}': {e}")

    for prompt, snippet in code_snippets.items():
        print(f"Prompt: {prompt}\nGenerated Code:\n{snippet}\n")

# To run this code, ensure you have set the OPENAI_API_KEY in your environment variables.
# asyncio.run(main())