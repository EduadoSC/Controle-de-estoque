import customtkinter as ctk
from tkinter import messagebox
from tkinter import ttk

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

def ler_medicamentos():
    try:
        with open("medicamentos.txt", "r", encoding="utf-8") as file:
            return [linha.strip().split(" | ") for linha in file.readlines()]
    except FileNotFoundError:
        return []

def salvar_medicamento_txt(med):
    with open("medicamentos.txt", "a", encoding="utf-8") as file:
        file.write(" | ".join(med) + "\n")

def sobrescrever_arquivo(dados):
    with open("medicamentos.txt", "w", encoding="utf-8") as file:
        for med in dados:
            file.write(" | ".join(med) + "\n")

def deletar_item():
    item = tabelaview.selection()
    if not item:
        messagebox.showwarning("Seleção necessária", "Selecione um item para deletar.")
        return
    confirm = messagebox.askyesno("Confirmar", "Deseja deletar o item selecionado?")
    if not confirm:
        return
    for i in item:
        valores = tabelaview.item(i, 'values')
        tabelaview.delete(i)
        remover_do_arquivo(valores)

def remover_do_arquivo(valores):
    dados = ler_medicamentos()
    novos_dados = [linha for linha in dados if linha != list(valores)]
    sobrescrever_arquivo(novos_dados)

def insert_data():
    medicamento = nome_entry.get().strip()
    mes = mes_combobox.get().strip()
    ano = ano_combobox.get().strip()
    tipo = tipo_combobox.get().strip()
    preco = preco_entry.get().strip()
    quantidade = quantidade_entry.get().strip()
    unidade = unidade_combobox.get().strip()

    if not medicamento:
        messagebox.showwarning("Campo obrigatório", "O nome do medicamento é obrigatório.")
        return
    if not ano.isdigit():
        messagebox.showwarning("Entrada inválida", "O ano deve ser numérico.")
        return
    try:
        preco = "{:.2f}".format(float(preco))
    except ValueError:
        messagebox.showwarning("Entrada inválida", "O preço deve ser um número.")
        return
    if not quantidade.isdigit():
        messagebox.showwarning("Entrada inválida", "A quantidade deve ser um número.")
        return

    validade = f"{mes}/{ano}"
    linha = [medicamento, validade, tipo, preco, quantidade, unidade]
    tabelaview.insert('', "end", values=linha)
    salvar_medicamento_txt(linha)
    limpar_campos()

def atualizar_item():
    item = tabelaview.selection()
    if not item:
        messagebox.showwarning("Seleção necessária", "Selecione um item para atualizar.")
        return
    valores_atuais = tabelaview.item(item, 'values')

    medicamento = nome_entry.get().strip() or valores_atuais[0]
    mes = mes_combobox.get().strip() or valores_atuais[1].split("/")[0]
    ano = ano_combobox.get().strip() or valores_atuais[1].split("/")[1]
    tipo = tipo_combobox.get().strip() or valores_atuais[2]
    preco = preco_entry.get().strip() or valores_atuais[3]
    quantidade = quantidade_entry.get().strip() or valores_atuais[4]
    unidade = unidade_combobox.get().strip() or valores_atuais[5]

    if not ano.isdigit():
        messagebox.showwarning("Entrada inválida", "O ano deve ser numérico.")
        return
    try:
        preco = "{:.2f}".format(float(preco))
    except ValueError:
        messagebox.showwarning("Entrada inválida", "O preço deve ser um número.")
        return
    if not quantidade.isdigit():
        messagebox.showwarning("Entrada inválida", "A quantidade deve ser um número.")
        return

    validade = f"{mes}/{ano}"
    nova_linha = [medicamento, validade, tipo, preco, quantidade, unidade]
    tabelaview.item(item, values=nova_linha)

    dados = ler_medicamentos()
    for i, linha in enumerate(dados):
        if linha == list(valores_atuais):
            dados[i] = nova_linha
            break
    sobrescrever_arquivo(dados)
    limpar_campos()

def limpar_campos():
    nome_entry.delete(0, 'end')
    mes_combobox.set("")
    ano_combobox.set("")
    tipo_combobox.set("")
    preco_entry.delete(0, 'end')
    quantidade_entry.delete(0, 'end')
    unidade_combobox.set("")

def carregar_dados():
    dados = ler_medicamentos()
    for med in dados:
        if len(med) == 6:
            tabelaview.insert('', "end", values=med)

# Janela principal
janela = ctk.CTk()
janela.title("Cadastro de Medicamentos - FarmaSempre")

# Frame superior com layout horizontal
frame_superior = ctk.CTkFrame(janela)
frame_superior.pack(padx=20, pady=20, fill="both", expand=True)

# Formulário à esquerda
main_frame = ctk.CTkFrame(frame_superior)
main_frame.pack(side="left", padx=10, pady=10)

nome_entry = ctk.CTkEntry(main_frame, placeholder_text="Medicamento")
nome_entry.grid(row=0, column=0, padx=5, pady=5)

mes_combobox = ctk.CTkComboBox(main_frame, values=[
    "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"])
mes_combobox.grid(row=1, column=0, padx=5, pady=5)

ano_combobox = ctk.CTkComboBox(main_frame, values=[str(ano) for ano in range(2025, 2041)])
ano_combobox.grid(row=2, column=0, padx=5, pady=5)

tipo_combobox = ctk.CTkComboBox(main_frame, values=[
    "Cápsulas", "Remédios em gotas", "Pílulas", "Injetáveis", "Via nasal"])
tipo_combobox.grid(row=3, column=0, padx=5, pady=5)

preco_entry = ctk.CTkEntry(main_frame, placeholder_text="Preço")
preco_entry.grid(row=4, column=0, padx=5, pady=5)

quantidade_entry = ctk.CTkEntry(main_frame, placeholder_text="Quantidade")
quantidade_entry.grid(row=5, column=0, padx=5, pady=5)

unidade_combobox = ctk.CTkComboBox(main_frame, values=["Caixas", "Embalagens", "Frascos", "Unidades"])
unidade_combobox.grid(row=6, column=0, padx=5, pady=5)

ctk.CTkButton(main_frame, text="Inserir", command=insert_data).grid(row=7, column=0, padx=5, pady=5)
ctk.CTkButton(main_frame, text="Atualizar", command=atualizar_item).grid(row=8, column=0, padx=5, pady=5)
ctk.CTkButton(main_frame, text="Deletar", command=deletar_item).grid(row=9, column=0, padx=5, pady=5)
ctk.CTkButton(main_frame, text="Limpar", command=limpar_campos).grid(row=10, column=0, padx=5, pady=5)

# Tabela à direita
tabela_frame = ctk.CTkFrame(frame_superior)
tabela_frame.pack(side="left", padx=10, pady=10)

cols = ("medicamento", "validade", "tipo", "preco", "quantidade", "unidade")

scrollbar = ttk.Scrollbar(tabela_frame)
scrollbar.pack(side="right", fill="y")

tabelaview = ttk.Treeview(tabela_frame, show="headings", columns=cols, yscrollcommand=scrollbar.set, height=20)
for col in cols:
    tabelaview.heading(col, text=col.capitalize())
    tabelaview.column(col, anchor='center', width=100)
tabelaview.pack()

scrollbar.config(command=tabelaview.yview)

# Carrega os dados no início
carregar_dados()
janela.mainloop()
