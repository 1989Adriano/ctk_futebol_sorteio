import random
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk

from backend_db import (
    add_jogador_db, 
    delete_jogador_db, 
    update_pote_db, 
    get_all_jogadores_db, 
    setup_db
)


# --- Configurações de Estilo Tema, Cores, Fontes---
# Configurações do Tema
ctk.set_appearance_mode("dark")  # "dark" ou "light"
ctk.set_default_color_theme("blue") # Temas: "blue", "green", "dark-blue"

# Cores Personalizadas
PRIMARY_COLOR = "#00ADB5"
ACCENT_COLOR = "#FFD369"

BG_COLOR = "#121212"
CARD_COLOR = "#1E1E1E"
PRIMARY_COLOR = "#00ADB5"
SECONDARY_COLOR = "#222831"
TEXT_COLOR = "#FFFFFF"           # Branco para textos principais
TEXT_COLOR_SECONDARY = "#AAAAAA" # Cinza claro para subtítulos e dicas
ACCENT_COLOR = "#FFD369"

# Fontes 
FONT_BOLD = ("Segoe UI", 11, "bold")
FONT_NORMAL = ("Segoe UI", 10)
FONT_RESULT_TITLE = ("Segoe UI", 14, "bold") 
FONT_RESULT_PLAYER = ("Segoe UI", 11)


