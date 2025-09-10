import tkinter as tk
from tkinter import messagebox, simpledialog
from models.gerenciador import GerenciadorDeTarefas

class GUI:
    """
    Camada de apresentação (Tkinter).
    Atributos principais:
        entrada: campo de texto para digitar tarefas.
        lista: listbox que exibe as tarefas.
        botoes: botões de ação (adicionar, concluir, remover, editar, salvar, carregar).
    Métodos principais:
        atualizar_lista(): reflete no Listbox o estado atual das tarefas.
        vincular_eventos(): define atalhos e duplo clique para edição.
    """
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("To-Do List (Tkinter)")
        self.root.geometry("520x450")

        self.ger = GerenciadorDeTarefas()

        # ---- Widgets ----
        self.entrada = tk.Entry(self.root, width=48)
        self.entrada.pack(pady=8)

        btns = tk.Frame(self.root)
        btns.pack()

        self.btn_add = tk.Button(btns, text="Adicionar", width=12, command=self.adicionar)
        self.btn_done = tk.Button(btns, text="Concluir", width=12, command=self.concluir)
        self.btn_del = tk.Button(btns, text="Remover", width=12, command=self.remover)
        self.btn_edit = tk.Button(btns, text="Editar", width=12, command=self.editar)
        self.btn_save = tk.Button(btns, text="Salvar", width=12, command=self.salvar)
        self.btn_load = tk.Button(btns, text="Carregar", width=12, command=self.carregar)

        for i, b in enumerate([self.btn_add, self.btn_done, self.btn_del, self.btn_edit, self.btn_save, self.btn_load]):
            b.grid(row=0, column=i, padx=4, pady=6)

        self.lista = tk.Listbox(self.root, width=70, height=16)
        self.lista.pack(padx=8, pady=8)

        self.vincular_eventos()
        self.atualizar_lista()

    # ---- UI helpers ----
    def atualizar_lista(self):
        self.lista.delete(0, tk.END)
        for t in self.ger.listar():
            self.lista.insert(tk.END, str(t))

    def vincular_eventos(self):
        self.root.bind("<Return>", lambda e: self.adicionar())
        self.lista.bind("<Double-Button-1>", lambda e: self.editar())

    # ---- Handlers ----
    def adicionar(self):
        texto = self.entrada.get()
        if not texto.strip():
            messagebox.showwarning("Aviso", "Digite uma tarefa.")
            return
        self.ger.adicionar(texto)
        self.entrada.delete(0, tk.END)
        self.atualizar_lista()

    def concluir(self):
        sel = self._selecionado()
        if sel is None:
            return
        self.ger.concluir(sel)
        self.atualizar_lista()

    def remover(self):
        sel = self._selecionado()
        if sel is None:
            return
        self.ger.remover(sel)
        self.atualizar_lista()

    def editar(self):
        sel = self._selecionado()
        if sel is None:
            return
        atual = self.ger.listar()[sel].texto
        novo = simpledialog.askstring("Editar tarefa", "Novo texto:", initialvalue=atual, parent=self.root)
        if novo is not None:
            self.ger.editar(sel, novo)
            self.atualizar_lista()

    def salvar(self):
        self.ger.salvar_em_arquivo()
        messagebox.showinfo("Salvar", "Tarefas salvas em 'tarefas.json'.")

    def carregar(self):
        self.ger.carregar_do_arquivo()
        self.atualizar_lista()
        messagebox.showinfo("Carregar", "Tarefas carregadas (se arquivo existir).")

    def _selecionado(self):
        try:
            return self.lista.curselection()[0]
        except IndexError:
            messagebox.showwarning("Aviso", "Selecione uma tarefa.")
            return None
