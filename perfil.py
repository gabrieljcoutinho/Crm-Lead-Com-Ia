from datetime import date
from typing import Dict

class Perfil:
    """
    Representa um perfil profissional com suas competências e data de criação.
    """

    def __init__(self, nome: str, competencias: Dict[str, int], criado_em: str = None):
        self.nome = nome
        self.competencias = competencias
        self.criado_em = criado_em if criado_em else date.today().strftime("%d/%m/%Y")

    def to_dict(self) -> Dict:
        """Converte o perfil em dicionário para salvar em JSON."""
        return {
            "nome": self.nome,
            "competencias": self.competencias,
            "criado_em": self.criado_em
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Perfil":
        """Cria um objeto Perfil a partir de um dicionário."""
        return cls(
            nome=data.get("nome", "Sem Nome"),
            competencias=data.get("competencias", {}),
            criado_em=data.get("criado_em")
        )
