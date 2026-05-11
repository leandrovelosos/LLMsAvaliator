# 📐 Arquitetura - MBPP Benchmark v2

## 🏗️ Pipeline Principal (main.py)

```
┌─────────────────────────────────────────────────────────────┐
│                    MBPP Benchmark v2.0                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  Carregar Config │ config.py
                    └──────────────────┘
                              │
                              ▼
                  ┌──────────────────────────┐
                  │  Carregar Checkpoint     │ checkpoint.py
                  │  (se houver)             │
                  └──────────────────────────┘
                              │
                    ┌─────────┴─────────┐
                    │ Para cada problema│
                    └─────────┬─────────┘
                              │
                ┌─────────────┼─────────────┐
                │             │             │
                ▼             ▼             ▼
            ┌────────┐  ┌──────────┐  ┌────────────┐
            │ Gerar  │→ │ Validar  │→ │ Executar   │
            │ Código │  │ Sintaxe  │  │ com        │
            │ (LLM)  │  │(ast.    │  │ Timeout    │
            │agent.py│  │parse)   │  │evaluator.py│
            └────────┘  │parser.py│  │(10s)       │
                        └────┬────┘  └────────────┘
                             │             │
                             ▼             ▼
                        SyntaxError    TimeoutError
                        ❌ Skip       ❌ Skip
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Salvar Resultado    │
                  │  + Registrar Log     │
                  │  logger.py           │
                  └──────────────────────┘
                             │
                    ┌────────┴────────┐
                    │ A cada N        │
                    │ problemas       │
                    └────────┬────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Salvar Checkpoint   │
                  │ checkpoint.py        │
                  └──────────────────────┘
                             │
                    (repete para problema N+1)
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Calcular Métricas   │
                  │  metrics.py          │
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Análise de Erros    │
                  │  (por tipo)          │
                  │  metrics.py          │
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Salvar JSON Final   │
                  │  results/            │
                  └──────────────────────┘
                             │
                             ▼
                  ┌──────────────────────┐
                  │  Imprimir Sumário    │
                  │  Acurácia + Erros    │
                  └──────────────────────┘
```

---

## 🔄 Fluxo de Checkpoint

```
Primeira Execução:            Segunda Execução:
┌──────────────────┐         ┌──────────────────┐
│ Problema 0       │         │ Carregar CP      │
│ Problema 1       │         │ Problemas 0-4    │
│ Problema 2       │         │ ✅ Pulados       │
│ Problema 3       │         │                  │
│ Problema 4       │         │ Problema 5 ✅    │
│ ERRO! Falha ❌   │         │ Problema 6 ✅    │
│ Salva CP [0-4]   │         │ Problema 7 ✅    │
│ SAIR             │         │ Problema 8 ✅    │
└──────────────────┘         │ Problema 9 ✅    │
   ↓ (arquivo)               │ COMPLETO ✅      │
checkpoint_*.json            └──────────────────┘
```

---

## 📊 Análise de Erros

```
Resultados:
┌─────────────────────────┐
│ ✅ Passou: 60           │
│ ❌ Falhou: 40           │
│   ├─ TimeoutError: 15   │
│   ├─ AssertionError: 12 │
│   ├─ SyntaxError: 8     │
│   └─ TypeError: 5       │
└─────────────────────────┘
           │
           ▼
   Análise (metrics.py):
   analyze_error_distribution()
           │
           ▼
   {
     "TimeoutError": 15,
     "AssertionError": 12,
     "SyntaxError": 8,
     "TypeError": 5
   }
           │
           ▼
   print_error_summary()
           │
           ▼
   Console Output:
   ======================
   ANÁLISE DE ERROS
   ======================
   TimeoutError: 15
   AssertionError: 12
   SyntaxError: 8
   TypeError: 5
```

---

## 🏆 Comparação de Modelos

