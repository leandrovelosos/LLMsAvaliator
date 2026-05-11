# 📊 Guia de Visualização - MBPP Benchmark

**Última atualização:** 11 de maio de 2026  
**Status:** ✅ Implementado - Gráficos e Relatório HTML

---

## 🎨 O Que É Visualização?

Agora o benchmark gera **gráficos profissionais** e um **relatório HTML interativo** para visualizar os resultados.

Não precisa mais ler números no terminal! 📈

---

## 📊 Tipos de Gráficos

### **1️⃣ Gráfico de Acurácia**

- 📈 Pizza mostrando passou vs falhou
- 📊 Barra com percentual de acurácia
- Exemplo: 40% de acurácia (4 de 10 passaram)

**Arquivo:** `{modelo}_accuracy.png`

### **2️⃣ Distribuição de Erros**

- 📊 Barras mostrando tipos de erro
- 🏷️ Contagem de cada erro
- Exemplo: `function_not_found: 6`, `TimeoutError: 2`

**Arquivo:** `{modelo}_errors.png`

### **3️⃣ Tempo de Execução**

- ⏱️ Barras mostrando tempo por problema
- 🟢 Verde = passou
- 🔴 Vermelho = falhou
- Exemplo: Problema 0 levou 142.37 segundos

**Arquivo:** `{modelo}_times.png`

### **4️⃣ Complexidade do Código**

- 📐 Scatter plot de linhas geradas vs resultado
- 🟢 Verde = passou
- 🔴 Vermelho = falhou
- Exemplo: Problema com 4 linhas passaram

**Arquivo:** `{modelo}_complexity.png`

### **5️⃣ Comparação de Modelos**

- 📊 Barras comparando acurácia entre modelos
- 🏆 Mostra qual modelo é melhor
- Exemplo: `deepseek-coder: 80%`, `deepseek-r1: 40%`

**Arquivo:** `comparison_models.png`

---

## 🚀 Como Usar

### **Opção 1: Automático (Recomendado)**

Ao executar o benchmark, gráficos são gerados automaticamente:

```bash
python main.py
```

**Resultado:**
```
📊 Gerando gráficos...
✅ Gráfico salvo: visualizations/deepseek-r1_latest_accuracy.png
✅ Gráfico salvo: visualizations/deepseek-r1_latest_errors.png
✅ Gráfico salvo: visualizations/deepseek-r1_latest_times.png
✅ Gráfico salvo: visualizations/deepseek-r1_latest_complexity.png
✅ Relatório HTML salvo em: visualizations/report.html
✅ Gráficos gerados em: visualizations/report.html
```

### **Opção 2: Manual - Menu Interativo**

```bash
python view_graphs.py
```

**Menu:**
```
============================================================
📊 VISUALIZADOR DE RESULTADOS - MBPP BENCHMARK
============================================================

✅ Modelos encontrados (2):
   1. deepseek-coder_latest
   2. deepseek-r1_latest

------------------------------------------------------------
OPÇÕES:
------------------------------------------------------------
1. Gerar gráficos para todos os modelos
2. Gerar gráficos para um modelo específico
3. Gerar apenas o relatório HTML
4. Abrir relatório no navegador
0. Sair
------------------------------------------------------------

Escolha uma opção (0-4): 
```

### **Opção 3: Python - Programático**

```python
from visualizer import BenchmarkVisualizer

visualizer = BenchmarkVisualizer()

# Gerar gráficos para um modelo
visualizer.generate_all_graphs("deepseek-r1_latest")

# Gerar relatório HTML
visualizer.generate_html_report()
```

---

## 📁 Estrutura de Arquivos

```
visualizations/               ← Novo diretório com gráficos
├── deepseek-r1_latest_accuracy.png
├── deepseek-r1_latest_errors.png
├── deepseek-r1_latest_times.png
├── deepseek-r1_latest_complexity.png
├── deepseek-coder_latest_accuracy.png
├── deepseek-coder_latest_errors.png
├── deepseek-coder_latest_times.png
├── deepseek-coder_latest_complexity.png
├── comparison_models.png     ← Comparação entre modelos
└── report.html               ← Relatório interativo
```

---

## 🌐 Relatório HTML

### O Que Contém?

Um arquivo `report.html` elegante com:

- ✨ Design moderno e responsivo
- 📊 Todos os gráficos embutidos
- 📈 Métricas globais por modelo
- 🏆 Comparação entre modelos
- 📱 Funciona em celular/tablet/desktop

### Como Abrir?

**No Windows:**
```bash
start visualizations/report.html
```

**No macOS:**
```bash
open visualizations/report.html
```

**No Linux:**
```bash
xdg-open visualizations/report.html
```

**Ou use a opção 4 do menu:**
```bash
python view_graphs.py  # Digite 4
```

---

## 📊 Exemplo de Saída

### Terminal ao executar `python main.py`:

```
Carregando MBPP...

============================================================
PROBLEMA 0
============================================================
[... processamento ...]

======================
RESULTADO FINAL
======================
Total: 10
Passou: 4
Acurácia: 40.00%

======================
ANÁLISE DE ERROS
======================
function_not_found: 6

📊 Gerando gráficos...
✅ Gráfico salvo: visualizations\deepseek-r1_latest_accuracy.png
✅ Gráfico salvo: visualizations\deepseek-r1_latest_errors.png
✅ Gráfico salvo: visualizations\deepseek-r1_latest_times.png
✅ Gráfico salvo: visualizations\deepseek-r1_latest_complexity.png
📊 Gerando gráfico de comparação...
✅ Gráfico salvo: visualizations\comparison_models.png
✅ Relatório HTML salvo em: visualizations\report.html
✅ Gráficos gerados em: visualizations/report.html

Resultados salvos em: results/deepseek-r1_latest/metrics/results_2026-05-11_09-50-26.json
```

---

## 🔧 Dependências

O visualizador requer **matplotlib**:

```bash
pip install matplotlib
```

**Se não estiver instalado:**
- Os gráficos não serão gerados
- Você verá: `⚠️ Para gerar gráficos, instale matplotlib`
- O benchmark continua funcionando normalmente

---

## 💡 Dicas

### Regenerar Gráficos (sem executar benchmark)

```bash
python visualizer.py
```

Lê dados já existentes em `results/` e gera novos gráficos.

### Comparar Dois Modelos

1. Executar benchmark com modelo 1
2. Mudar `config.py` com modelo 2
3. Executar benchmark com modelo 2
4. Executar `python visualizer.py`

Vai gerar `comparison_models.png` comparando os dois!

---

## ✨ Status Final

✅ Implementado: `visualizer.py`  
✅ Integrado em: `main.py`  
✅ Menu: `view_graphs.py`  
✅ Relatório HTML automático  
✅ 5 tipos de gráficos  
✅ Comparação entre modelos  

---

**Pronto para visualizar seus resultados!** 🎨📊
