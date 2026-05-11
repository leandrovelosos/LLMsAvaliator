# MBPP Benchmark - Documentação Completa

## 📋 Visão Geral

Projeto de benchmark para avaliar código Python gerado por LLMs (Large Language Models) usando o dataset **MBPP** (Mostly Basic Programming Problems).

## ✨ Features Implementadas

### ✅ Tier 1 - Críticas (Implementadas)

| Melhoria                        | Descrição                                  | Status   |
| ------------------------------- | ------------------------------------------ | -------- |
| **[1] Timeout**                 | Detecta loops infinitos com timeout de 10s | ✅ Pronto |
| **[2] Config.py**               | Configuração centralizada e reutilizável   | ✅ Pronto |
| **[3] Validação de Sintaxe**    | Detecta erros de sintaxe com `ast.parse`   | ✅ Pronto |
| **[6] Type Hints + Docstrings** | Código profissional e documentado          | ✅ Pronto |

### ✅ Tier 2 - Médias (Implementadas)

| Melhoria                      | Descrição                                 | Status   |
| ----------------------------- | ----------------------------------------- | -------- |
| **[4] Checkpoint**            | Recuperação de falhas, retoma de execução | ✅ Pronto |
| **[5] Análise de Erros**      | Distribuição de erros por tipo            | ✅ Pronto |
| **[7] Logging**               | Logs estruturados em arquivo              | ✅ Pronto |
| **[8] Comparação de Modelos** | Script para comparar resultados           | ✅ Pronto |

---

## 🚀 Como Usar

### 1️⃣ Configuração Básica

Edite `config.py` para ajustar parâmetros:

```python
# Qual modelo usar
MODEL_NAME = "deepseek-r1:latest"

# Quantos problemas testar (10, 100, 1000)
NUM_PROBLEMS = 10

# Timeout por problema em segundos
TIMEOUT_SECONDS = 10

# Salvar checkpoint a cada N problemas
CHECKPOINT_INTERVAL = 5
```

### 2️⃣ Executar Benchmark

```bash
python main.py
```

**O que acontece:**
1. ✅ Carrega dataset MBPP
2. ✅ Tenta carregar checkpoint anterior (retoma de falhas)
3. ✅ Gera código com LLM
4. ✅ Valida sintaxe com `ast.parse`
5. ✅ Executa com timeout
6. ✅ Salva checkpoint a cada N problemas
7. ✅ Imprime análise de erros
8. ✅ Salva resultados em JSON

**Output esperado:**

```
Carregando MBPP...

============================================================
PROBLEMA 0
============================================================

Enunciado: [descrição do problema]

Gerando código...

🔍 Validando sintaxe...

Código gerado:
def example_function(...):
    ...

Resultado:
PASS

📊 Checkpoint salvo em: checkpoints/deepseek-r1_latest_5_2026-05-11_14-30-45.json

======================
ANÁLISE DE ERROS
======================
TimeoutError: 2
SyntaxError: 1
function_not_found: 1

======================
RESULTADO FINAL
======================
Total: 10
Passou: 6
Acurácia: 60.00%
```

### 3️⃣ Comparar Modelos

```bash
python compare_models.py
```

**Output:**

```
====================================================================================================
COMPARAÇÃO ENTRE MODELOS
====================================================================================================
│ Modelo             │ Acurácia │ Passou/Total │ Tempo Médio │ Tempo Total │ Linhas Médias │
├────────────────────┼──────────┼──────────────┼─────────────┼─────────────┼───────────────┤
│ deepseek-r1_latest │ 85.00%   │ 85/100       │ 2.34s       │ 234.5s      │ 15.2          │
│ mistral_latest     │ 78.00%   │ 78/100       │ 1.89s       │ 189.0s      │ 12.8          │
│ llama2_latest      │ 71.00%   │ 71/100       │ 1.56s       │ 156.0s      │ 11.5          │
════════════════════════════════════════════════════════════════════════════════════════════════

🏆 Melhor modelo: deepseek-r1_latest (85.00%)

✅ Comparação exportada para: model_comparison.json
```

