from pathlib import Path
import json
from typing import List
from perfil import Perfil

class PerfilRepo:
    """
    Gerencia o armazenamento e leitura dos perfis em arquivo JSON.
    """

    def __init__(self, db_filename: str = "perfis.json"):
        self.DATA_DIR = Path(__file__).resolve().parent
        self.DB_PATH = self.DATA_DIR / db_filename
        if not self.DB_PATH.exists():
            self._save_raw([])  # Cria arquivo vazio se não existir

    def _load_raw(self) -> list:
        try:
            return json.loads(self.DB_PATH.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_raw(self, perfis: list):
        self.DB_PATH.write_text(json.dumps(perfis, ensure_ascii=False, indent=2), encoding="utf-8")

    def load_perfis(self) -> List[Perfil]:
        """Carrega e retorna uma lista de objetos Perfil."""
        return [Perfil.from_dict(p) for p in self._load_raw()]

    def create(self, perfil: Perfil):
        """Adiciona um novo perfil e salva no arquivo."""
        todos = self.load_perfis()
        todos.append(perfil)
        self._save_raw([p.to_dict() for p in todos])
