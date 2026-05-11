"""Parser para limpeza e validação de código gerado por LLMs"""

import ast
import re
from typing import Optional, Tuple


def clean_code(code: str) -> str:
    """Remove markdown e formata código gerado.
    
    Args:
        code: Código bruto do LLM
        
    Returns:
        Código limpo e formatado
    """
    code = code.strip()

    # remove markdown blocks se existirem
    code = code.replace("```python", "").replace("```", "")

    return code


def validate_syntax(code: str) -> Tuple[bool, Optional[str]]:
    """Valida sintaxe Python usando ast.parse.
    
    Detecta erros de sintaxe ANTES de executar o código.
    
    Args:
        code: Código Python para validar
        
    Returns:
        Tupla (é_válido, mensagem_erro)
    """
    try:
        ast.parse(code)
        return True, None
    except SyntaxError as e:
        error_msg = f"SyntaxError na linha {e.lineno}: {e.msg}"
        return False, error_msg
    except Exception as e:
        return False, f"Erro ao parsear código: {str(e)}"


def extract_function_name_from_tests(test_str: str) -> Optional[str]:
    """Extrai nome da função do primeiro teste assert.
    
    Args:
        test_str: String contendo assert
        
    Returns:
        Nome da função ou None
    """
    match = re.search(r"assert\s+(\w+)\(", test_str)
    return match.group(1) if match else None


def validate_function_presence(code: str, function_name: str) -> bool:
    """Verifica se função está definida no código.
    
    Args:
        code: Código Python
        function_name: Nome da função
        
    Returns:
        True se função está definida
    """
    return f"def {function_name}" in code