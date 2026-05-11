"""Execução de código e testes com timeout e tratamento de erros"""

import traceback
import queue
from typing import Dict, Any, List, Tuple
from threading import Thread


class TimeoutException(Exception):
    """Exceção disparada quando timeout é atingido"""
    pass


def _execute_code(code: str, local_env: Dict[str, Any], result_queue: queue.Queue) -> None:
    """Executa código em thread separada.
    
    Args:
        code: Código Python para executar
        local_env: Dicionário de ambiente local
        result_queue: Fila para retornar resultado
    """
    try:
        exec(code, local_env, local_env)
        result_queue.put(("success", None))
    except Exception as e:
        result_queue.put(("error", (type(e).__name__, str(e), traceback.format_exc())))


def _execute_test(test: str, local_env: Dict[str, Any], result_queue: queue.Queue) -> None:
    """Executa teste em thread separada.
    
    Args:
        test: String de teste (assert)
        local_env: Dicionário de ambiente local
        result_queue: Fila para retornar resultado
    """
    try:
        exec(test, local_env, local_env)
        result_queue.put(("success", None))
    except Exception as e:
        result_queue.put(("error", (type(e).__name__, str(e), test)))


def run_code_and_tests(code: str, tests: List[str], timeout_seconds: int = 10) -> Dict[str, Any]:
    """Executa código gerado e roda testes MBPP com timeout.
    
    Executa o código gerado em uma thread com timeout, depois
    executa cada teste com timeout. Detecta loops infinitos
    e outras execuções longas.
    
    Args:
        code: Código Python gerado
        tests: Lista de strings de testes (asserts)
        timeout_seconds: Timeout em segundos
        
    Returns:
        Dicionário com status, tipo de erro e mensagem
    """

    local_env = {}
    
    # Executar código com timeout
    result_queue = queue.Queue()
    thread = Thread(target=_execute_code, args=(code, local_env, result_queue), daemon=True)
    thread.start()
    thread.join(timeout=timeout_seconds)
    
    if thread.is_alive():
        # Thread ainda está rodando = timeout
        return {
            "status": "FAIL",
            "error_type": "TimeoutError",
            "error_message": f"Execução excedeu {timeout_seconds}s",
            "trace": ""
        }
    
    # Verificar se houve erro na execução do código
    try:
        status, error_info = result_queue.get_nowait()
        if status == "error":
            error_type, error_msg, trace = error_info
            return {
                "status": "FAIL",
                "error_type": error_type,
                "error_message": error_msg,
                "trace": trace
            }
    except queue.Empty:
        pass

    # Executar testes com timeout
    for test in tests:
        result_queue = queue.Queue()
        thread = Thread(target=_execute_test, args=(test, local_env, result_queue), daemon=True)
        thread.start()
        thread.join(timeout=timeout_seconds)
        
        if thread.is_alive():
            return {
                "status": "FAIL",
                "error_type": "TimeoutError",
                "error_message": f"Teste excedeu {timeout_seconds}s",
                "failed_test": test
            }
        
        try:
            status, error_info = result_queue.get_nowait()
            if status == "error":
                error_type, error_msg, test_str = error_info
                return {
                    "status": "FAIL",
                    "error_type": error_type,
                    "error_message": error_msg,
                    "failed_test": test_str
                }
        except queue.Empty:
            pass

    return {"status": "PASS"}