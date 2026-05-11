"""Gerador de gráficos e visualizações para resultados do benchmark"""

import json
import os
from typing import Dict, List, Any, Optional
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Backend sem interface gráfica

# Configurar estilo
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


class BenchmarkVisualizer:
    """Gera gráficos e relatórios visuais dos resultados."""
    
    def __init__(self, results_dir: str = "results"):
        """Inicializa visualizador.
        
        Args:
            results_dir: Diretório contendo resultados
        """
        self.results_dir = results_dir
        self.output_dir = "visualizations"
        os.makedirs(self.output_dir, exist_ok=True)
    
    def load_model_results(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo de resultados mais recente.
        
        Args:
            model_name: Nome do modelo
            
        Returns:
            Dados do arquivo results JSON
        """
        metrics_dir = os.path.join(self.results_dir, model_name, "metrics")
        
        if not os.path.exists(metrics_dir):
            return None
        
        result_files = [
            f for f in os.listdir(metrics_dir)
            if f.startswith("results_") and f.endswith(".json")
        ]
        
        if not result_files:
            return None
        
        result_files.sort(reverse=True)
        latest_file = os.path.join(metrics_dir, result_files[0])
        
        with open(latest_file, "r", encoding="utf-8") as f:
            return json.load(f)
    
    def get_all_models(self) -> List[str]:
        """Obtém lista de modelos disponíveis.
        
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
    
    def plot_accuracy(self, model_data: Dict[str, Any], model_name: str) -> None:
        """Plota gráfico de acurácia.
        
        Args:
            model_data: Dados do modelo
            model_name: Nome do modelo
        """
        metrics = model_data.get("metrics", {})
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
        
        # Gráfico de pizza: Passou vs Falhou
        passed = metrics.get("passed", 0)
        failed = metrics.get("total", 0) - passed
        
        colors = ['#2ecc71', '#e74c3c']
        ax1.pie(
            [passed, failed],
            labels=[f'Passou\n({passed})', f'Falhou\n({failed})'],
            autopct='%1.1f%%',
            colors=colors,
            startangle=90,
            textprops={'fontsize': 12, 'weight': 'bold'}
        )
        ax1.set_title(f'Resultado Final\n{model_name}', fontsize=14, weight='bold')
        
        # Gráfico de barra: Acurácia
        accuracy = metrics.get("accuracy", 0)
        ax2.barh(['Acurácia'], [accuracy], color='#3498db', height=0.5)
        ax2.set_xlim(0, 100)
        ax2.set_xlabel('Percentual (%)', fontsize=12)
        ax2.set_title('Taxa de Acurácia', fontsize=14, weight='bold')
        
        for i, v in enumerate([accuracy]):
            ax2.text(v + 2, i, f'{v:.2f}%', va='center', fontsize=12, weight='bold')
        
        plt.tight_layout()
        output_file = os.path.join(self.output_dir, f"{model_name}_accuracy.png")
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"✅ Gráfico salvo: {output_file}")
    
    def plot_error_distribution(self, model_data: Dict[str, Any], model_name: str) -> None:
        """Plota distribuição de erros.
        
        Args:
            model_data: Dados do modelo
            model_name: Nome do modelo
        """
        error_dist = model_data.get("error_distribution", {})
        
        if not error_dist:
            print(f"⚠️  Sem erros para {model_name}")
            return
        
        errors = list(error_dist.keys())
        counts = list(error_dist.values())
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colors = plt.cm.Set3(range(len(errors)))
        bars = ax.bar(errors, counts, color=colors, edgecolor='black', linewidth=1.5)
        
        # Adicionar valores nas barras
        for bar, count in zip(bars, counts):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(count)}',
                   ha='center', va='bottom', fontsize=12, weight='bold')
        
        ax.set_xlabel('Tipo de Erro', fontsize=12, weight='bold')
        ax.set_ylabel('Quantidade', fontsize=12, weight='bold')
        ax.set_title(f'Distribuição de Erros\n{model_name}', fontsize=14, weight='bold')
        ax.grid(axis='y', alpha=0.3)
        
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        
        output_file = os.path.join(self.output_dir, f"{model_name}_errors.png")
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"✅ Gráfico salvo: {output_file}")
    
    def plot_execution_times(self, model_data: Dict[str, Any], model_name: str) -> None:
        """Plota tempo de execução por problema.
        
        Args:
            model_data: Dados do modelo
            model_name: Nome do modelo
        """
        results = model_data.get("results", [])
        
        task_ids = [r["task_id"] for r in results]
        times = [r["execution_time"] for r in results]
        passed = [r["passed"] for r in results]
        
        colors = ['#2ecc71' if p else '#e74c3c' for p in passed]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.bar(task_ids, times, color=colors, edgecolor='black', linewidth=1.5)
        
        ax.set_xlabel('ID do Problema', fontsize=12, weight='bold')
        ax.set_ylabel('Tempo (segundos)', fontsize=12, weight='bold')
        ax.set_title(f'Tempo de Execução por Problema\n{model_name}', 
                    fontsize=14, weight='bold')
        ax.grid(axis='y', alpha=0.3)
        
        # Legenda
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='#2ecc71', edgecolor='black', label='Passou'),
            Patch(facecolor='#e74c3c', edgecolor='black', label='Falhou')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        plt.tight_layout()
        output_file = os.path.join(self.output_dir, f"{model_name}_times.png")
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"✅ Gráfico salvo: {output_file}")
    
    def plot_code_complexity(self, model_data: Dict[str, Any], model_name: str) -> None:
        """Plota complexidade de código (linhas vs resultado).
        
        Args:
            model_data: Dados do modelo
            model_name: Nome do modelo
        """
        results = model_data.get("results", [])
        
        task_ids = [r["task_id"] for r in results]
        locs = [r["loc"] for r in results]
        passed = [r["passed"] for r in results]
        
        colors = ['#2ecc71' if p else '#e74c3c' for p in passed]
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.scatter(task_ids, locs, s=200, c=colors, edgecolor='black', 
                  linewidth=2, alpha=0.7)
        
        ax.set_xlabel('ID do Problema', fontsize=12, weight='bold')
        ax.set_ylabel('Linhas de Código', fontsize=12, weight='bold')
        ax.set_title(f'Complexidade do Código Gerado\n{model_name}', 
                    fontsize=14, weight='bold')
        ax.grid(True, alpha=0.3)
        
        # Legenda
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='#2ecc71', edgecolor='black', label='Passou'),
            Patch(facecolor='#e74c3c', edgecolor='black', label='Falhou')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        plt.tight_layout()
        output_file = os.path.join(self.output_dir, f"{model_name}_complexity.png")
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"✅ Gráfico salvo: {output_file}")
    
    def compare_models_bar(self) -> None:
        """Compara acurácia entre modelos.
        """
        models = self.get_all_models()
        
        if len(models) < 2:
            print("⚠️  Precisa de pelo menos 2 modelos para comparar")
            return
        
        model_names = []
        accuracies = []
        
        for model in models:
            data = self.load_model_results(model)
            if data:
                metrics = data.get("metrics", {})
                model_names.append(model.replace("_", " "))
                accuracies.append(metrics.get("accuracy", 0))
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colors = plt.cm.viridis(range(len(model_names)))
        bars = ax.barh(model_names, accuracies, color=colors, edgecolor='black', linewidth=1.5)
        
        # Adicionar valores nas barras
        for bar, acc in zip(bars, accuracies):
            width = bar.get_width()
            ax.text(width + 1, bar.get_y() + bar.get_height()/2.,
                   f'{acc:.2f}%',
                   ha='left', va='center', fontsize=12, weight='bold')
        
        ax.set_xlim(0, 105)
        ax.set_xlabel('Acurácia (%)', fontsize=12, weight='bold')
        ax.set_title('Comparação de Acurácia Entre Modelos', fontsize=14, weight='bold')
        ax.grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        output_file = os.path.join(self.output_dir, "comparison_models.png")
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        plt.close()
        
        print(f"✅ Gráfico salvo: {output_file}")
    
    def generate_all_graphs(self, model_name: Optional[str] = None) -> None:
        """Gera todos os gráficos para um modelo ou todos.
        
        Args:
            model_name: Nome do modelo (None = todos)
        """
        if model_name:
            models = [model_name]
        else:
            models = self.get_all_models()
        
        if not models:
            print("❌ Nenhum modelo encontrado!")
            return
        
        print(f"\n📊 Gerando gráficos para {len(models)} modelo(s)...\n")
        
        for model in models:
            print(f"\n🔍 Processando: {model}")
            
            data = self.load_model_results(model)
            if data is None:
                print(f"⚠️  Sem dados para {model}")
                continue
            
            self.plot_accuracy(data, model)
            self.plot_error_distribution(data, model)
            self.plot_execution_times(data, model)
            self.plot_code_complexity(data, model)
        
        # Comparar modelos se houver mais de um
        if len(models) > 1:
            print("\n📊 Gerando gráfico de comparação...")
            self.compare_models_bar()
        
        print(f"\n✅ Gráficos salvos em: {self.output_dir}/")
    
    def generate_html_report(self, model_name: Optional[str] = None) -> None:
        """Gera relatório HTML interativo.
        
        Args:
            model_name: Nome do modelo (None = todos)
        """
        if model_name:
            models = [model_name]
        else:
            models = self.get_all_models()
        
        html_content = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MBPP Benchmark - Relatório Visual</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        h1 {
            color: white;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .header {
            background: white;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .header h2 {
            color: #333;
            margin-bottom: 10px;
        }
        
        .header p {
            color: #666;
            font-size: 0.95em;
        }
        
        .model-section {
            background: white;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .model-title {
            color: #667eea;
            font-size: 1.8em;
            margin-bottom: 20px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }
        
        .metric-label {
            font-size: 0.9em;
            opacity: 0.9;
            margin-bottom: 10px;
        }
        
        .metric-value {
            font-size: 2.5em;
            font-weight: bold;
        }
        
        .graphs-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 20px;
        }
        
        .graph-container {
            background: #f8f9fa;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
        }
        
        .graph-container img {
            max-width: 100%;
            height: auto;
            border-radius: 5px;
        }
        
        .graph-title {
            color: #333;
            margin-bottom: 10px;
            font-weight: bold;
        }
        
        footer {
            text-align: center;
            color: white;
            margin-top: 50px;
            padding: 20px;
            background: rgba(0,0,0,0.1);
            border-radius: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 MBPP Benchmark - Relatório Visual</h1>
        
        <div class="header">
            <h2>Resumo da Execução</h2>
            <p>Relatório de desempenho dos modelos de linguagem no benchmark MBPP</p>
        </div>
"""
        
        for model in models:
            data = self.load_model_results(model)
            if data is None:
                continue
            
            metrics = data.get("metrics", {})
            total = metrics.get("total", 0)
            passed = metrics.get("passed", 0)
            accuracy = metrics.get("accuracy", 0)
            
            html_content += f"""
        <div class="model-section">
            <div class="model-title">{model.replace('_', ' ')}</div>
            
            <div class="metrics-grid">
                <div class="metric-card">
                    <div class="metric-label">Total de Problemas</div>
                    <div class="metric-value">{total}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Problemas Resolvidos</div>
                    <div class="metric-value">{passed}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Acurácia</div>
                    <div class="metric-value">{accuracy:.2f}%</div>
                </div>
            </div>
            
            <div class="graphs-grid">
                <div class="graph-container">
                    <div class="graph-title">Acurácia</div>
                    <img src="{model}_accuracy.png" alt="Acurácia">
                </div>
                <div class="graph-container">
                    <div class="graph-title">Distribuição de Erros</div>
                    <img src="{model}_errors.png" alt="Erros">
                </div>
                <div class="graph-container">
                    <div class="graph-title">Tempo de Execução</div>
                    <img src="{model}_times.png" alt="Tempos">
                </div>
                <div class="graph-container">
                    <div class="graph-title">Complexidade do Código</div>
                    <img src="{model}_complexity.png" alt="Complexidade">
                </div>
            </div>
        </div>
"""
        
        if len(models) > 1:
            html_content += """
        <div class="model-section">
            <div class="model-title">Comparação Entre Modelos</div>
            <div class="graph-container" style="max-width: 100%;">
                <img src="comparison_models.png" alt="Comparação">
            </div>
        </div>
"""
        
        html_content += """
        <footer>
            <p>Gerado automaticamente pelo MBPP Benchmark</p>
            <p>Última atualização: 11 de maio de 2026</p>
        </footer>
    </div>
</body>
</html>
"""
        
        output_file = os.path.join(self.output_dir, "report.html")
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"\n✅ Relatório HTML salvo em: {output_file}")
        print(f"   Abra no navegador para visualizar!")


def main():
    """Script principal."""
    visualizer = BenchmarkVisualizer()
    
    print("\n📊 GERADOR DE GRÁFICOS - MBPP BENCHMARK")
    print("=" * 50)
    
    # Gera gráficos para todos os modelos
    visualizer.generate_all_graphs()
    
    # Gera relatório HTML
    visualizer.generate_html_report()
    
    print("\n✅ Visualizações concluídas!")
    print(f"📁 Abra: visualizations/report.html")


if __name__ == "__main__":
    main()
