import tkinter as tk
from tkinter import scrolledtext, simpledialog

def abrir_painel_nivel2():
    janela_painel = tk.Toplevel()
    janela_painel.title("Painel de Controle - Nível 2")
    janela_painel.geometry("700x500")
    janela_painel.config(bg="black")

    label_info = tk.Label(janela_painel, text="Painel de Controle Restrito - Nível 2", bg="black", fg="green", font=("Courier", 12))
    label_info.pack(pady=10)

    terminal = scrolledtext.ScrolledText(janela_painel, bg="black", fg="green", font=("Courier", 10), width=80, height=20)
    terminal.pack(pady=10)
    terminal.config(state=tk.DISABLED)  

    def adicionar_texto_terminal(texto):
        terminal.config(state=tk.NORMAL)  
        terminal.insert(tk.END, texto)  
        terminal.see(tk.END)  
        terminal.config(state=tk.DISABLED)  

    def exibir_relatorio(titulo, conteudo):
        """Função para exibir uma nova janela com o conteúdo de um relatório."""
        janela_relatorio = tk.Toplevel(janela_painel)
        janela_relatorio.title(titulo)
        janela_relatorio.geometry("600x400")
        janela_relatorio.config(bg="black")
        
        label_titulo = tk.Label(janela_relatorio, text=titulo, bg="black", fg="green", font=("Courier", 12))
        label_titulo.pack(pady=10)

        texto_relatorio = scrolledtext.ScrolledText(janela_relatorio, bg="black", fg="green", font=("Courier", 10), width=70, height=20)
        texto_relatorio.pack(pady=10)
        texto_relatorio.insert(tk.END, conteudo)
        texto_relatorio.config(state=tk.DISABLED)

    def executar_comando():
        comando = entrada_comando.get()
        entrada_comando.delete(0, tk.END)

        if comando == "help":
            resposta = "Comandos disponíveis:\n" \
                       "- relatorio_seguranca: Exibe o relatório de segurança\n" \
                       "- ativar_alarme: Ativa o alarme de segurança\n" \
                       "- desativar_alarme: Desativa o alarme de segurança\n" \
                       "- clear: Limpa o terminal"
        elif comando == "relatorio_seguranca":
            exibir_relatorio("Relatório de Segurança", "Relatório completo:\n- Acesso Nível 1 - 10:00 AM\n- Acesso Nível 2 - 14:30 PM\n- Tentativa Nível 3 - Falha")
            resposta = "Exibindo relatório de segurança..."
        elif comando == "ativar_alarme":
            resposta = "Alarme de segurança ativado! Todas as entradas foram bloqueadas."
        elif comando == "desativar_alarme":
            resposta = "Alarme de segurança desativado. Entradas liberadas."
        elif comando == "clear":
            terminal.config(state=tk.NORMAL)  
            terminal.delete(1.0, tk.END)  
            terminal.config(state=tk.DISABLED)  
            resposta = ""
        else:
            resposta = f"Comando '{comando}' não reconhecido."

        adicionar_texto_terminal(f"\n> {comando}\n{resposta}\n")

    entrada_comando = tk.Entry(janela_painel, bg="black", fg="green", font=("Courier", 12), width=60)
    entrada_comando.pack(pady=5)
    entrada_comando.bind("<Return>", lambda event: executar_comando())  

    mensagem_inicial = "Digite 'help' para ver os comandos disponíveis."
    adicionar_texto_terminal(mensagem_inicial)

    btn_voltar = tk.Button(janela_painel, text="Voltar", command=janela_painel.destroy, bg="gray", fg="white", font=("Courier", 12))
    btn_voltar.pack(pady=20)

    janela_painel.mainloop()
