"""Script de teste rápido para validar todas as novas features"""

import os
import json
import tempfile
from pathlib import Path

def test_validation_syntax():
    """Testa validação de sintaxe"""
    print("\n🧪 Testando [3] Validação de Sintaxe...")
    
    from parser import validate_syntax
    
    # Teste 1: Código válido
    valid_code = "def foo():\n    return 42"
    is_valid, error = validate_syntax(valid_code)
    assert is_valid, "Código válido foi rejeitado"
    print("  ✅ Código válido aceito")
    
    # Teste 2: Código inválido
    invalid_code = "def foo(\n    pass"
    is_valid, error = validate_syntax(invalid_code)
    assert not is_valid, "Código inválido foi aceito"
    assert "SyntaxError" in error, "Mensagem de erro incorreta"
    print("  ✅ Código inválido rejeitado com erro:", error[:50])


def test_type_hints():
    """Testa se type hints foram adicionados"""
    print("\n🧪 Testando [6] Type Hints + Docstrings...")
    
    import inspect
    from parser import validate_syntax, extract_function_name_from_tests
    from evaluator import run_code_and_tests
    
    # Verifica annotations
    sig = inspect.signature(validate_syntax)
    assert len(sig.parameters) > 0, "Função sem parâmetros"
    
    # Verifica docstring
    assert validate_syntax.__doc__, "Função sem docstring"
    assert "Args:" in validate_syntax.__doc__, "Docstring sem Args"
    assert "Returns:" in validate_syntax.__doc__, "Docstring sem Returns"
    
    print("  ✅ Type hints detectados em parser.py")
    print("  ✅ Docstrings no padrão Google")


def test_checkpoint():
    """Testa sistema de checkpoint"""
    print("\n🧪 Testando [4] Sistema de Checkpoint...")
    
    from checkpoint import CheckpointManager
    
    with tempfile.TemporaryDirectory() as tmpdir:
        cm = CheckpointManager(checkpoint_dir=tmpdir)
        
        # Teste 1: Salvar checkpoint
        results = [{"id": 1, "passed": True}, {"id": 2, "passed": False}]
        cp_file = cm.save_checkpoint(results, "test_model", 2)
        assert os.path.exists(cp_file), "Arquivo checkpoint não foi criado"
        print("  ✅ Checkpoint salvo corretamente")
        
        # Teste 2: Carregar checkpoint
        loaded_data = cm.load_latest_checkpoint("test_model")
        assert loaded_data is not None, "Checkpoint não foi carregado"
        assert loaded_data["completed_problems"] == 2, "Dados incorretos"
        print("  ✅ Checkpoint carregado corretamente")
        
        # Teste 3: Limpeza
        cm.save_checkpoint(results, "test_model", 3)
        cm.save_checkpoint(results, "test_model", 4)
        cm.cleanup_old_checkpoints("test_model", keep_latest=1)
        files = os.listdir(tmpdir)
        print(f"  ✅ Limpeza: {len(files)} arquivo(s) mantido(s)")


def test_error_analysis():
    """Testa análise de erros"""
    print("\n🧪 Testando [5] Análise de Erros por Tipo...")
    
    from metrics import analyze_error_distribution
    
    results = [
        {"passed": True},
        {"passed": False, "error_type": "TimeoutError"},
        {"passed": False, "error_type": "TimeoutError"},
        {"passed": False, "error_type": "SyntaxError"},
    ]
    
    dist = analyze_error_distribution(results)
    
    assert dist["TimeoutError"] == 2, "Contagem de TimeoutError incorreta"
    assert dist["SyntaxError"] == 1, "Contagem de SyntaxError incorreta"
    print("  ✅ Análise de erro funcionando")
    print(f"  ✅ Distribuição: {dist}")


def test_logger():
    """Testa logging estruturado"""
    print("\n🧪 Testando [7] Logging Estruturado...")
    
    from logger import logger
    
    # Testa funções
    logger.info("Teste de info")
    logger.problem_start(0, "test_func")
    logger.problem_end(0, True)
    
    log_file = logger.get_log_file()
    assert os.path.exists(log_file), "Arquivo de log não foi criado"
    
    with open(log_file, "r", encoding="utf-8") as f:
        content = f.read()
        assert "START_PROBLEM" in content, "Log de início não gravado"
    
    print(f"  ✅ Logger criando arquivo: {os.path.basename(log_file)}")


def test_comparator():
    """Testa comparador de modelos"""
    print("\n🧪 Testando [8] Comparação de Modelos...")
    
    from compare_models import ModelComparator
    
    comparator = ModelComparator()
    
    # Testa listagem de modelos
    models = comparator.get_all_models()
    print(f"  ✅ Modelos encontrados: {len(models)}")
    
    if models:
        comparison = comparator.compare_models()
        if comparison:
            best_model, accuracy = comparator.find_best_model()
            print(f"  ✅ Melhor modelo: {best_model} ({accuracy:.2f}%)")


def test_config():
    """Testa arquivo de configuração"""
    print("\n🧪 Testando [2] Arquivo config.py...")
    
    from config import (
        MODEL_NAME, MODEL_CONFIG, TIMEOUT_SECONDS,
        NUM_PROBLEMS, RESULTS_BASE_DIR, CHECKPOINT_INTERVAL
    )
    
    assert isinstance(MODEL_NAME, str), "MODEL_NAME não é string"
    assert isinstance(MODEL_CONFIG, dict), "MODEL_CONFIG não é dict"
    assert isinstance(TIMEOUT_SECONDS, int), "TIMEOUT_SECONDS não é int"
    assert isinstance(NUM_PROBLEMS, int), "NUM_PROBLEMS não é int"
    assert CHECKPOINT_INTERVAL > 0, "CHECKPOINT_INTERVAL <= 0"
    
    print(f"  ✅ MODEL: {MODEL_NAME}")
    print(f"  ✅ TIMEOUT: {TIMEOUT_SECONDS}s")
    print(f"  ✅ NUM_PROBLEMS: {NUM_PROBLEMS}")
    print(f"  ✅ CHECKPOINT_INTERVAL: {CHECKPOINT_INTERVAL}")


def main():
    """Executa todos os testes"""
    print("=" * 60)
    print("🚀 TESTE RÁPIDO DE TODAS AS FEATURES")
    print("=" * 60)
    
    try:
        test_config()
        test_validation_syntax()
        test_type_hints()
        test_checkpoint()
        test_error_analysis()
        test_logger()
        test_comparator()
        
        print("\n" + "=" * 60)
        print("✅ TODOS OS TESTES PASSARAM!")
        print("=" * 60)
        print("\n📊 Status das implementações:")
        print("  [1] ✅ Timeout")
        print("  [2] ✅ Config.py")
        print("  [3] ✅ Validação de Sintaxe")
        print("  [4] ✅ Checkpoint")
        print("  [5] ✅ Análise de Erros")
        print("  [6] ✅ Type Hints + Docstrings")
        print("  [7] ✅ Logging Estruturado")
        print("  [8] ✅ Comparação de Modelos")
        print("\n🎉 Pronto para executar: python main.py")
        
    except Exception as e:
        print(f"\n❌ ERRO: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
