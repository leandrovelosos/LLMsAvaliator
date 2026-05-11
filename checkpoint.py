"""Sistema de checkpoint para recuperação de falhas"""

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime


class CheckpointManager:
    """Gerencia checkpoints para retomar execução interrompida."""
    
    def __init__(self, checkpoint_dir: str = "checkpoints"):
        """Inicializa gerenciador de checkpoints.
        
        Args:
            checkpoint_dir: Diretório para armazenar checkpoints
        """
        self.checkpoint_dir = checkpoint_dir
        os.makedirs(checkpoint_dir, exist_ok=True)
    
    def save_checkpoint(
        self, 
        results: List[Dict[str, Any]], 
        model_name: str,
        completed_problems: int
    ) -> str:
        """Salva checkpoint com resultados parciais.
        
        Args:
            results: Lista de resultados até agora
            model_name: Nome do modelo (para nomear arquivo)
            completed_problems: Número de problemas completados
            
        Returns:
            Caminho do arquivo checkpoint criado
        """
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        checkpoint_file = os.path.join(
            self.checkpoint_dir, 
            f"{model_name}_{completed_problems}_{timestamp}.json"
        )
        
        checkpoint_data = {
            "timestamp": timestamp,
            "completed_problems": completed_problems,
            "total_results": len(results),
            "results": results
        }
        
        with open(checkpoint_file, "w", encoding="utf-8") as f:
            json.dump(checkpoint_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Checkpoint salvo em: {checkpoint_file}")
        return checkpoint_file
    
    def load_latest_checkpoint(self, model_name: str) -> Optional[Dict[str, Any]]:
        """Carrega o checkpoint mais recente para um modelo.
        
        Args:
            model_name: Nome do modelo
            
        Returns:
            Dados do checkpoint ou None se não existir
        """
        checkpoint_files = [
            f for f in os.listdir(self.checkpoint_dir)
            if f.startswith(model_name) and f.endswith(".json")
        ]
        
        if not checkpoint_files:
            return None
        
        # Ordena por timestamp (mais recente primeiro)
        checkpoint_files.sort(reverse=True)
        latest_file = os.path.join(self.checkpoint_dir, checkpoint_files[0])
        
        with open(latest_file, "r", encoding="utf-8") as f:
            checkpoint_data = json.load(f)
        
        print(f"📂 Checkpoint carregado: {checkpoint_files[0]}")
        return checkpoint_data
    
    def cleanup_old_checkpoints(self, model_name: str, keep_latest: int = 3) -> None:
        """Remove checkpoints antigos, mantendo os N mais recentes.
        
        Args:
            model_name: Nome do modelo
            keep_latest: Número de checkpoints a manter
        """
        checkpoint_files = [
            f for f in os.listdir(self.checkpoint_dir)
            if f.startswith(model_name) and f.endswith(".json")
        ]
        
        if len(checkpoint_files) <= keep_latest:
            return
        
        checkpoint_files.sort(reverse=True)
        files_to_delete = checkpoint_files[keep_latest:]
        
        for f in files_to_delete:
            filepath = os.path.join(self.checkpoint_dir, f)
            os.remove(filepath)
            print(f"🗑️  Checkpoint antigo removido: {f}")
