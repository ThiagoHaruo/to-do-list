class Tarefa:
    """
    Representa uma tarefa.
    Atributos:
        texto (str): descrição da tarefa.
        concluida (bool): status da tarefa.
    Métodos:
        marcar(): define como concluída.
        editar(novo_texto): altera o texto.
    """
    def __init__(self, texto: str):
        self.texto: str = texto
        self.concluida: bool = False

    def marcar(self) -> None:
        """Marca a tarefa como concluída."""
        self.concluida = True

    def editar(self, novo_texto: str) -> None:
        """Atualiza o texto da tarefa."""
        if novo_texto and novo_texto.strip():
            self.texto = novo_texto.strip()

    def to_dict(self) -> dict:
        """Serializa a tarefa para persistência em JSON."""
        return {"texto": self.texto, "concluida": self.concluida}

    @staticmethod
    def from_dict(data: dict) -> "Tarefa":
        """Cria uma tarefa a partir de um dicionário (persistência)."""
        t = Tarefa(data.get("texto", ""))
        t.concluida = bool(data.get("concluida", False))
        return t

    def __str__(self) -> str:
        status = "✔️" if self.concluida else "❌"
        return f"{status} {self.texto}"