# 1. --- Classes Principais ---
class SorteioApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Configurações da Janela ---
        self.title("Sistema de Sorteio de Times Pro")
        
        # Define o tamanho desejado
        largura_app = 1200
        altura_app = 800
        
        # Obtém as dimensões da tela do usuário
        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()
        
        # Calcula a posição X e Y para centralizar
        pos_x = (largura_tela // 2) - (largura_app // 2)
        pos_y = (altura_tela // 2) - (altura_app // 2)
        
        # Define a geometria: "LarguraxAltura+X+Y"
        self.geometry(f"{largura_app}x{altura_app}+{pos_x}+{pos_y}")

        # Inicializa o Banco e a Interface
        setup_db()
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.main_frame = IntegratedMainFrame(self)
        self.main_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)


class IntegratedMainFrame(ctk.CTkFrame):
    def __init__(self, parent):
        # Inicializa como CTKFrame com fundo escuro
        super().__init__(parent, fg_color=BG_COLOR)
        self.parent = parent
        self.listboxes_potes = {}
        self.pote_var = tk.IntVar(value=1)
        self.cor_vars = {} 

        # Título Moderno
        ctk.CTkLabel(self, text="GESTÃO E SORTEIO DE JOGADORES", font=("Segoe UI", 20, "bold"), text_color=PRIMARY_COLOR).pack(pady=15)

        # --- Área de Cadastro (Card Arredondado) ---
        frame_cadastro = ctk.CTkFrame(self, fg_color=CARD_COLOR, corner_radius=15)
        frame_cadastro.pack(fill="x", padx=20, pady=5)
        
        # Nome
        ctk.CTkLabel(frame_cadastro, text="NOME:", font=FONT_BOLD).grid(row=0, column=0, padx=(20,5), pady=20)
        self.entry_nome = ctk.CTkEntry(frame_cadastro, width=250, placeholder_text="Digite o nome...", corner_radius=10)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=20)
        self.entry_nome.bind("<Return>", lambda event: self.salvar_novo_jogador())
        
        # Pote (RadioButtons Modernos)
        ctk.CTkLabel(frame_cadastro, text="POTE:", font=FONT_BOLD).grid(row=0, column=2, padx=(20,5), pady=20)
        frame_potes_radio = ctk.CTkFrame(frame_cadastro, fg_color="transparent")
        frame_potes_radio.grid(row=0, column=3, padx=5)
        for i in range(1, 5):
            ctk.CTkRadioButton(frame_potes_radio, text=str(i), variable=self.pote_var, value=i, width=50).pack(side=tk.LEFT)
            
        # Botão Salvar
        self.btn_salvar = ctk.CTkButton(frame_cadastro, text="SALVAR JOGADOR", font=FONT_BOLD, 
                                        fg_color=PRIMARY_COLOR, hover_color=SECONDARY_COLOR, 
                                        command=self.salvar_novo_jogador, corner_radius=10)
        self.btn_salvar.grid(row=0, column=4, padx=20, pady=20)

        # --- Botões de Gerenciamento ---
        frame_botoes = ctk.CTkFrame(self, fg_color="transparent")
        frame_botoes.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkButton(frame_botoes, text="MUDAR POTE", width=150, fg_color="#444444", 
                      command=lambda: self.mudar_pote_action(single_select=True)).pack(side=tk.LEFT, padx=5)
        ctk.CTkButton(frame_botoes, text="EXCLUIR", width=150, fg_color="#882222", hover_color="#AA3333",
                      command=lambda: self.excluir_action(single_select=False)).pack(side=tk.LEFT, padx=5)
        
        ctk.CTkLabel(frame_botoes, text="", font=FONT_NORMAL, text_color=TEXT_COLOR_SECONDARY).pack(side=tk.RIGHT, padx=10)

        # --- Visualização dos Potes (Grids Arredondados) ---
        frame_potes_container = ctk.CTkFrame(self, fg_color="transparent")
        frame_potes_container.pack(pady=5, padx=15, fill=tk.BOTH, expand=True)
        
        for i in range(1, 5):
            card_pote = ctk.CTkFrame(frame_potes_container, fg_color=CARD_COLOR, corner_radius=12, border_width=1, border_color="#333333")
            card_pote.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
            
            ctk.CTkLabel(card_pote, text=f"POTE {i}", font=FONT_BOLD, text_color=ACCENT_COLOR).pack(pady=5)
            
            # Listbox padrão (embutida num card CTK para parecer moderna)
            listbox_pote = tk.Listbox(card_pote, bg=CARD_COLOR, fg=TEXT_COLOR, borderwidth=0, 
                                      highlightthickness=0, font=FONT_NORMAL, selectbackground=PRIMARY_COLOR,
                                      selectmode=tk.MULTIPLE, exportselection=False)
            listbox_pote.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0,10))
            listbox_pote.bind("<Double-Button-1>", lambda event: self.mudar_pote_action(single_select=True))
            self.listboxes_potes[i] = listbox_pote
        
        # --- Configurações de Sorteio ---
        frame_sorteio_ctrl = ctk.CTkFrame(self, fg_color=CARD_COLOR, corner_radius=15)
        frame_sorteio_ctrl.pack(fill="x", padx=20, pady=10)

        # Botões de Sorteio
        btn_frame = ctk.CTkFrame(frame_sorteio_ctrl, fg_color="transparent")
        btn_frame.pack(side=tk.LEFT, padx=20, pady=15)
        for n in [2, 3, 4]:
            ctk.CTkButton(btn_frame, text=f"SORTEAR {n}", width=100, corner_radius=8,
                          command=lambda num=n: self.executar_sorteio(num)).pack(side=tk.LEFT, padx=5)

        # Seleção de Cores
        opcoes_cores = ['Red', 'Blue', 'Green', 'Yellow', 'Purple', 'Orange', 'Black', 'White']
        cores_frame = ctk.CTkFrame(frame_sorteio_ctrl, fg_color="transparent")
        cores_frame.pack(side=tk.RIGHT, padx=20)
        
        for i in range(4, 0, -1): # Invertido para alinhar à direita
            self.cor_vars[i] = tk.StringVar(value=opcoes_cores[i-1])
            f_cor = ctk.CTkFrame(cores_frame, fg_color="transparent")
            f_cor.pack(side=tk.RIGHT, padx=10)
            ctk.CTkLabel(f_cor, text=f"T{i}:", font=("Segoe UI", 10)).pack(side=tk.LEFT)
            ctk.CTkComboBox(f_cor, variable=self.cor_vars[i], values=opcoes_cores, width=90, corner_radius=8).pack(side=tk.LEFT)

        # --- Área de Resultado ---
        ctk.CTkLabel(self, text="RESULTADO DO ÚLTIMO SORTEIO", font=FONT_BOLD, text_color=PRIMARY_COLOR).pack(pady=(10, 0))
        self.result_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.atualizar_dados()


    # 2. Atualizar
    def atualizar_dados(self):
        """Atualiza as listboxes buscando dados do SQLite."""
        for lb in self.listboxes_potes.values():
            lb.delete(0, tk.END)
        
        jogadores = get_all_jogadores_db()
        for id_jog, nome, pote in jogadores:
            if pote in self.listboxes_potes:
                self.listboxes_potes[pote].insert(tk.END, f"{nome}")


    # 3. Salvar
    def salvar_novo_jogador(self):
        """Cadastra no banco e limpa o campo de texto."""
        nome = self.entry_nome.get().strip()
        pote = self.pote_var.get()
        if nome:
            if add_jogador_db(nome, pote):
                self.entry_nome.delete(0, len(nome) + 1) # Limpa CTK Entry
                self.atualizar_dados()
        else:
            messagebox.showwarning("Aviso", "O nome do jogador não pode estar vazio.")


    # 4. --- Métodos de ação ---     
    def get_player_data_from_selection(self, single_select=False):
        selected_players = []
        todas_infos = get_all_jogadores_db() # [ (id, nome, pote), ... ]

        for pote_num, listbox in self.listboxes_potes.items():
            selection_indices = listbox.curselection()
            for index in selection_indices:
                nome_sel = listbox.get(index)
                # Encontra o ID correspondente no banco
                for id_db, nome_db, pote_db in todas_infos:
                    if nome_db == nome_sel and pote_db == pote_num:
                        selected_players.append((id_db, nome_sel, pote_num))
                        break
                if single_select and selected_players: return selected_players
        return selected_players


    # 5. --- Funções Auxiliares de Diálogo (Quando clica duplo pode trocar de pote) ---
    def mudar_pote_action(self, single_select=True):
        """Abre diálogo centralizado para trocar o pote do jogador selecionado."""
        selecionados = self.get_player_data_from_selection(single_select)
        if not selecionados:
            return
       
        jogador_id, jogador_nome, pote_atual = selecionados[0]

        # Cria a janela de diálogo centralizada usando CTK
        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Mudar Pote - {jogador_nome}")
        dialog.configure(fg_color=BG_COLOR)
        
        # Lógica de Centralização
        w, h = 350, 250
        sx = (dialog.winfo_screenwidth() // 2) - (w // 2)
        sy = (dialog.winfo_screenheight() // 2) - (h // 2)
        dialog.geometry(f"{w}x{h}+{sx}+{sy}")
        
        dialog.attributes("-topmost", True)
        dialog.grab_set() 

        ctk.CTkLabel(dialog, text=f"JOGADOR: {jogador_nome}", font=FONT_BOLD).pack(pady=(20,5))
        ctk.CTkLabel(dialog, text=f"Pote Atual: {pote_atual}", font=FONT_NORMAL, text_color=TEXT_COLOR_SECONDARY).pack()
        
        combo = ctk.CTkComboBox(dialog, values=["1", "2", "3", "4"], corner_radius=10)
        combo.set(str(pote_atual))
        combo.pack(pady=15)

        def confirmar():
            try:
                novo_pote = int(combo.get())
                if update_pote_db(jogador_id, novo_pote):
                    self.atualizar_dados()
                    dialog.destroy()
            except ValueError:
                messagebox.showerror("Erro", "Selecione um pote válido.")

        ctk.CTkButton(dialog, text="CONFIRMAR", command=confirmar, corner_radius=10, 
                      fg_color=PRIMARY_COLOR, hover_color=SECONDARY_COLOR).pack(pady=10)

    
    # 6. --- Exclusão: (Caixa de entrada para garantir se vai excluir) ---
    def excluir_action(self, single_select=False):
        """Exclui jogadores selecionados com confirmação."""
        selecionados = self.get_player_data_from_selection(single_select)
        if not selecionados: return
        
        if messagebox.askyesno("Confirmar", f"Deseja excluir {len(selecionados)} selecionado(s)?"):
            for id_jog, _, _ in selecionados:
                delete_jogador_db(id_jog)
            self.atualizar_dados()


    # 7. --- Executa o Sorteio ---
    def executar_sorteio(self, num_times):
        """Lógica principal do sorteio, usando APENAS os jogadores selecionados na GUI, por potes."""
        
        # a. Coleta jogadores SELECIONADOS da GUI
        jogadores_selecionados = self.get_player_data_from_selection(single_select=False)

        if not jogadores_selecionados:
            messagebox.showwarning("Aviso", "Nenhum jogador selecionado para o sorteio. Use Ctrl+Click para selecionar.")
            return

        # Reorganiza os selecionados em um dicionário por pote, mantendo apenas o nome
        jogadores_por_pote = {1: [], 2: [], 3: [], 4: []}
        for _, nome, pote in jogadores_selecionados:
            if pote in jogadores_por_pote:
                jogadores_por_pote[pote].append(nome.upper())
        
        # b. Sorteia a ordem dos jogadores dentro de CADA pote INDIVIDUALMENTE
        for pote in jogadores_por_pote:
            random.shuffle(jogadores_por_pote[pote])

        # c. Inicializa os times e cores
        times = {f'Time {i+1}': {'cor': self.cor_vars[i+1].get(), 'jogadores': []} for i in range(num_times)}
        nomes_times = list(times.keys())
        
        # d. Distribui os jogadores pote por pote, em rodízio entre os times (isso garante balanceamento)
        for pote_num in sorted(jogadores_por_pote.keys()):
            jogadores_pote = jogadores_por_pote[pote_num]
            if not jogadores_pote:
                continue
            
            for i, jogador_nome in enumerate(jogadores_pote):
                time_destino = nomes_times[i % num_times]
                times[time_destino]['jogadores'].append(jogador_nome)
        
        # e. Exibe o resultado
        self.display_resultado_com_cores(times)


    # 8. --- Exclusão: (Caixa de entrada para garantir se vai excluir) ---
    def display_resultado_com_cores(self, resultados_com_cores):
        # Limpa o frame de resultado anterior
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # Configura as colunas para serem iguais e responsivas
        self.result_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform='a')

        col = 0
        for nome_time, dados_time in resultados_com_cores.items():
            cor_time = dados_time['cor']
            jogadores_time = dados_time['jogadores'] 

            # Frame "Card" Arredondado (Usando CTK para as bordas redondas funcionarem)
            frame_time = ctk.CTkFrame(
                self.result_frame, 
                fg_color=CARD_COLOR,     # Cor de fundo do card
                corner_radius=15,        # Bordas arredondadas
                border_width=2,
                border_color=cor_time    # Borda com a cor do time
            )
            frame_time.grid(row=0, column=col, sticky="nsew", padx=8, pady=5)

            # Título do time
            ctk.CTkLabel(
                frame_time, 
                text=nome_time.upper(), 
                font=FONT_RESULT_TITLE, 
                text_color=cor_time      # Título com a cor do time
            ).pack(pady=(15, 5))

            # Linha Separadora (Usando um frame fino do CTK)
            ctk.CTkFrame(
                frame_time, 
                height=2, 
                fg_color=SECONDARY_COLOR
            ).pack(fill="x", padx=20, pady=10)

            # Lista de jogadores com visibilidade garantida
            for jogador_nome in jogadores_time:
                ctk.CTkLabel(
                    frame_time, 
                    text=jogador_nome, 
                    font=FONT_RESULT_PLAYER, 
                    text_color=TEXT_COLOR,  # Força o branco/cinza claro definido nas constantes
                    anchor="center"
                ).pack(fill="x", pady=2)
            
            col += 1


# --- Execução Principal ---
if __name__ == "__main__":
    app = SorteioApp()
    app.mainloop()
