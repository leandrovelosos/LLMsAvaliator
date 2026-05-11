# ⚡ Guia Rápido - MBPP Benchmark

**Última atualização:** 11 de maio de 2026

---

## 🚀 Iniciar em 3 passos

### 1️⃣ Configure (opcional)

```bash
# Edite config.py se quiser mudar algo
nano config.py
```

**Variáveis importantes:**
```python
MODEL_NAME = "deepseek-r1:latest"      # Qual modelo usar
NUM_PROBLEMS = 10                      # Quantos problemas testar
TIMEOUT_SECONDS = 10                   # Timeout em segundos
CHECKPOINT_INTERVAL = 5                # Salvar checkpoint a cada N
```

### 2️⃣ Execute

```bash
python main.py
```

**Saída esperada:**
```
Carregando MBPP...

============================================================
PROBLEMA 0
============================================================

Enunciado: [descrição do problema]
...
🔍 Validando sintaxe...
Resultado: PASS

✅ Checkpoint salvo em: checkpoints/deepseek-r1_latest_5_2026-05-11_14-30-45.json

======================
ANÁLISE DE ERROS
======================
[sem erros se tudo OK]

======================
RESULTADO FINAL
======================
Total: 10
Passou: 6
Acurácia: 60.00%

Resultados salvos em: results/deepseek-r1_latest/metrics/results_2026-05-11_14-30-45.json
```

### 3️⃣ Analise

```bash
# Ver comparação entre modelos
python compare_models.py

# Ver logs
cat logs/benchmark_2026-05-11_14-30-45.log
```

---

## 📊 Estrutura de Resultados

```
results/
└── deepseek-r1_latest/
    ├── generated/           # Código gerado (.py)
    │   ├── problem_0.py
    │   ├── problem_1.py
    │   └── ...
    └── metrics/             # Resultados e análises (JSON)
        ├── results_2026-05-11_14-30-45.json
        └── results_2026-05-11_15-45-30.json

checkpoints/                 # Recuperação de falhas
├── deepseek-r1_latest_5_2026-05-11_14-30-45.json
└── deepseek-r1_latest_10_2026-05-11_14-45-20.json

logs/                        # Arquivo de log
└── benchmark_2026-05-11_14-30-45.log
```

---

## 🔧 Troubleshooting

### ❌ `ConnectionError: Ollama não respondeu`

**Solução:**
```bash
# Terminal 1: Inicie Ollama
ollama serve

# Terminal 2: Execute o benchmark
python main.py
```

### ❌ `FileNotFoundError: datasets not found`

**Solução:**
```bash
pip install datasets ollama
```

### ❌ Execução anterior foi interrompida

**Solução (automática):**
```bash
python main.py  # Retoma de onde parou
```

**Solução (manual - recomeçar do zero):**
```bash
rm checkpoints/deepseek-r1_latest_*.json
python main.py
```

---

## 📈 Exemplo de Resultado JSON

```json
{
    "model": "deepseek-r1:latest",
    "timestamp": "2026-05-11_14-30-45",
    "metrics": {
        "total": 10,
        "passed": 6,
        "accuracy": 60.0
    },
    "error_distribution": {
        "TimeoutError": 2,
        "SyntaxError": 1,
        "AssertionError": 1
    },
    "results": [
        {
            "task_id": 0,
            "passed": true,
            "error_type": null,
            "error_message": null,
            "execution_time": 2.34,
            "loc": 15,
            "prompt": "Implemente uma função...",
            "tests_count": 5
        },
        ...
    ]
}
```

---

## 🎯 Comparação Rápida

```bash
# Testar múltiplos modelos (em sequência):
python main.py  # Configure para "deepseek-r1:latest"
# Depois:
# Edite config.py e mude MODEL_NAME = "mistral:latest"
python main.py
# Depois:
# Edite config.py e mude MODEL_NAME = "llama2:latest"  
python main.py

# Ao final, compare:
python compare_models.py
```

---

## ⚡ Dicas de Performance

### Aumentar velocidade:
```python
# config.py
NUM_PROBLEMS = 10          # Testar menos problemas
TIMEOUT_SECONDS = 5        # Timeout mais curto
CHECKPOINT_INTERVAL = 100  # Menos checkpoints
```

### Aumentar confiabilidade:
```python
# config.py
NUM_PROBLEMS = 1000        # Testar mais problemas
TIMEOUT_SECONDS = 30       # Timeout mais longo
CHECKPOINT_INTERVAL = 10   # Checkpoint mais frequente
```

---

## 📝 Features Implementadas

✅ [1] Timeout - Evita travamentos  
✅ [2] Config.py - Fácil reutilizar  
✅ [3] Validação de Sintaxe - Economia de tempo  
✅ [4] Checkpoint - Recuperação de falhas  
✅ [5] Análise de Erros - Identifica padrões  
✅ [6] Type Hints - Código profissional  
✅ [7] Logging - Debug mais fácil  
✅ [8] Comparação Modelos - Escolhe melhor  

---

## 📚 Referência Completa

Veja [README.md](README.md) para documentação detalhada.  
Veja [IMPROVEMENTS.md](IMPROVEMENTS.md) para detalhes técnicos.  
Veja [STATUS_FINAL.md](STATUS_FINAL.md) para status de implementação.

---

**Pronto para começar?** Execute: `python main.py` 🚀
