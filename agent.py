"""Gerador de código usando ollama com Deepseek"""

from typing import Dict, Any
import ollama
from config import MODEL_NAME, MODEL_CONFIG


def generate_code(prompt: str, function_name: str) -> str:
    """Gera código Python usando modelo via Ollama.
    
    Envia o prompt ao modelo Deepseek via Ollama com instruções
    estritas para gerar código válido.
    
    Args:
        prompt: Descrição do problema (texto MBPP)
        function_name: Nome exato da função a implementar
        
    Returns:
        Código Python gerado pelo modelo
        
    Raises:
        ollama.ResponseError: Se houver erro na comunicação com Ollama
    """
    print("Enviando prompt ao Ollama...")

    response = ollama.chat(
        model=MODEL_NAME,
        options=MODEL_CONFIG,
        messages=[
            {
                "role": "user",
                "content": f"""
You are an expert Python programmer.

Return ONLY valid Python code.

STRICT RULES:
- You MUST implement the function exactly named: {function_name}
- Do NOT change the function name
- Do NOT leave incomplete functions
- Do NOT include markdown, comments, or explanations
- Do NOT include imports unless absolutely required

Problem:
{prompt}

Output format:
def {function_name}(...):
    pass
"""
            }
        ]
    )

    print("Resposta recebida.")
    return response["message"]["content"]