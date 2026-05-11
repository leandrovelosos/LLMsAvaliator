"""Cálculo de métricas e análise de resultados"""

from typing import Dict, List, Any
from collections import Counter


def compute_accuracy(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calcula acurácia e estatísticas básicas.
    
    Args:
        results: Lista de resultados de execução
        
    Returns:
        Dicionário com total, aprovados e acurácia percentual
    """
    total = len(results)
    passed = sum(1 for r in results if r.get("passed", False))

    return {
        "total": total,
        "passed": passed,
        "accuracy": (passed / total) * 100 if total > 0 else 0
    }


def analyze_error_distribution(results: List[Dict[str, Any]]) -> Dict[str, int]:
    """Analisa distribuição de tipos de erro.
    
    Agrupa erros por tipo para identificar padrões de falha.
    
    Args:
        results: Lista de resultados de execução
        
    Returns:
        Dicionário com contagem de cada tipo de erro
    """
    error_types = [
        r.get("error_type", "Unknown") 
        for r in results 
        if not r.get("passed", False) and "error_type" in r
    ]
    return dict(Counter(error_types))


def print_summary(metrics: Dict[str, Any]) -> None:
    """Imprime resumo dos resultados.
    
    Args:
        metrics: Dicionário com métricas calculadas
    """
    print("\n======================")
    print("RESULTADO FINAL")
    print("======================")
    print(f"Total: {metrics['total']}")
    print(f"Passou: {metrics['passed']}")
    print(f"Acurácia: {metrics['accuracy']:.2f}%")


def print_error_summary(error_dist: Dict[str, int]) -> None:
    """Imprime resumo de erros por tipo.
    
    Args:
        error_dist: Distribuição de tipos de erro
    """
    if not error_dist:
        print("\n✅ Sem erros!")
        return
        
    print("\n======================")
    print("ANÁLISE DE ERROS")
    print("======================")
    for error_type, count in sorted(error_dist.items(), key=lambda x: x[1], reverse=True):
        print(f"{error_type}: {count}")