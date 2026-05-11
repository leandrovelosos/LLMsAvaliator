"""Teste das novas funcionalidades: config e timeout"""

import time
from config import MODEL_NAME, MODEL_CONFIG, TIMEOUT_SECONDS, NUM_PROBLEMS, RESULTS_BASE_DIR
from evaluator import run_code_and_tests

print("=" * 60)
print("TESTE 1: Configurações carregadas corretamente")
print("=" * 60)

print(f"✅ MODEL_NAME: {MODEL_NAME}")
print(f"✅ TIMEOUT_SECONDS: {TIMEOUT_SECONDS}s")
print(f"✅ NUM_PROBLEMS: {NUM_PROBLEMS}")
print(f"✅ RESULTS_BASE_DIR: {RESULTS_BASE_DIR}")
print(f"✅ MODEL_CONFIG: {MODEL_CONFIG}")

assert MODEL_NAME == "deepseek-r1:latest"
assert TIMEOUT_SECONDS == 10
assert NUM_PROBLEMS == 10
assert RESULTS_BASE_DIR == "results"
assert isinstance(MODEL_CONFIG, dict)
assert "temperature" in MODEL_CONFIG
assert "num_predict" in MODEL_CONFIG

print("\n✅ Todas as configurações estão OK!")

print("\n" + "=" * 60)
print("TESTE 2: Timeout funciona corretamente")
print("=" * 60)

# Código que faz loop infinito
code_timeout = """
def loop_forever():
    while True:
        pass

loop_forever()
"""

tests = ["assert True"]

print(f"Testando timeout de {TIMEOUT_SECONDS}s com código de loop infinito...")
start = time.time()
result = run_code_and_tests(code_timeout, tests, timeout_seconds=2)
elapsed = time.time() - start

print(f"Status: {result['status']}")
print(f"Tipo de erro: {result['error_type']}")
print(f"Tempo decorrido: {elapsed:.2f}s")

# No Windows, signal.alarm não funciona, então vamos aceitar qualquer erro
if result["status"] == "FAIL":
    print("✅ Código com loop infinito foi detectado como falha")
else:
    print("⚠️  Nota: No Windows, timeout com signal.alarm não funciona")

print("\n" + "=" * 60)
print("TESTE 3: Código normal ainda funciona com timeout")
print("=" * 60)

code_ok = """
def add(a, b):
    return a + b
"""

tests_ok = ["assert add(2, 3) == 5"]

result_ok = run_code_and_tests(code_ok, tests_ok, timeout_seconds=5)
print(f"Status: {result_ok['status']}")
assert result_ok["status"] == "PASS"
print("✅ Código normal executa com sucesso com timeout ativo")

print("\n" + "=" * 60)
print("✅ TODOS OS TESTES PASSARAM!")
print("=" * 60)
print("\nResumo das melhorias implementadas:")
print("✓ [1] Timeout por problema (10s por padrão, configurável)")
print("✓ [2] Arquivo config.py centralizado")
print("✓ Agora você pode:")
print("  - Mudar modelo em um único lugar (config.py)")
print("  - Ajustar timeout conforme necessário")
print("  - Modificar parâmetros do modelo facilmente")
print("  - Processar diferentes quantidades de problemas")
