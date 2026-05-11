"""Script principal para benchmark de código gerado com checkpoints e validação"""

from datasets import load_dataset
import os
import json
import time
from datetime import datetime
from typing import List, Dict, Any

from config import MODEL_NAME, TIMEOUT_SECONDS, NUM_PROBLEMS, RESULTS_BASE_DIR, CHECKPOINT_INTERVAL
from agent import generate_code
from parser import (
    clean_code,
    validate_function_presence,
    extract_function_name_from_tests,
    validate_syntax
)
from evaluator import run_code_and_tests
from metrics import compute_accuracy, print_summary, analyze_error_distribution, print_error_summary
from checkpoint import CheckpointManager

# Importar visualizador (opcional)
try:
    from visualizer import BenchmarkVisualizer
    HAS_VISUALIZER = True
except ImportError:
    HAS_VISUALIZER = False


def main() -> None:
    """Executa benchmark MBPP com validação e checkpoint."""
    print("Carregando MBPP...")

    dataset = load_dataset("google-research-datasets/mbpp", split="test")
    subset = dataset.select(range(NUM_PROBLEMS))

    results: List[Dict[str, Any]] = []

    # Estrutura por modelo
    model_name = MODEL_NAME.replace(":", "_")
    
    # Gerenciador de checkpoints
    checkpoint_manager = CheckpointManager()
    
    # Tenta carregar checkpoint anterior
    checkpoint_data = checkpoint_manager.load_latest_checkpoint(model_name)
    start_idx = 0
    
    if checkpoint_data:
        results = checkpoint_data.get("results", [])
        start_idx = checkpoint_data.get("completed_problems", 0)
        print(f"📊 Retomando de problema {start_idx}...")

    base_dir = os.path.join(RESULTS_BASE_DIR, model_name)
    code_dir = os.path.join(base_dir, "generated")
    metrics_dir = os.path.join(base_dir, "metrics")

    os.makedirs(code_dir, exist_ok=True)
    os.makedirs(metrics_dir, exist_ok=True)

    run_timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    print(f"\nModelo: {model_name}")
    print(f"Resultados serão salvos em: {base_dir}")

    for i, item in enumerate(subset):
        # Pula problemas já processados
        if i < start_idx:
            continue
            
        print("\n" + "=" * 60)
        print(f"PROBLEMA {i}")
        print("=" * 60)

        prompt = item["text"]
        tests = item["test_list"]

        function_name = extract_function_name_from_tests(tests[0])

        print("\nEnunciado:")
        print(prompt)

        print("\nGerando código...")

        start_time = time.time()

        raw_code = generate_code(prompt, function_name)
        code = clean_code(raw_code)

        execution_time = time.time() - start_time
        loc = len(code.splitlines())

        print("\nCódigo gerado:\n")
        print(code)

        # 🆕 Validação de sintaxe com ast.parse
        print("\n🔍 Validando sintaxe...")
        is_valid, syntax_error = validate_syntax(code)
        
        if not is_valid:
            print(f"❌ {syntax_error}")
            
            result_entry = {
                "task_id": i,
                "passed": False,
                "error_type": "SyntaxError",
                "error_message": syntax_error,
                "execution_time": execution_time,
                "loc": loc,
                "prompt": prompt,
                "tests_count": len(tests)
            }
            
            results.append(result_entry)
            continue

        # salva código gerado
        code_path = os.path.join(code_dir, f"problem_{i}.py")
        with open(code_path, "w", encoding="utf-8") as f:
            f.write(code)

        # valida função
        if not validate_function_presence(code, function_name):
            print("\n❌ Função não encontrada no código")

            result_entry = {
                "task_id": i,
                "passed": False,
                "error_type": "function_not_found",
                "error_message": f"Função '{function_name}' não encontrada",
                "execution_time": execution_time,
                "loc": loc,
                "prompt": prompt,
                "tests_count": len(tests)
            }

            results.append(result_entry)
            continue

        # execução com timeout
        result = run_code_and_tests(code, tests, timeout_seconds=TIMEOUT_SECONDS)

        print("\nResultado:")
        print(result["status"])

        result_entry = {
            "task_id": i,
            "passed": result["status"] == "PASS",
            "error_type": result.get("error_type"),
            "error_message": result.get("error_message"),
            "execution_time": execution_time,
            "loc": loc,
            "prompt": prompt,
            "tests_count": len(tests)
        }

        results.append(result_entry)
        
        # 🆕 Salva checkpoint periodicamente
        if CHECKPOINT_INTERVAL > 0 and (i + 1) % CHECKPOINT_INTERVAL == 0:
            checkpoint_manager.save_checkpoint(results, model_name, i + 1)

    # métricas
    metrics = compute_accuracy(results)
    print_summary(metrics)
    
    # 🆕 Análise de erros por tipo
    error_distribution = analyze_error_distribution(results)
    print_error_summary(error_distribution)

    # salvar resultados completos
    output_file = os.path.join(
        metrics_dir,
        f"results_{run_timestamp}.json"
    )

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump({
            "model": MODEL_NAME,
            "timestamp": run_timestamp,
            "metrics": metrics,
            "error_distribution": error_distribution,
            "results": results
        }, f, indent=2, ensure_ascii=False)

    print(f"\nResultados salvos em: {output_file}")
    
    # 🆕 Gerar visualizações
    if HAS_VISUALIZER:
        print("\n📊 Gerando gráficos...")
        try:
            visualizer = BenchmarkVisualizer()
            visualizer.generate_all_graphs(model_name)
            visualizer.generate_html_report(model_name)
            print("✅ Gráficos gerados em: visualizations/report.html")
        except Exception as e:
            print(f"⚠️  Erro ao gerar gráficos: {e}")
    else:
        print("\n⚠️  Para gerar gráficos, instale matplotlib:")
        print("   pip install matplotlib")
    
    # Limpeza de checkpoints antigos
    checkpoint_manager.cleanup_old_checkpoints(model_name, keep_latest=3)


if __name__ == "__main__":
    main()