import ast
from typing import List, Dict
from transformers import GPT2Tokenizer, GPT2Model
import openai

# Configure OpenAI API
openai.api_key = 'your-api-key'

class CodeAnalyzer:
    def __init__(self, code: str) -> None:
        self.code = code
        self.ast_tree = ast.parse(code)

    def extract_functions(self) -> List[Dict[str, str]]:
        """Extracts functions from the code using AST parsing."""
        functions = []
        for node in ast.walk(self.ast_tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    'name': node.name,
                    'docstring': ast.get_docstring(node)
                })
        return functions

    async def analyze_with_gpt(self, function_data: Dict[str, str]) -> str:
        """Analyzes the function using GPT-5.3-Codex via OpenAI API."""
        prompt = (f"Analyze the following function: {function_data['name']}\n"
                  f"Docstring: {function_data['docstring']}\n"
                  "Provide insights and potential improvements.")
        response = openai.Completion.create(
            model="gpt-5.3-codex",
            prompt=prompt,
            max_tokens=150
        )
        return response.choices[0].text

async def main():
    code_sample = """
    def example_function(x: int, y: int) -> int:
        \"\"\"Adds two numbers and returns the result.\"\"\"
        return x + y
    """

    analyzer = CodeAnalyzer(code_sample)
    functions = analyzer.extract_functions()
    
    for function in functions:
        analysis = await analyzer.analyze_with_gpt(function)
        print(f"Analysis for {function['name']}:")
        print(analysis)

# Run the main function
import asyncio
asyncio.run(main())