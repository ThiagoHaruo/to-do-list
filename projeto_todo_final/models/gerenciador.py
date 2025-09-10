from models.tarefa import Tarefa
import json, os

class GerenciadorDeTarefas:
    """
    Camada de negócio: mantém a coleção de tarefas e expõe operações CRUD + persistência.
    """
    def __init__(self, caminho_arquivo: str = "tarefas.json"):
        self.lista_de_tarefas: list[Tarefa] = []
        self.caminho_arquivo = caminho_arquivo

    # --- CRUD ---
    def adicionar(self, texto: str) -> None:
        """Adiciona nova tarefa a partir do texto informado."""
        if texto and texto.strip():
            self.lista_de_tarefas.append(Tarefa(texto.strip()))

    def remover(self, indice: int) -> None:
        """Remove a tarefa na posição informada, se existir."""
        if 0 <= indice < len(self.lista_de_tarefas):
            self.lista_de_tarefas.pop(indice)

    def editar(self, indice: int, texto: str) -> None:
        """Edita o texto da tarefa no índice informado."""
        if 0 <= indice < len(self.lista_de_tarefas):
            self.lista_de_tarefas[indice].editar(texto)

    def concluir(self, indice: int) -> None:
        """Marca a tarefa como concluída."""
        if 0 <= indice < len(self.lista_de_tarefas):
            self.lista_de_tarefas[indice].marcar()

    def listar(self) -> list[Tarefa]:
        """Retorna a lista de tarefas (para a UI)."""
        return self.lista_de_tarefas

    # --- Persistência ---
    def salvar_em_arquivo(self) -> None:
        """Salva as tarefas em JSON."""
        dados = [t.to_dict() for t in self.lista_de_tarefas]
        with open(self.caminho_arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)

    def carregar_do_arquivo(self) -> None:
        """Carrega as tarefas de um arquivo JSON, se existir."""
        if not os.path.exists(self.caminho_arquivo):
            return
        with open(self.caminho_arquivo, "r", encoding="utf-8") as f:
            try:
                dados = json.load(f)
            except json.JSONDecodeError:
                dados = []
        self.lista_de_tarefas = [Tarefa.from_dict(d) for d in dados]