```
Diretório de Resultados:
results/
├── deepseek-r1_latest/
│   ├── generated/
│   └── metrics/results_*.json ──┐
├── mistral_latest/             │
│   ├── generated/              │
│   └── metrics/results_*.json ──┤
└── llama2_latest/              │
    ├── generated/              │
    └── metrics/results_*.json ──┘
                                 │
                                 ▼
                      compare_models.py
                      ModelComparator
                                 │
         ┌───────────────────────┼───────────────────────┐
         │                       │                       │
         ▼                       ▼                       ▼
    Acurácia             Tempo Médio           Linhas Código
    ┌─────────┐         ┌─────────┐          ┌──────────┐
    │deepseek │85.0%    │mistral  │1.89s     │llama2    │11.5
    │mistral  │78.0%    │deepseek │2.34s     │mistral   │12.8
    │llama2   │71.0%    │llama2   │1.56s     │deepseek  │15.2
    └─────────┘         └─────────┘          └──────────┘
         │                                        │
         └────────────────┬───────────────────────┘
                          │
                          ▼
                  RELATÓRIO COMPARATIVO
                (console ou JSON)
```

---

## 🔍 Validação de Sintaxe

```
Código Gerado:
─────────────────────────────
def example(n):
    if n < 0:
        return False
    # SyntaxError aqui! ❌
─────────────────────────────
         │
         ▼
    ast.parse(code)
         │
    ┌────┴────┐
    │          │
    ▼          ▼
   ✅        ❌
 Válido    Inválido
   │         │
   │         ▼
   │    "SyntaxError na linha 4:
   │     ('(', was never closed)"
   │         │
   ▼         ▼
Executar   Pular
 com       Erro
Timeout    Registrado
```

---

## 📝 Logging Structure

```
Execução:
─────────────────────────────
python main.py
─────────────────────────────
         │
         ▼
    logger.info("Iniciando")
    logger.problem_start(0, "foo")
    
    [executar]
    
    logger.problem_end(0, True)
    logger.info("Salvando checkpoint")
         │
         ▼
    logs/benchmark_2026-05-11_14-30.log
    ─────────────────────────────────────
    2026-05-11 14:30:45 - MBPP - INFO -
    START_PROBLEM | ID=0 | FUNCTION=foo
    
    2026-05-11 14:30:47 - MBPP - INFO -
    END_PROBLEM | ID=0 | STATUS=PASS
    
    2026-05-11 14:30:48 - MBPP - INFO -
    Salvando checkpoint
    ─────────────────────────────────────
```

---

## 🔧 Type Hints & Docstrings

```
Antes:
──────────────────────────
def validate_syntax(code):
    return True
──────────────────────────

Depois:
──────────────────────────
def validate_syntax(code: str) 
    -> Tuple[bool, Optional[str]]:
    """Valida sintaxe Python.
    
    Detecta erros de sintaxe com
    ast.parse().
    
    Args:
        code: Código Python
        
    Returns:
        Tupla (válido, erro)
    """
    return True, None
──────────────────────────
         │
         ▼
    IDE autocomplete ✨
    Type checking ✓
    Documentação automática 📚
```

---

## 📊 Fluxo de Dados

```
LLM (Ollama)
     ↓
agent.generate_code()
     ↓
parser.clean_code()
     ↓
parser.validate_syntax() ← [3] Validação
     ├─ SyntaxError? → Pular
     └─ OK? ↓
     
evaluator.run_code_and_tests() ← [1] Timeout
     ├─ TimeoutError? → Falha
     ├─ ExecutionError? → Falha
     └─ OK? ↓
     
result {
  task_id, passed, error_type,
  error_message, execution_time,
  loc, prompt, tests_count
}
     ↓
results[] (lista de resultados)
     ├─ [4] Salvar Checkpoint ← CheckpointManager
     └─ [7] Registrar Log ← BenchmarkLogger
     
metrics.compute_accuracy()
results[] → {'total', 'passed', 'accuracy'}
     
[5] analyze_error_distribution()
results[] → error_dist {'TimeoutError': N, ...}
     
[8] ModelComparator
results/model*/ → comparison JSON
```

---

## 🎯 Decisão: Qual Feature Usar?

```
Você quer...                    Use...
──────────────────────────────────────────────────
Evitar travamentos?          [1] Timeout ✅
Mudar configurações?         [2] Config.py ✅
Descobrir erros rápido?      [3] Validação ✅
Não perder progresso?        [4] Checkpoint ✅
Entender falhas?             [5] Análise ✅
Código profissional?         [6] Type Hints ✅
Debug fácil?                 [7] Logging ✅
Qual modelo é melhor?        [8] Comparador ✅
```

---

**Gerado em:** 11 de maio de 2026
