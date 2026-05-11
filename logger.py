"""Sistema de logging estruturado com arquivo"""

import logging
import os
from typing import Optional
from datetime import datetime


class BenchmarkLogger:
    """Logger estruturado para benchmark."""
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        """Inicializa logger."""
        if hasattr(self, '_initialized') and self._initialized:
            return
        
        self._initialized = True
        self.log_dir = "logs"
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Nome do arquivo de log
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.log_file = os.path.join(self.log_dir, f"benchmark_{timestamp}.log")
        
        # Configuração do logger
        self.logger = logging.getLogger("MBPP")
        self.logger.setLevel(logging.DEBUG)
        
        # Handler para arquivo
        file_handler = logging.FileHandler(self.log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        
        # Handler para console
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formato
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def info(self, message: str) -> None:
        """Log info.
        
        Args:
            message: Mensagem a logar
        """
        self.logger.info(message)
    
    def debug(self, message: str) -> None:
        """Log debug.
        
        Args:
            message: Mensagem a logar
        """
        self.logger.debug(message)
    
    def warning(self, message: str) -> None:
        """Log warning.
        
        Args:
            message: Mensagem a logar
        """
        self.logger.warning(message)
    
    def error(self, message: str) -> None:
        """Log error.
        
        Args:
            message: Mensagem a logar
        """
        self.logger.error(message)
    
    def critical(self, message: str) -> None:
        """Log critical.
        
        Args:
            message: Mensagem a logar
        """
        self.logger.critical(message)
    
    def problem_start(self, problem_id: int, function_name: str) -> None:
        """Log início de problema.
        
        Args:
            problem_id: ID do problema
            function_name: Nome da função
        """
        self.info(f"START_PROBLEM | ID={problem_id} | FUNCTION={function_name}")
    
    def problem_end(self, problem_id: int, passed: bool, error_type: Optional[str] = None) -> None:
        """Log fim de problema.
        
        Args:
            problem_id: ID do problema
            passed: Se passou ou não
            error_type: Tipo de erro (se houver)
        """
        status = "PASS" if passed else "FAIL"
        msg = f"END_PROBLEM | ID={problem_id} | STATUS={status}"
        
        if error_type:
            msg += f" | ERROR={error_type}"
        
        self.info(msg)
    
    def get_log_file(self) -> str:
        """Retorna caminho do arquivo de log.
        
        Returns:
            Caminho do arquivo
        """
        return self.log_file


# Singleton instance
logger = BenchmarkLogger()
