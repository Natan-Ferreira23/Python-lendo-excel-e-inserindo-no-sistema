import customtkinter as ctk
def limpar_campos():
    campo_cliente.delete(0, "end")
    campo_produto.delete(0, "end")
    campo_quantidade.delete(0, "end")
    campo_categoria.delete(0, "end")
# Função para centralizar uma janela
def centralizar_janela(janela, largura, altura):
    janela.update_idletasks()  # atualiza informações da tela
    largura_tela = janela.winfo_screenwidth()
    altura_tela = janela.winfo_screenheight()
    pos_x = (largura_tela // 2) - (largura // 2)
    pos_y = (altura_tela // 2) - (altura // 2)
    janela.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

def mostrar_alerta(message, booleano):
    largura_alerta, altura_alerta = 300, 150
    alerta = ctk.CTkToplevel()
    alerta.title("Mensagem")

    # manter sobre a principal e bloquear interação
    alerta.transient(app)
    alerta.grab_set()

    # centralizar sobre a janela principal
    app.update_idletasks()
    pos_x = app.winfo_x() + (app.winfo_width() // 2) - (largura_alerta // 2)
    pos_y = app.winfo_y() + (app.winfo_height() // 2) - (altura_alerta // 2)
    alerta.geometry(f"{largura_alerta}x{altura_alerta}+{pos_x}+{pos_y}")

    # cor do texto
    colorLabel = "green" if booleano else "red"
    label = ctk.CTkLabel(alerta, text=message, text_color=colorLabel)
    label.pack(pady=30)

    botao_fechar = ctk.CTkButton(alerta, text="OK", command=alerta.destroy)
    botao_fechar.pack(pady=10)


def cadastrar():
    cliente = campo_cliente.get()
    produto = campo_produto.get()
    quantidade = campo_quantidade.get()
    categoria = campo_categoria.get()

    if len(produto) == 0 or len(cliente) == 0 or len(quantidade) == 0 or len(categoria) == 0:
        mostrar_alerta("TODOS OS CAMPOS DEVEM ESTAR PREENCHIDOS", False)
    else:
        mostrar_alerta("CADASTRADO COM SUCESSO", True)
        limpar_campos()
        
        
# Aparência
ctk.set_appearance_mode('dark')

# Janela principal
app = ctk.CTk()
app.title("Cadastro de produtos")
centralizar_janela(app, 350, 600)  # Centraliza a tela principal

# Label e Entry Cliente
label_cliente = ctk.CTkLabel(app, text="Cliente")
label_cliente.pack(pady=10)

campo_cliente = ctk.CTkEntry(app, placeholder_text="Digite o cliente...", width=200, height=35)
campo_cliente.pack(pady=10)

# Produto
label_produto = ctk.CTkLabel(app, text="Produto")
label_produto.pack(pady=10)

campo_produto = ctk.CTkEntry(app, placeholder_text="Digite o produto...", width=200, height=35)
campo_produto.pack(pady=10)

# Quantidade
label_quantidade = ctk.CTkLabel(app, text="Quantidade")
label_quantidade.pack(pady=10)

campo_quantidade = ctk.CTkEntry(app, placeholder_text="Digite a quantidade...", width=200, height=35)
campo_quantidade.pack(pady=10)

# Categoria
label_categoria = ctk.CTkLabel(app, text="Categoria")
label_categoria.pack(pady=10)

campo_categoria = ctk.CTkEntry(app, placeholder_text="Digite a categoria...", width=200, height=35)
campo_categoria.pack(pady=10)

# Botão
botao_login = ctk.CTkButton(app, text='Cadastrar', command=cadastrar, width=230, height=40)
botao_login.pack(pady=30)

# Feedback
resultado_cadastro = ctk.CTkLabel(app, text="")
resultado_cadastro.pack(pady=10)

# Loop
app.mainloop()
