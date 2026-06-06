import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import moedas
import prospectores
import talentos
from rota import BASE_ICARUS, listar_perfis, normalizar_caminho


class IcarusEditor(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Icarus - Editor")
        self.geometry("1180x760")
        self.minsize(1020, 640)

        self.perfis = []
        self.caminho_base_atual = normalizar_caminho(BASE_ICARUS)
        self.perfil_atual = None
        self.dados_moedas = None
        self.dados_chars = None
        self.personagens = []
        self.personagem_atual = None
        self.moeda_selecionada = None

        self.configure(bg="#101418")
        self._configurar_estilos()
        self._montar_layout()
        self.after(250, self.procurar_caminho)

    def _configurar_estilos(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure("Root.TFrame", background="#101418")
        style.configure("Sidebar.TFrame", background="#151b22")
        style.configure("Panel.TFrame", background="#1b232c")
        style.configure("Content.TFrame", background="#101418")
        style.configure("Card.TFrame", background="#202a34")
        style.configure("Title.TLabel", background="#101418", foreground="#eef4f8", font=("Segoe UI Semibold", 24))
        style.configure("Subtitle.TLabel", background="#101418", foreground="#aebcc7", font=("Segoe UI", 11))
        style.configure("SidebarTitle.TLabel", background="#151b22", foreground="#eef4f8", font=("Segoe UI Semibold", 15))
        style.configure("SidebarText.TLabel", background="#151b22", foreground="#90a0ad", font=("Segoe UI", 9))
        style.configure("CardTitle.TLabel", background="#202a34", foreground="#eef4f8", font=("Segoe UI Semibold", 14))
        style.configure("CardText.TLabel", background="#202a34", foreground="#b9c6d0", font=("Segoe UI", 10))
        style.configure("Value.TLabel", background="#202a34", foreground="#ffffff", font=("Segoe UI Semibold", 18))
        style.configure("Nav.TButton", font=("Segoe UI Semibold", 10), padding=(14, 12), anchor="w")
        style.configure("Action.TButton", font=("Segoe UI Semibold", 10), padding=(12, 10))
        style.configure("Danger.TButton", font=("Segoe UI Semibold", 10), padding=(12, 10))
        style.configure("TCombobox", fieldbackground="#202a34", background="#202a34", foreground="#eef4f8")
        style.configure("Treeview", background="#182029", foreground="#e6edf3", fieldbackground="#182029", rowheight=34)
        style.configure("Treeview.Heading", background="#25313d", foreground="#eef4f8", font=("Segoe UI Semibold", 10))

    def _montar_layout(self):
        root = ttk.Frame(self, style="Root.TFrame")
        root.pack(fill="both", expand=True)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(0, weight=1)

        sidebar = ttk.Frame(root, style="Sidebar.TFrame", padding=20)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.rowconfigure(8, weight=1)

        ttk.Label(sidebar, text="Icarus Editor", style="SidebarTitle.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(sidebar, text="Feito por VNXXRZ", style="SidebarText.TLabel").grid(
            row=1, column=0, sticky="w", pady=(2, 22)
        )

        self.status_busca = ttk.Label(sidebar, text="Procurando caminho...", style="SidebarText.TLabel", wraplength=220)
        self.status_busca.grid(row=2, column=0, sticky="ew", pady=(0, 12))

        self.perfil_var = tk.StringVar()
        self.combo_perfis = ttk.Combobox(sidebar, textvariable=self.perfil_var, state="readonly", width=28)
        self.combo_perfis.grid(row=3, column=0, sticky="ew", pady=(0, 18))
        self.combo_perfis.bind("<<ComboboxSelected>>", self.trocar_perfil)

        ttk.Button(sidebar, text="Selecionar pasta", style="Nav.TButton", command=self.selecionar_pasta).grid(
            row=4, column=0, sticky="ew", pady=4
        )

        ttk.Button(sidebar, text="Alterar Moedas", style="Nav.TButton", command=self.mostrar_moedas).grid(
            row=5, column=0, sticky="ew", pady=4
        )
        ttk.Button(sidebar, text="Configurar Prospectores", style="Nav.TButton", command=self.mostrar_prospectores).grid(
            row=6, column=0, sticky="ew", pady=4
        )

        self.caminho_label = ttk.Label(
            sidebar,
            text=f"Pasta atual:\n{self.caminho_base_atual}",
            style="SidebarText.TLabel",
            wraplength=230,
        )
        self.caminho_label.grid(
            row=9, column=0, sticky="sew"
        )

        self.conteudo = ttk.Frame(root, style="Content.TFrame", padding=28)
        self.conteudo.grid(row=0, column=1, sticky="nsew")
        self.conteudo.columnconfigure(0, weight=1)
        self.conteudo.rowconfigure(1, weight=1)

        self.titulo = ttk.Label(self.conteudo, text="Carregando", style="Title.TLabel")
        self.titulo.grid(row=0, column=0, sticky="w")

        self.area = ttk.Frame(self.conteudo, style="Content.TFrame")
        self.area.grid(row=1, column=0, sticky="nsew", pady=(22, 0))
        self._mostrar_mensagem("Procurando caminho...", "Aguarde enquanto localizo a pasta PlayerData do Icarus.")

    def limpar_area(self):
        for widget in self.area.winfo_children():
            widget.destroy()
        for coluna in range(4):
            self.area.columnconfigure(coluna, weight=0)
        for linha in range(4):
            self.area.rowconfigure(linha, weight=0)
        self.area.columnconfigure(0, weight=1)
        self.area.rowconfigure(0, weight=1)

    def _mostrar_mensagem(self, titulo, texto):
        self.titulo.configure(text=titulo)
        self.limpar_area()
        painel = ttk.Frame(self.area, style="Card.TFrame", padding=28)
        painel.grid(row=0, column=0, sticky="nsew")
        ttk.Label(painel, text=texto, style="CardTitle.TLabel", wraplength=720).pack(anchor="w")

    def procurar_caminho(self):
        self.status_busca.configure(text="Procurando caminho...")
        self.after(650, self.carregar_perfis)

    def carregar_perfis(self):
        self.perfis = listar_perfis(self.caminho_base_atual)
        if not self.perfis:
            self.status_busca.configure(text="Caminho nao encontrado ou nenhum perfil disponivel.")
            self.combo_perfis.configure(values=[])
            self._mostrar_mensagem(
                "Nenhum arquivo encontrado",
                "Nao encontrei Profile.json ou Characters.json nessa pasta. Use Selecionar pasta para escolher o local correto.",
            )
            return

        self.status_busca.configure(text="Arquivo encontrado. Perfil carregado com sucesso.")
        self.combo_perfis.configure(values=[perfil.name for perfil in self.perfis])
        self.combo_perfis.current(0)
        self.perfil_atual = self.perfis[0]
        self.carregar_dados()
        self.mostrar_moedas()

    def trocar_perfil(self, _event=None):
        indice = self.combo_perfis.current()
        if 0 <= indice < len(self.perfis):
            self.perfil_atual = self.perfis[indice]
            self.status_busca.configure(text="Arquivo encontrado. Perfil trocado.")
            self.carregar_dados()
            self.mostrar_moedas()

    def selecionar_pasta(self):
        caminho = filedialog.askdirectory(
            title="Selecione a pasta PlayerData ou a pasta do perfil",
            initialdir=str(self.caminho_base_atual if self.caminho_base_atual.exists() else BASE_ICARUS.parent),
        )
        if not caminho:
            return

        self.caminho_base_atual = normalizar_caminho(caminho)
        self.caminho_label.configure(text=f"Pasta atual:\n{self.caminho_base_atual}")
        self.status_busca.configure(text="Procurando caminho na pasta selecionada...")
        self.carregar_perfis()

    def carregar_dados(self):
        self.dados_moedas = moedas.carregar_dados_perfil(self.perfil_atual)
        self.dados_chars = prospectores.carregar_dados_perfil(self.perfil_atual)
        self.personagens = prospectores.obter_personagens(self.dados_chars)
        self.personagem_atual = self.personagens[0] if self.personagens else None

    def salvar_moedas(self):
        if moedas.salvar_dados_perfil(self.perfil_atual, self.dados_moedas):
            self.status_busca.configure(text="Profile.json salvo.")
            return True
        messagebox.showerror("Erro", "Nao foi possivel salvar Profile.json.")
        return False

    def salvar_personagens(self):
        if prospectores.salvar_dados_perfil(self.perfil_atual, self.dados_chars):
            self.status_busca.configure(text="Characters.json salvo.")
            return True
        messagebox.showerror("Erro", "Nao foi possivel salvar Characters.json.")
        return False

    def mostrar_moedas(self):
        if not self.perfil_atual:
            return

        self.titulo.configure(text="Alterar Moedas")
        self.limpar_area()
        self.area.rowconfigure(1, weight=1)

        cabecalho = ttk.Frame(self.area, style="Content.TFrame")
        cabecalho.grid(row=0, column=0, sticky="ew")
        ttk.Label(
            cabecalho,
            text="Digite o valor desejado e salve. Limite maximo: 9999999.",
            style="Subtitle.TLabel",
        ).pack(anchor="w")

        self.tabela_moedas = ttk.Treeview(self.area, columns=("nome", "codigo", "saldo"), show="headings", height=13)
        self.tabela_moedas.grid(row=1, column=0, sticky="nsew", pady=(18, 12))
        self.tabela_moedas.heading("nome", text="Moeda")
        self.tabela_moedas.heading("codigo", text="Codigo original")
        self.tabela_moedas.heading("saldo", text="Saldo")
        self.tabela_moedas.column("nome", width=260, anchor="w")
        self.tabela_moedas.column("codigo", width=260, anchor="w")
        self.tabela_moedas.column("saldo", width=160, anchor="e")
        self.tabela_moedas.bind("<<TreeviewSelect>>", self.selecionar_moeda)
        self.recarregar_tabela_moedas()

        editor = ttk.Frame(self.area, style="Card.TFrame", padding=16)
        editor.grid(row=2, column=0, sticky="ew")
        editor.columnconfigure(1, weight=1)

        ttk.Label(editor, text="Valor", style="CardText.TLabel").grid(row=0, column=0, sticky="w")
        self.valor_moeda_var = tk.StringVar(value="0")
        self.entrada_moeda = tk.Spinbox(
            editor,
            from_=0,
            to=moedas.LIMITE_MOEDAS,
            textvariable=self.valor_moeda_var,
            width=18,
            bg="#182029",
            fg="#eef4f8",
            insertbackground="#eef4f8",
            relief="flat",
            font=("Segoe UI", 11),
        )
        self.entrada_moeda.grid(row=0, column=1, sticky="w", padx=(12, 16))
        ttk.Button(editor, text="Salvar moeda", style="Action.TButton", command=self.salvar_moeda_atual).grid(
            row=0, column=2, padx=(0, 8)
        )
        ttk.Button(editor, text="Obter todas as moedas", style="Action.TButton", command=self.obter_todas_moedas).grid(
            row=0, column=3
        )
        ttk.Button(editor, text="Resetar moedas", style="Danger.TButton", command=self.confirmar_reset_moedas).grid(
            row=0, column=4, padx=(8, 0)
        )

    def recarregar_tabela_moedas(self):
        for item in self.tabela_moedas.get_children():
            self.tabela_moedas.delete(item)

        for moeda in moedas.obter_moedas(self.dados_moedas):
            self.tabela_moedas.insert("", "end", iid=moeda["codigo"], values=(moeda["nome"], moeda["codigo"], moeda["quantidade"]))

    def selecionar_moeda(self, _event=None):
        selecao = self.tabela_moedas.selection()
        if not selecao:
            return

        self.moeda_selecionada = selecao[0]
        valores = self.tabela_moedas.item(selecao[0], "values")
        self.valor_moeda_var.set(valores[2])

    def salvar_moeda_atual(self):
        if not self.moeda_selecionada:
            messagebox.showwarning("Selecione uma moeda", "Clique em uma moeda da tabela antes de salvar.")
            return

        valor = moedas.limitar_quantidade(self.valor_moeda_var.get())
        self.valor_moeda_var.set(str(valor))
        moedas.atualizar_moeda(self.dados_moedas, self.moeda_selecionada, valor)
        self.salvar_moedas()
        self.recarregar_tabela_moedas()

    def confirmar_reset_moedas(self):
        if not messagebox.askyesno("Resetar moedas", "Tem certeza que deseja zerar todas as moedas?"):
            return

        moedas.resetar_moedas(self.dados_moedas)
        self.salvar_moedas()
        self.recarregar_tabela_moedas()

    def obter_todas_moedas(self):
        adicionadas = moedas.obter_todas_moedas(self.dados_moedas)
        self.salvar_moedas()
        self.recarregar_tabela_moedas()
        messagebox.showinfo("Moedas atualizadas", f"{adicionadas} moedas faltantes foram adicionadas.")

    def mostrar_prospectores(self):
        if not self.perfil_atual:
            return

        self.carregar_dados()
        self.titulo.configure(text="Configurar Prospectores")
        self.limpar_area()
        self.area.columnconfigure(0, weight=0)
        self.area.columnconfigure(1, weight=1)
        self.area.rowconfigure(0, weight=1)

        lista = ttk.Frame(self.area, style="Panel.TFrame", padding=14)
        lista.grid(row=0, column=0, sticky="ns", padx=(0, 18))
        ttk.Label(lista, text="Prospectores", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 12))

        self.lista_personagens = tk.Listbox(
            lista,
            width=32,
            height=24,
            bg="#182029",
            fg="#eef4f8",
            selectbackground="#2f80ed",
            selectforeground="#ffffff",
            highlightthickness=0,
            relief="flat",
            activestyle="none",
            font=("Segoe UI", 10),
        )
        self.lista_personagens.pack(fill="both", expand=True)
        self.lista_personagens.bind("<<ListboxSelect>>", self.selecionar_prospector)

        for personagem in self.personagens:
            self.lista_personagens.insert("end", personagem["nome"])

        self.detalhe = ttk.Frame(self.area, style="Content.TFrame")
        self.detalhe.grid(row=0, column=1, sticky="nsew")
        self.detalhe.columnconfigure(0, weight=1)

        if self.personagens:
            self.lista_personagens.selection_set(0)
            self.personagem_atual = self.personagens[0]
            self.renderizar_detalhe_prospector()
        else:
            ttk.Label(self.detalhe, text="Nenhum prospector encontrado.", style="Subtitle.TLabel").grid(row=0, column=0, sticky="w")

    def selecionar_prospector(self, _event=None):
        selecao = self.lista_personagens.curselection()
        if selecao:
            self.personagem_atual = self.personagens[selecao[0]]
            self.renderizar_detalhe_prospector()

    def renderizar_detalhe_prospector(self):
        for widget in self.detalhe.winfo_children():
            widget.destroy()

        p = self.personagem_atual
        bruto = p["dados_brutos"]

        topo = ttk.Frame(self.detalhe, style="Card.TFrame", padding=22)
        topo.grid(row=0, column=0, sticky="ew")
        topo.columnconfigure(0, weight=1)

        ttk.Label(topo, text=p["nome"], style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Button(topo, text="Talentos", style="Action.TButton", command=self.mostrar_talentos).grid(row=0, column=1, sticky="e")

        controles = ttk.Frame(self.detalhe, style="Card.TFrame", padding=16)
        controles.grid(row=1, column=0, sticky="ew", pady=(18, 0))
        ttk.Label(controles, text="Nivel desejado", style="CardText.TLabel").grid(row=0, column=0, sticky="w")
        self.nivel_var = tk.StringVar(value=str(p["nivel"]))
        tk.Spinbox(
            controles,
            from_=0,
            to=100,
            textvariable=self.nivel_var,
            width=8,
            bg="#182029",
            fg="#eef4f8",
            insertbackground="#eef4f8",
            relief="flat",
            font=("Segoe UI", 11),
        ).grid(row=0, column=1, padx=(12, 10))
        ttk.Button(controles, text="Aplicar nivel", style="Action.TButton", command=self.aplicar_nivel_atual).grid(
            row=0, column=2, padx=(0, 8)
        )
        if bruto.get("IsDead", False):
            ttk.Button(controles, text="Reviver", style="Action.TButton", command=self.reviver_atual).grid(row=0, column=3)

        grade = ttk.Frame(self.detalhe, style="Content.TFrame")
        grade.grid(row=2, column=0, sticky="ew", pady=(18, 0))
        for coluna in range(4):
            grade.columnconfigure(coluna, weight=1)

        valores = [
            ("Nivel", p["nivel"]),
            ("XP Total", p["xp"]),
            ("Pontos de Talento", p["pontos_talento"]),
            ("Pontos de Projeto", p["pontos_projeto"]),
            ("Vida", "Vivo" if p["vivo"] else "Morto"),
            ("Missao", "Abandonado" if p["abandonado"] else "Em andamento / Salvo"),
            ("Mundo atual", p["mundo_atual"]),
            ("Talentos ativos", len(p["talentos"])),
        ]

        for i, (rotulo, valor) in enumerate(valores):
            card = ttk.Frame(grade, style="Card.TFrame", padding=16)
            card.grid(row=i // 4, column=i % 4, sticky="nsew", padx=6, pady=6)
            ttk.Label(card, text=rotulo, style="CardText.TLabel").pack(anchor="w")
            ttk.Label(card, text=str(valor), style="Value.TLabel", wraplength=180).pack(anchor="w", pady=(8, 0))

    def aplicar_nivel_atual(self):
        p = self.personagem_atual
        if not p:
            return

        bruto = prospectores.aplicar_nivel(p["dados_brutos"], self.nivel_var.get())
        prospectores.atualizar_personagem(self.dados_chars, p["indice"], bruto)
        self.salvar_personagens()
        self.recarregar_personagem_por_indice(p["indice"])
        self.renderizar_detalhe_prospector()

    def reviver_atual(self):
        p = self.personagem_atual
        if not p:
            return

        bruto = prospectores.reviver(p["dados_brutos"])
        prospectores.atualizar_personagem(self.dados_chars, p["indice"], bruto)
        self.salvar_personagens()
        self.recarregar_personagem_por_indice(p["indice"])
        self.renderizar_detalhe_prospector()

    def recarregar_personagem_por_indice(self, indice):
        self.personagens = prospectores.obter_personagens(self.dados_chars)
        for personagem in self.personagens:
            if personagem["indice"] == indice:
                self.personagem_atual = personagem
                break

    def mostrar_talentos(self):
        p = self.personagem_atual
        if not p:
            return

        self.titulo.configure(text=f"Talentos - {p['nome']}")
        self.limpar_area()
        self.area.rowconfigure(1, weight=1)

        topo = ttk.Frame(self.area, style="Content.TFrame")
        topo.grid(row=0, column=0, sticky="ew")
        ttk.Button(topo, text="Voltar aos Prospectores", style="Action.TButton", command=self.mostrar_prospectores).pack(
            side="left"
        )
        self.mostrar_desativados_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            topo,
            text="Ver talentos desativados",
            variable=self.mostrar_desativados_var,
            command=self.recarregar_tabela_talentos,
        ).pack(side="left", padx=14)
        ttk.Button(topo, text="Desbloquear todos", style="Action.TButton", command=self.desbloquear_todos_talentos).pack(
            side="left"
        )

        self.tabela_talentos = ttk.Treeview(
            self.area, columns=("status", "categoria", "talento", "rank", "codigo"), show="headings"
        )
        self.tabela_talentos.grid(row=1, column=0, sticky="nsew", pady=(18, 12))
        self.tabela_talentos.heading("status", text="Status")
        self.tabela_talentos.heading("categoria", text="Categoria")
        self.tabela_talentos.heading("talento", text="Talento")
        self.tabela_talentos.heading("rank", text="Rank")
        self.tabela_talentos.heading("codigo", text="Codigo original")
        self.tabela_talentos.column("status", width=100, anchor="center")
        self.tabela_talentos.column("categoria", width=230, anchor="w")
        self.tabela_talentos.column("talento", width=280, anchor="w")
        self.tabela_talentos.column("rank", width=80, anchor="center")
        self.tabela_talentos.column("codigo", width=240, anchor="w")
        self.tabela_talentos.bind("<<TreeviewSelect>>", self.selecionar_talento)

        editor = ttk.Frame(self.area, style="Card.TFrame", padding=16)
        editor.grid(row=2, column=0, sticky="ew")
        ttk.Label(editor, text="Rank", style="CardText.TLabel").grid(row=0, column=0, sticky="w")
        self.rank_var = tk.StringVar(value="1")
        tk.Spinbox(
            editor,
            from_=0,
            to=talentos.RANK_MAXIMO,
            textvariable=self.rank_var,
            width=12,
            bg="#182029",
            fg="#eef4f8",
            insertbackground="#eef4f8",
            relief="flat",
            font=("Segoe UI", 11),
        ).grid(row=0, column=1, padx=(12, 10))
        ttk.Button(editor, text="Salvar rank", style="Action.TButton", command=self.salvar_rank_talento).grid(row=0, column=2)

        self.recarregar_tabela_talentos()

    def recarregar_tabela_talentos(self):
        if not hasattr(self, "tabela_talentos"):
            return

        for item in self.tabela_talentos.get_children():
            self.tabela_talentos.delete(item)

        linhas = talentos.obter_lista_talentos(self.personagem_atual["dados_brutos"], self.mostrar_desativados_var.get())
        for linha in linhas:
            status = "Ativo" if linha["ativo"] else "Desativado"
            self.tabela_talentos.insert(
                "",
                "end",
                iid=linha["codigo"],
                values=(status, linha["categoria"], linha["nome"], linha["rank"], linha["codigo"]),
            )

    def selecionar_talento(self, _event=None):
        selecao = self.tabela_talentos.selection()
        if not selecao:
            return

        valores = self.tabela_talentos.item(selecao[0], "values")
        self.rank_var.set(str(valores[3]))

    def salvar_rank_talento(self):
        selecao = self.tabela_talentos.selection()
        if not selecao:
            messagebox.showwarning("Selecione um talento", "Clique em um talento antes de salvar o rank.")
            return

        codigo = selecao[0]
        rank = talentos.limitar_rank(self.rank_var.get())
        self.rank_var.set(str(rank))
        talentos.definir_rank(self.personagem_atual["dados_brutos"], codigo, rank)
        prospectores.atualizar_personagem(self.dados_chars, self.personagem_atual["indice"], self.personagem_atual["dados_brutos"])
        self.salvar_personagens()
        self.recarregar_personagem_por_indice(self.personagem_atual["indice"])
        self.recarregar_tabela_talentos()

    def desbloquear_todos_talentos(self):
        adicionados = talentos.desbloquear_todos(self.personagem_atual["dados_brutos"], rank_padrao=1)
        prospectores.atualizar_personagem(self.dados_chars, self.personagem_atual["indice"], self.personagem_atual["dados_brutos"])
        self.salvar_personagens()
        self.recarregar_personagem_por_indice(self.personagem_atual["indice"])
        self.recarregar_tabela_talentos()
        messagebox.showinfo("Talentos desbloqueados", f"{adicionados} talentos foram adicionados.")


if __name__ == "__main__":
    app = IcarusEditor()
    app.mainloop()
