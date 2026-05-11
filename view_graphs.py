"""Script auxiliar para visualizar gráficos do benchmark"""

import os
import sys
from visualizer import BenchmarkVisualizer


def main():
    """Interface de linha de comando para visualizador."""
    
    print("\n" + "=" * 60)
    print("📊 VISUALIZADOR DE RESULTADOS - MBPP BENCHMARK")
    print("=" * 60)
    
    visualizer = BenchmarkVisualizer()
    
    # Detectar modelos disponíveis
    models = visualizer.get_all_models()
    
    if not models:
        print("\n❌ Nenhum resultado de modelo encontrado!")
        print("   Execute primeiro: python main.py")
        return 1
    
    print(f"\n✅ Modelos encontrados ({len(models)}):")
    for i, model in enumerate(models, 1):
        print(f"   {i}. {model}")
    
    # Menu de opções
    print("\n" + "-" * 60)
    print("OPÇÕES:")
    print("-" * 60)
    print("1. Gerar gráficos para todos os modelos")
    print("2. Gerar gráficos para um modelo específico")
    print("3. Gerar apenas o relatório HTML")
    print("4. Abrir relatório no navegador")
    print("0. Sair")
    print("-" * 60)
    
    choice = input("\nEscolha uma opção (0-4): ").strip()
    
    if choice == "1":
        print("\n📊 Gerando gráficos para todos os modelos...")
        visualizer.generate_all_graphs()
        visualizer.generate_html_report()
        print("\n✅ Gráficos gerados em: visualizations/")
        
    elif choice == "2":
        print("\nEscolha um modelo:")
        for i, model in enumerate(models, 1):
            print(f"   {i}. {model}")
        
        model_choice = input("\nDigite o número do modelo: ").strip()
        try:
            model_idx = int(model_choice) - 1
            if 0 <= model_idx < len(models):
                selected_model = models[model_idx]
                print(f"\n📊 Gerando gráficos para {selected_model}...")
                visualizer.generate_all_graphs(selected_model)
                visualizer.generate_html_report(selected_model)
                print(f"\n✅ Gráficos gerados em: visualizations/")
            else:
                print("❌ Escolha inválida!")
                return 1
        except ValueError:
            print("❌ Digite um número válido!")
            return 1
    
    elif choice == "3":
        print("\n📊 Gerando relatório HTML...")
        visualizer.generate_html_report()
        print("\n✅ Relatório gerado em: visualizations/report.html")
    
    elif choice == "4":
        html_path = os.path.join("visualizations", "report.html")
        if os.path.exists(html_path):
            print(f"\n🌐 Abrindo {html_path}...")
            os.startfile(html_path) if sys.platform == "win32" else \
            os.system(f"open {html_path}") if sys.platform == "darwin" else \
            os.system(f"xdg-open {html_path}")
        else:
            print(f"❌ Arquivo não encontrado: {html_path}")
            print("   Execute a opção 1 ou 3 primeiro!")
            return 1
    
    elif choice == "0":
        print("\nEncerrando...")
        return 0
    
    else:
        print("❌ Opção inválida!")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
