"""Teste unitário das funções principais"""

from parser import clean_code, extract_function_name_from_tests, validate_function_presence
from evaluator import run_code_and_tests
from metrics import compute_accuracy

print("=" * 60)
print("TESTE 1: clean_code()")
print("=" * 60)

# Teste com markdown
code_with_markdown = """```python
def add(a, b):
    return a + b
```"""

cleaned = clean_code(code_with_markdown)
assert "```" not in cleaned
assert "def add" in cleaned
print("✅ Remove markdown corretamente")

print("\n" + "=" * 60)
print("TESTE 2: extract_function_name_from_tests()")
print("=" * 60)

test_str = "assert add(2, 3) == 5"
func_name = extract_function_name_from_tests(test_str)
assert func_name == "add"
print(f"✅ Extrai nome correto: '{func_name}'")

print("\n" + "=" * 60)
print("TESTE 3: validate_function_presence()")
print("=" * 60)

code = "def multiply(x, y):\n    return x * y"
assert validate_function_presence(code, "multiply") == True
assert validate_function_presence(code, "add") == False
print("✅ Valida presença de função corretamente")

print("\n" + "=" * 60)
print("TESTE 4: run_code_and_tests()")
print("=" * 60)

# Código simples que passa
code = """
def add(a, b):
    return a + b
"""

tests = [
    "assert add(2, 3) == 5",
    "assert add(0, 0) == 0",
    "assert add(-1, 1) == 0"
]

result = run_code_and_tests(code, tests)
assert result["status"] == "PASS"
print("✅ Executa código e testes com sucesso")

# Código que falha
code_fail = """
def add(a, b):
    return a + b + 1  # Erro intencional
"""

result_fail = run_code_and_tests(code_fail, tests)
assert result_fail["status"] == "FAIL"
assert result_fail["error_type"] is not None
print("✅ Detecta falhas corretamente")

print("\n" + "=" * 60)
print("TESTE 5: compute_accuracy()")
print("=" * 60)

results = [
    {"task_id": 0, "passed": True},
    {"task_id": 1, "passed": True},
    {"task_id": 2, "passed": False},
]

metrics = compute_accuracy(results)
assert metrics["total"] == 3
assert metrics["passed"] == 2
assert abs(metrics["accuracy"] - 66.67) < 0.1
print(f"✅ Calcula acurácia corretamente: {metrics['accuracy']:.2f}%")

print("\n" + "=" * 60)
print("✅ TODOS OS TESTES PASSARAM!")
print("=" * 60)