### 4️⃣ Acessar Logs

Os logs são salvos em `logs/benchmark_*.log`:

```bash
cat logs/benchmark_2026-05-11_14-30-45.log
```

---

## 📁 Estrutura de Diretórios

```
MBPP/
├── main.py                  # Script principal
├── config.py               # Configuração centralizada
├── agent.py                # Geração de código (Ollama)
├── parser.py               # Limpeza e validação de código
├── evaluator.py            # Execução com timeout
├── metrics.py              # Cálculo de métricas
├── checkpoint.py           # Sistema de checkpoint
├── logger.py               # Logging estruturado
├── compare_models.py       # Comparação entre modelos
├── IMPROVEMENTS.md         # Documentação de melhorias
├── README.md               # Este arquivo
│
├── results/                # Resultados por modelo
│   └── deepseek-r1_latest/
│       ├── generated/      # Código gerado (.py)
│       └── metrics/        # Resultados (JSON)
│
├── checkpoints/            # Checkpoints de recuperação
└── logs/                   # Logs de execução
```

---

## 🔧 Arquitetura

### main.py - Pipeline Principal

```python
for cada problema:
    1. Gera código com LLM (agent.py)
    2. Limpa código (parser.py)
    3. Valida sintaxe (parser.validate_syntax)
    4. Valida função (parser.validate_function_presence)
    5. Executa com timeout (evaluator.run_code_and_tests)
    6. Salva resultado
    7. [A cada N problemas] Salva checkpoint
    
Ao final:
    8. Calcula métricas globais
    9. Analisa distribuição de erros
    10. Salva resultados em JSON
```

### Fluxo de Checkpoint

```
Execução 1:      Execução 2:
Problema 0-4    Problema 0-4 (carregado)
[FALHA]         Problema 5-9
Salva CP 1      Completa

Checkpoint.json:
- Resultados dos problemas 0-4
- Timestamp
- Status de execução
```

### Análise de Erros

```json
"error_distribution": {
    "TimeoutError": 3,
    "SyntaxError": 2,
    "AssertionError": 4,
    "function_not_found": 1
}
```

---

## 📊 Variáveis de Resultado

Cada resultado contém:

```json
{
    "task_id": 0,
    "passed": true,
    "error_type": null,
    "error_message": null,
    "execution_time": 2.34,
    "loc": 15,
    "prompt": "Write a function...",
    "tests_count": 5
}
```

---

## 🛠️ Troubleshooting

### ❌ Erro: `ollama.ResponseError`

**Problema:** Ollama não está rodando  
**Solução:**
```bash
ollama serve  # Em outro terminal
# Ou
ollama run deepseek-r1:latest
```

### ❌ Erro: `FileNotFoundError: datasets`

**Problema:** Dependência não instalada  
**Solução:**
```bash
pip install datasets ollama
```

### ❌ Arquivo corrompido no checkpoint

**Problema:** Checkpoint inválido impede execução  
**Solução:**
```bash
rm checkpoints/deepseek-r1_latest_*.json  # Remove checkpoints
python main.py  # Reinicia do zero
```

---

## 📈 Próximas Melhorias (Tier 3)

- [ ] **[9] Relatório HTML** - Dashboard interativo com gráficos
- [ ] **[10] Paralelização** - Executar múltiplos problemas em paralelo
- [ ] **[11] Cache SQLite** - Evitar reprocessamento

---

## 📝 Convenções de Código

- **Type hints:** Obrigatórios em todas as funções
- **Docstrings:** Padrão Google (3 linhas min)
- **Logging:** Usar `logger` do módulo `logger.py`
- **Erros:** Usar `error_type` padronizado (TimeoutError, SyntaxError, etc)

---

## 📄 Licença

MIT

---

**Última atualização:** 11 de maio de 2026
