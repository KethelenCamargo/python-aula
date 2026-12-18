import tkinter as tk  # Importa a biblioteca padrão do Python para criar interfaces gráficas


class Calculadora:
    def __init__(self, root):
        # Configurações principais da janela
        self.root = root
        self.root.title("Calculadora Python")  # Título exibido na barra da janela
        self.root.geometry("320x450")  # Largura x altura da janela em pixels
        self.root.resizable(False, False)  # Impede redimensionar a janela manualmente
        self.root.configure(bg="#1e1e2e")  # Cor de fundo escura da janela

        # Guarda a conta que está sendo montada no visor (ex: "12+5")
        self.expressao = ""

        # Visor onde aparecem os números digitados e o resultado
        self.visor = tk.Entry(
            root,
            font=("Arial", 24, "bold"),
            borderwidth=0,
            relief="flat",
            bg="#313244",
            fg="#cdd6f4",
            justify="right",  # Alinha o texto à direita, como uma calculadora comum
        )
        self.visor.pack(fill="both", ipadx=8, ipady=20, padx=15, pady=20)

        # Área que vai agrupar todos os botões em formato de grade
        botoes_frame = tk.Frame(root, bg="#1e1e2e")
        botoes_frame.pack(expand=True, fill="both", padx=10, pady=(0, 10))

        # Lista de botões: (texto, linha, coluna, cor_de_fundo)
        botoes = [
            ("C", 0, 0, "#f38ba8"), ("/", 0, 1, "#89b4fa"), ("*", 0, 2, "#89b4fa"), ("←", 0, 3, "#f9e2af"),
            ("7", 1, 0, "#45475a"), ("8", 1, 1, "#45475a"), ("9", 1, 2, "#45475a"), ("-", 1, 3, "#89b4fa"),
            ("4", 2, 0, "#45475a"), ("5", 2, 1, "#45475a"), ("6", 2, 2, "#45475a"), ("+", 2, 3, "#89b4fa"),
            ("1", 3, 0, "#45475a"), ("2", 3, 1, "#45475a"), ("3", 3, 2, "#45475a"), ("=", 3, 3, "#a6e3a1"),
            ("0", 4, 0, "#45475a"), (".", 4, 1, "#45475a"),
        ]

        # Faz as linhas e colunas crescerem proporcionalmente ao espaço disponível
        for i in range(5):
            botoes_frame.rowconfigure(i, weight=1)
        for j in range(4):
            botoes_frame.columnconfigure(j, weight=1)

        # Cria cada botão na tela e conecta à função correspondente
        for (texto, linha, coluna, cor) in botoes:
            span = 2 if texto == "0" else 1  # O botão "0" ocupa 2 colunas de largura
            col_inicio = coluna

            if texto == ".":
                col_inicio = 2  # Posiciona o ponto decimal logo após o "0" largo
            elif texto == "=":
                # Botão "=" ocupa 2 linhas de altura na última coluna
                btn = tk.Button(
                    botoes_frame,
                    text=texto,
                    font=("Arial", 16, "bold"),
                    bg=cor,
                    fg="#1e1e2e",
                    borderwidth=0,
                    activebackground="#94e2d5",
                    command=self.calcular,
                )
                btn.grid(row=linha, column=col_inicio, rowspan=2, sticky="nsew", padx=4, pady=4)
                continue

            # Define qual função roda ao clicar em "C", "←" ou nos demais botões
            comando = (
                self.limpar if texto == "C"
                else self.apagar if texto == "←"
                else lambda t=texto: self.adicionar(t)
            )

            btn = tk.Button(
                botoes_frame,
                text=texto,
                font=("Arial", 16, "bold"),
                bg=cor,
                fg="#1e1e2e" if cor != "#45475a" else "#cdd6f4",  # Contraste do texto
                borderwidth=0,
                activebackground="#585b70",
                command=comando,
            )
            btn.grid(row=linha, column=col_inicio, columnspan=span, sticky="nsew", padx=4, pady=4)

    def adicionar(self, valor):
        # Acrescenta o número ou operador clicado à expressão atual
        self.expressao += str(valor)
        self.atualizar_visor()

    def limpar(self):
        # Apaga toda a expressão e limpa o visor
        self.expressao = ""
        self.atualizar_visor()

    def apagar(self):
        # Remove apenas o último caractere digitado (backspace)
        self.expressao = self.expressao[:-1]
        self.atualizar_visor()

    def calcular(self):
        # Avalia a conta e trata possíveis erros (como divisão por zero ou expressão inválida)
        try:
            resultado = str(eval(self.expressao))
            self.expressao = resultado
            self.atualizar_visor()
        except ZeroDivisionError:
            self.expressao = ""
            self.visor.delete(0, tk.END)
            self.visor.insert(0, "Erro: div/0")
        except Exception:
            self.expressao = ""
            self.visor.delete(0, tk.END)
            self.visor.insert(0, "Erro")

    def atualizar_visor(self):
        # Limpa o conteúdo atual do visor e escreve a expressão atualizada
        self.visor.delete(0, tk.END)
        self.visor.insert(0, self.expressao)


# Garante que a janela só abre quando este arquivo for executado diretamente
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculadora(root)
    root.mainloop()  # Mantém a janela aberta aguardando cliques do usuário
