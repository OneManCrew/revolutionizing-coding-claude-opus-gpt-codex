import os
import asyncio
from typing import List, Dict, Any
from openai import OpenAI
from anthropic import Claude

async def integrate_ai_tools(api_key_openai: str, api_key_anthropic: str, code_snippet: str) -> Dict[str, Any]:
    """
    Integrates Claude Opus 4.6 and GPT-5.3-Codex to analyze and optimize a given code snippet.
    
    Args:
        api_key_openai (str): API key for OpenAI.
        api_key_anthropic (str): API key for Anthropic.
        code_snippet (str): The code snippet to be analyzed and optimized.

    Returns:
        Dict[str, Any]: A dictionary containing analysis and optimization results.
    """
    openai_client = OpenAI(api_key=api_key_openai)
    anthropic_client = Claude(api_key=api_key_anthropic)

    # Define tasks for both AI models
    optimization_task = openai_client.gpt_5_3_codex.optimize_code(code_snippet)
    analysis_task = anthropic_client.claude_opus_4_6.analyze_code(code_snippet)

    # Execute tasks concurrently
    optimization_result, analysis_result = await asyncio.gather(optimization_task, analysis_task)

    return {
        "optimization": optimization_result,
        "analysis": analysis_result
    }


if __name__ == "__main__":
    code_to_optimize = """
    def example_function(x):
        return x * x + 2 * x + 1
    """
    
    # Load API keys from environment variables
    openai_api_key = os.getenv("OPENAI_API_KEY")
    anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

    # Ensure keys are present
    if not openai_api_key or not anthropic_api_key:
        raise EnvironmentError("API keys are missing")

    # Run the integration
    results = asyncio.run(integrate_ai_tools(openai_api_key, anthropic_api_key, code_to_optimize))
    print("Optimization Result:", results["optimization"])
    print("Analysis Result:", results["analysis"])