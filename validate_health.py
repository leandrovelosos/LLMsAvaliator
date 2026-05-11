"""Script de validação e health check do benchmark MBPP"""

import os
import sys
import json
from pathlib import Path
from typing import List, Tuple, Dict, Any


class BenchmarkValidator:
    """Validador completo do benchmark MBPP."""
    
    def __init__(self):
        """Inicializa validador."""
        self.issues: List[str] = []
        self.warnings: List[str] = []
        self.success: List[str] = []
        self.project_root = Path.cwd()
    
    def add_issue(self, msg: str) -> None:
        """Adiciona problema crítico."""
        self.issues.append(f"❌ {msg}")
    
    def add_warning(self, msg: str) -> None:
        """Adiciona aviso."""
        self.warnings.append(f"⚠️  {msg}")
    
    def add_success(self, msg: str) -> None:
        """Adiciona validação bem-sucedida."""
        self.success.append(f"✅ {msg}")
    
    def check_files(self) -> None:
        """Verifica se todos os arquivos necessários existem."""
        print("\n🔍 Verificando arquivos necessários...")
        
        required_files = [
            "main.py",
            "config.py",
            "agent.py",
            "parser.py",
            "evaluator.py",
            "metrics.py",
            "checkpoint.py",
            "logger.py",
            "compare_models.py",
            "visualizer.py",
            "view_graphs.py",
        ]
        
        for file in required_files:
            if os.path.exists(file):
                self.add_success(f"Arquivo encontrado: {file}")
            else:
                self.add_issue(f"Arquivo não encontrado: {file}")
    
    def check_dependencies(self) -> None:
        """Verifica dependências Python."""
        print("🔍 Verificando dependências...")
        
        required_packages = {
            "datasets": "MBPP dataset",
            "ollama": "Integração Ollama",
            "matplotlib": "Gráficos (opcional)",
        }
        
        for package, description in required_packages.items():
            try:
                __import__(package)
                self.add_success(f"Pacote importável: {package} ({description})")
            except ImportError:
                if package == "matplotlib":
                    self.add_warning(f"Pacote não instalado: {package} - Gráficos desabilitados")
                else:
                    self.add_issue(f"Pacote não instalado: {package} ({description})")
    
    def check_directories(self) -> None:
        """Verifica se diretórios necessários existem."""
        print("🔍 Verificando diretórios...")
        
        required_dirs = [
            "results",
            "checkpoints",
            "logs",
            "visualizations",
        ]
        
        for dir_name in required_dirs:
            if os.path.isdir(dir_name):
                self.add_success(f"Diretório existe: {dir_name}")
            else:
                self.add_warning(f"Diretório não encontrado: {dir_name} (será criado ao executar)")
    
    def check_config(self) -> None:
        """Verifica arquivo de configuração."""
        print("🔍 Verificando configuração...")
        
        try:
            from config import (
                MODEL_NAME, MODEL_CONFIG, TIMEOUT_SECONDS,
                NUM_PROBLEMS, RESULTS_BASE_DIR, CHECKPOINT_INTERVAL, VERBOSITY
            )
            
            self.add_success(f"Config carregada: MODEL={MODEL_NAME}")
            self.add_success(f"Config válida: TIMEOUT={TIMEOUT_SECONDS}s, NUM_PROBLEMS={NUM_PROBLEMS}")
            
            # Validações
            if TIMEOUT_SECONDS < 5:
                self.add_warning(f"Timeout muito baixo: {TIMEOUT_SECONDS}s (mínimo: 5s)")
            
            if NUM_PROBLEMS < 1:
                self.add_issue(f"NUM_PROBLEMS deve ser >= 1, encontrado: {NUM_PROBLEMS}")
            
            if CHECKPOINT_INTERVAL < 0:
                self.add_issue(f"CHECKPOINT_INTERVAL deve ser >= 0, encontrado: {CHECKPOINT_INTERVAL}")
            
        except Exception as e:
            self.add_issue(f"Erro ao carregar config.py: {e}")
    
    def check_imports(self) -> None:
        """Verifica se todos os módulos podem ser importados."""
        print("🔍 Verificando importações...")
        
        modules = [
            ("agent", "generate_code"),
            ("parser", "clean_code, validate_syntax"),
            ("evaluator", "run_code_and_tests"),
            ("metrics", "compute_accuracy, analyze_error_distribution"),
            ("checkpoint", "CheckpointManager"),
            ("logger", "BenchmarkLogger"),
            ("compare_models", "ModelComparator"),
            ("visualizer", "BenchmarkVisualizer"),
        ]
        
        for module, items in modules:
            try:
                __import__(module)
                self.add_success(f"Módulo importável: {module}")
            except ImportError as e:
                self.add_issue(f"Erro ao importar {module}: {e}")
    
    def check_results(self) -> None:
        """Verifica resultados de execuções anteriores."""
        print("🔍 Verificando resultados anteriores...")
        
        results_dir = Path("results")
        
        if not results_dir.exists():
            self.add_warning("Nenhum resultado anterior encontrado")
            return
        
        model_dirs = [d for d in results_dir.iterdir() if d.is_dir()]
        
        if not model_dirs:
            self.add_warning("Diretório 'results' vazio - execute benchmark primeiro")
            return
        
        self.add_success(f"Modelos encontrados: {len(model_dirs)}")
        
        for model_dir in model_dirs:
            metrics_dir = model_dir / "metrics"
            generated_dir = model_dir / "generated"
            
            if metrics_dir.exists():
                results_files = list(metrics_dir.glob("results_*.json"))
                if results_files:
                    self.add_success(f"Resultados JSON: {model_dir.name} ({len(results_files)} arquivo(s))")
                    
                    # Validar último resultado
                    latest_file = sorted(results_files)[-1]
                    try:
                        with open(latest_file, "r", encoding="utf-8") as f:
                            data = json.load(f)
                            metrics = data.get("metrics", {})
                            accuracy = metrics.get("accuracy", 0)
                            self.add_success(f"Último resultado: {model_dir.name} = {accuracy:.2f}%")
                    except Exception as e:
                        self.add_issue(f"Erro ao ler {latest_file.name}: {e}")
            
            if generated_dir.exists():
                code_files = list(generated_dir.glob("problem_*.py"))
                if code_files:
                    self.add_success(f"Código gerado: {model_dir.name} ({len(code_files)} arquivo(s))")
    
    def check_ollama(self) -> None:
        """Verifica conexão com Ollama."""
        print("🔍 Verificando Ollama...")
        
        try:
            import ollama
            
            # Tentar listar modelos
            models = ollama.list()
            self.add_success(f"Ollama conectado - modelos encontrados")
            
            # Verificar config
            from config import MODEL_NAME
            
            model_list = [m.model for m in models.models] if hasattr(models, 'models') else []
            
            if MODEL_NAME in model_list:
                self.add_success(f"Modelo configurado disponível: {MODEL_NAME}")
            else:
                self.add_warning(f"Modelo '{MODEL_NAME}' não encontrado localmente")
                self.add_warning(f"  Modelos disponíveis: {', '.join(model_list[:3])}")
                
        except Exception as e:
            self.add_issue(f"Erro ao conectar Ollama: {e}")
            self.add_warning("  Verifique: ollama serve")
    
    def check_visualizations(self) -> None:
        """Verifica se gráficos foram gerados."""
        print("🔍 Verificando visualizações...")
        
        viz_dir = Path("visualizations")
        
        if not viz_dir.exists():
            self.add_warning("Diretório 'visualizations' não existe")
            return
        
        png_files = list(viz_dir.glob("*.png"))
        html_file = viz_dir / "report.html"
        
        if png_files:
            self.add_success(f"Gráficos PNG gerados: {len(png_files)} arquivo(s)")
        else:
            self.add_warning("Nenhum gráfico PNG encontrado - execute visualizer.py")
        
        if html_file.exists():
            self.add_success(f"Relatório HTML gerado")
        else:
            self.add_warning("Relatório HTML não encontrado - execute visualizer.py")
    
    def check_checkpoints(self) -> None:
        """Verifica checkpoints de recuperação."""
        print("🔍 Verificando checkpoints...")
        
        cp_dir = Path("checkpoints")
        
        if not cp_dir.exists():
            self.add_warning("Diretório 'checkpoints' não existe (será criado ao executar)")
            return
        
        cp_files = list(cp_dir.glob("*.json"))
        
        if cp_files:
            self.add_success(f"Checkpoints salvos: {len(cp_files)} arquivo(s)")
        else:
            self.add_warning("Nenhum checkpoint encontrado - execute benchmark e aguarde checkpoint_interval")
    
    def check_logs(self) -> None:
        """Verifica arquivos de log."""
        print("🔍 Verificando logs...")
        
        log_dir = Path("logs")
        
        if not log_dir.exists():
            self.add_warning("Diretório 'logs' não existe (será criado ao executar)")
            return
        
        log_files = list(log_dir.glob("benchmark_*.log"))
        
        if log_files:
            latest_log = sorted(log_files)[-1]
            with open(latest_log, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            self.add_success(f"Logs salvos: {len(log_files)} arquivo(s)")
            self.add_success(f"Último log: {len(lines)} linhas")
        else:
            self.add_warning("Nenhum log encontrado - execute benchmark primeiro")
    
    def validate(self) -> Tuple[bool, int, int]:
        """Executa todas as validações.
        
        Returns:
            Tupla (sucesso, num_issues, num_warnings)
        """
        print("\n" + "=" * 70)
        print("🏥 VALIDADOR DE SAÚDE - MBPP BENCHMARK")
        print("=" * 70)
        
        self.check_files()
        self.check_dependencies()
        self.check_directories()
        self.check_config()
        self.check_imports()
        self.check_results()
        self.check_ollama()
        self.check_visualizations()
        self.check_checkpoints()
        self.check_logs()
        
        return self._print_report()
    
    def _print_report(self) -> Tuple[bool, int, int]:
        """Imprime relatório de validação."""
        print("\n" + "=" * 70)
        print("📋 RELATÓRIO")
        print("=" * 70)
        
        # Sucessos
        if self.success:
            print(f"\n✅ SUCESSOS ({len(self.success)}):")
            for msg in self.success[:10]:  # Primeiros 10
                print(f"  {msg}")
            if len(self.success) > 10:
                print(f"  ... e mais {len(self.success) - 10}")
        
        # Avisos
        if self.warnings:
            print(f"\n⚠️  AVISOS ({len(self.warnings)}):")
            for msg in self.warnings:
                print(f"  {msg}")
        
        # Problemas
        if self.issues:
            print(f"\n❌ PROBLEMAS ({len(self.issues)}):")
            for msg in self.issues:
                print(f"  {msg}")
        
        # Resumo
        print("\n" + "=" * 70)
        status = "✅ BENCHMARK SAUDÁVEL" if not self.issues else "❌ PROBLEMAS ENCONTRADOS"
        print(f"STATUS: {status}")
        print(f"Sucessos: {len(self.success)} | Avisos: {len(self.warnings)} | Problemas: {len(self.issues)}")
        print("=" * 70)
        
        return (len(self.issues) == 0, len(self.issues), len(self.warnings))


def print_health_tips():
    """Imprime dicas de saúde do benchmark."""
    print("\n" + "=" * 70)
    print("💡 DICAS PARA MANTER O BENCHMARK SAUDÁVEL")
    print("=" * 70)
    
    tips = [
        ("Execução Regular", "Execute python main.py regularmente para manter dados frescos"),
        ("Verificação de Config", "Revise config.py periodicamente para garantir parâmetros ideais"),
        ("Limpeza", "Remova checkpoints antigos: rm checkpoints/*.json"),
        ("Backup", "Faça backup de results/ e visualizations/ regularmente"),
        ("Atualização", "Mantenha dependências atualizadas: pip install --upgrade datasets ollama"),
        ("Monitoramento", "Execute este validador frequentemente para detectar problemas cedo"),
    ]
    
    for title, description in tips:
        print(f"\n📌 {title}")
        print(f"   {description}")


def main():
    """Script principal."""
    validator = BenchmarkValidator()
    
    success, issues, warnings = validator.validate()
    
    print_health_tips()
    
    # Recomendações baseadas em status
    print("\n" + "=" * 70)
    print("🚀 PRÓXIMOS PASSOS")
    print("=" * 70)
    
    if issues:
        print("\n⚠️  FIX ISSUES FIRST:")
        print("   1. Resolva os problemas críticos acima")
        print("   2. Execute: python validate_health.py")
        return 1
    
    if warnings:
        print("\n✅ Benchmark está funcionando, mas com avisos")
        print("\n📝 Recomendações:")
        print("   • Instale matplotlib: pip install matplotlib")
        print("   • Execute visualizer.py para gerar gráficos")
        print("   • Verifique Ollama: ollama serve")
    
    print("\n✅ Tudo pronto!")
    print("\n Comandos recomendados:")
    print("   1. python main.py           # Executar benchmark")
    print("   2. python visualizer.py     # Gerar gráficos")
    print("   3. python compare_models.py # Comparar modelos")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
