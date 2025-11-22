from typing import List
from perfil import Perfil
from repo import PerfilRepo
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()



AI_KEY = os.getenv("GEMINI_API_KEY")



class CarreiraApp:
    """Sistema de Orientação Profissional Inteligente usando AI Studio."""

    def __init__(self):
        self.repo = PerfilRepo()

    def _get_all(self) -> List[Perfil]:
        return self.repo.load_perfis()

    def add_perfil(self):
        print("\n=== Criar Novo Perfil ===")
        nome = input("Nome da pessoa: ").strip()
        competencias = {}

        print("Adicione competências (digite 'fim' para parar):")
        while True:
            nome_comp = input("Competência: ").strip()
            if nome_comp.lower() == "fim":
                break

            try:
                nivel = int(input(f"Nível de {nome_comp} (0-10): "))
                if 0 <= nivel <= 10:
                    competencias[nome_comp] = nivel
                else:
                    print("⚠️ Digite um valor entre 0 e 10.")
            except ValueError:
                print("⚠️ Insira um número válido.")

        perfil = Perfil(nome, competencias)
        self.repo.create(perfil)
        print("\n✅ Perfil adicionado com sucesso!\n")

    def list_perfis(self):
        perfis = self._get_all()
        if not perfis:
            print("\n❌ Nenhum perfil encontrado.\n")
            return

        print("\n=== Perfis Cadastrados ===")
        for i, p in enumerate(perfis, start=1):
            print(f"{i}. {p.nome} (criado em {p.criado_em})")
            for c, n in p.competencias.items():
                print(f"   - {c}: {n}/10")
            print()

    def search_perfil(self):
        perfis = self._get_all()
        termo = input("Digite o nome para buscar: ").strip().lower()
        encontrados = [p for p in perfis if termo in p.nome.lower()]

        if not encontrados:
            print(f"\n🔍 Nenhum perfil encontrado para '{termo}'.\n")
            return

        print("\n=== Resultados da Busca ===")
        for p in encontrados:
            print(f"Nome: {p.nome}")
            for c, n in p.competencias.items():
                print(f"  - {c}: {n}/10")
            print(f"  Criado em: {p.criado_em}\n")



    def recomendar_carreira(self):
        perfis = self._get_all()
        if not perfis:
            print("\n❌ Nenhum perfil cadastrado.\n")
            return

        nome = input("Digite o nome do usuário: ").strip()
        perfil = next((p for p in perfis if p.nome.lower() == nome.lower()), None)

        if not perfil:
            print(f"\n⚠️ Usuário '{nome}' não encontrado.\n")
            return

        competencias = perfil.competencias
        if not competencias:
            print(f"\n⚠️ O perfil '{perfil.nome}' ainda não possui competências cadastradas.\n")
            return

        competencias_texto = ", ".join([f"{c} ({n}/10)" for c, n in competencias.items()])

        prompt = f"""
Você é um orientador profissional do futuro.

Com base nas seguintes competências do usuário:
{competencias_texto}

Analise e gere uma recomendação personalizada contendo:
1. Áreas profissionais que se encaixam nesse perfil.
2. O que essa pessoa pode seguir profissionalmente.
3. Sugestões detalhadas de estudos e práticas para evoluir.
4. Um incentivo final.

A resposta deve ser natural, em português, como uma conversa com mentor real.
"""

        print(f"\n Gerando recomendação inteligente para {perfil.nome}\n")


        # try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        recomendacao = response.text
        print(f"💬 Recomendação de carreira para {perfil.nome}:\n")
        print(recomendacao)
        print("\n✅ Análise concluída com sucesso!\n")

        # except Exception as e:
            # print(f"\n❌ Erro ao gerar recomendação com IA: {e}te\n")





    def print_menu(self):
        print("\n=== Sistema de Orientação Profissional com AI Studio ===")
        print("[1] Criar novo perfil")
        print("[2] Listar perfis")
        print("[3] Buscar perfil")
        print("[4] Gerar recomendação de carreira com IA 🤖")
        print("[0] Sair")



    def main(self):
        while True:
            self.print_menu()
            op = input("Escolha: ").strip()
            if op == "1":
                self.add_perfil()
            elif op == "2":
                self.list_perfis()
            elif op == "3":
                self.search_perfil()
            elif op == "4":
                self.recomendar_carreira()
            elif op == "0":
                print("Até mais! 👋")
                break
            else:
                print("❌ Opção inválida, tente novamente.")


if __name__ == "__main__":
    app = CarreiraApp()
    app.main()