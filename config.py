"""Configuração centralizada do benchmark MBPP"""

from typing import Dict, Any

# ============ CONFIGURAÇÃO DO MODELO ============
#: Nome do modelo Ollama
MODEL_NAME: str = "deepseek-coder:latest"

#: Parâmetros de geração do modelo
MODEL_CONFIG: Dict[str, Any] = {
    "temperature": 0,          # 0 = determinístico
    "num_predict": 1024,       # Máximo de tokens para gerar
    "top_p": 0.9,             # Diversidade
    "top_k": 40                # Diversidade
}

# ============ CONFIGURAÇÃO DE EXECUÇÃO ============
#: Timeout por problema em segundos
TIMEOUT_SECONDS: int = 10

#: Número de testes no dataset (None = todos)
NUM_PROBLEMS: int = 10

#: Diretório base para resultados
RESULTS_BASE_DIR: str = "results"

# ============ CONFIGURAÇÃO DE LOGGING ============
#: Verbosidade: "silent", "normal", "verbose"
VERBOSITY: str = "normal"

#: Salvar checkpoint a cada N problemas (0 = desabilitado)
CHECKPOINT_INTERVAL: int = 5

# ============ VALIDAÇÃO ============
__all__ = [
    "MODEL_NAME",
    "MODEL_CONFIG",
    "TIMEOUT_SECONDS",
    "NUM_PROBLEMS",
    "RESULTS_BASE_DIR",
    "VERBOSITY",
    "CHECKPOINT_INTERVAL"
]
