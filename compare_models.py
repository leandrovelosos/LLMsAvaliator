"""Script para comparar resultados entre modelos"""

import os
import json
from typing import Dict, List, Any, Tuple

try:
    from tabulate import tabulate
    HAS_TABULATE = True
except ImportError:
    HAS_TABULATE = False


class ModelComparator:
    """Compara resultados de diferentes modelos."""
    
    def __init__(self, results_dir: str = "results"):
        """Inicializa comparador.
        
        Args:
            results_dir: Diretório contendo resultados por modelo
        """
        self.results_dir = results_dir
    
    def load_model_results(self, model_name: str) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
        """Carrega arquivo de resultados mais recente de um modelo.
        
        Args:
            model_name: Nome do modelo (ex: "deepseek-r1_latest")
            
        Returns:
            Tupla (métricas, resultados detalhados)
        """
        metrics_dir = os.path.join(self.results_dir, model_name, "metrics")
        
        if not os.path.exists(metrics_dir):
            return None, None
        
        # Encontra arquivo mais recente
        result_files = [
            f for f in os.listdir(metrics_dir)
            if f.startswith("results_") and f.endswith(".json")
        ]
        
        if not result_files:
            return None, None
        
        # Ordena por timestamp (mais recente primeiro)
        result_files.sort(reverse=True)
        latest_file = os.path.join(metrics_dir, result_files[0])
        
        with open(latest_file, "r", encoding="utf-8") as f:
            data = json.load(f)
        
        return data.get("metrics", {}), data.get("results", [])
    
    def get_all_models(self) -> List[str]:
        """Obtém lista de todos os modelos com resultados.
        
        Returns:
            Lista de nomes de modelos
        """
        if not os.path.exists(self.results_dir):
            return []
        
        models = []
        for item in os.listdir(self.results_dir):
            model_path = os.path.join(self.results_dir, item)
            metrics_path = os.path.join(model_path, "metrics")
            
            if os.path.isdir(model_path) and os.path.isdir(metrics_path):
                models.append(item)
        
        return sorted(models)
    
    def compare_models(self) -> Dict[str, Any]:
        """Compara todos os modelos.
        
        Returns:
            Dicionário com comparação entre modelos
        """
        models = self.get_all_models()
        
        if not models:
            print("❌ Nenhum resultado de modelo encontrado!")
            return {}
        
        comparison_data = {}
        
        for model_name in models:
            metrics, results = self.load_model_results(model_name)
            
            if metrics is None:
                continue
            
            # Análise adicional
            total_time = sum(r.get("execution_time", 0) for r in results)
            avg_time = total_time / len(results) if results else 0
            avg_loc = sum(r.get("loc", 0) for r in results) / len(results) if results else 0
            
            comparison_data[model_name] = {
                "accuracy": metrics.get("accuracy", 0),
                "passed": metrics.get("passed", 0),
                "total": metrics.get("total", 0),
                "avg_execution_time": avg_time,
                "total_execution_time": total_time,
                "avg_loc": avg_loc
            }
        
        return comparison_data
    
    def print_comparison_table(self) -> None:
        """Imprime tabela de comparação formatada."""
        comparison = self.compare_models()
        
        if not comparison:
            return
        
        if not HAS_TABULATE:
            print("\n⚠️  Instale 'tabulate' para tabela formatada: pip install tabulate")
            print("\nComparação (formato simples):")
            for model_name, metrics in sorted(comparison.items()):
                print(f"\n{model_name}:")
                print(f"  Acurácia: {metrics['accuracy']:.2f}%")
                print(f"  Passou: {metrics['passed']}/{metrics['total']}")
                print(f"  Tempo médio: {metrics['avg_execution_time']:.2f}s")
            return
        
        table_data = []
        
        for model_name, metrics in sorted(comparison.items()):
            table_data.append([
                model_name,
                f"{metrics['accuracy']:.2f}%",
                f"{metrics['passed']}/{metrics['total']}",
                f"{metrics['avg_execution_time']:.2f}s",
                f"{metrics['total_execution_time']:.1f}s",
                f"{metrics['avg_loc']:.0f}"
            ])
        
        headers = ["Modelo", "Acurácia", "Passou/Total", "Tempo Médio", "Tempo Total", "Linhas Médias"]
        
        print("\n" + "=" * 100)
        print("COMPARAÇÃO ENTRE MODELOS")
        print("=" * 100)
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        print("=" * 100)
    
    def find_best_model(self) -> Tuple[str, float]:
        """Encontra modelo com melhor acurácia.
        
        Returns:
            Tupla (nome_modelo, acurácia)
        """
        comparison = self.compare_models()
        
        if not comparison:
            return None, 0
        
        best_model = max(comparison.items(), key=lambda x: x[1]["accuracy"])
        return best_model[0], best_model[1]["accuracy"]
    
    def export_comparison(self, output_file: str = "model_comparison.json") -> None:
        """Exporta comparação para JSON.
        
        Args:
            output_file: Caminho do arquivo de saída
        """
        comparison = self.compare_models()
        
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(comparison, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Comparação exportada para: {output_file}")


def main():
    """Script principal."""
    comparator = ModelComparator()
    
    # Imprime comparação
    comparator.print_comparison_table()
    
    # Encontra melhor modelo
    best_model, best_accuracy = comparator.find_best_model()
    
    if best_model:
        print(f"\n🏆 Melhor modelo: {best_model} ({best_accuracy:.2f}%)")
    
    # Exporta dados
    comparator.export_comparison()


if __name__ == "__main__":
    main()
