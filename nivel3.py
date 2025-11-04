import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk

def abrir_nivel3():
    janela_nivel3 = tk.Toplevel()
    janela_nivel3.title("Acesso Exclusivo - Nível 3")
    janela_nivel3.geometry("700x500")
    janela_nivel3.config(bg="black")

    label_info = tk.Label(janela_nivel3, text="Área Ultra Secreta - Nível 3", bg="black", fg="green", font=("Courier", 12))
    label_info.pack(pady=10)

    terminal = scrolledtext.ScrolledText(janela_nivel3, bg="black", fg="green", font=("Courier", 10), width=80, height=20)
    terminal.pack(pady=10)
    terminal.config(state=tk.DISABLED)  

    def adicionar_texto_terminal(texto):
        terminal.config(state=tk.NORMAL)  
        terminal.insert(tk.END, texto)  
        terminal.see(tk.END)  
        terminal.config(state=tk.DISABLED)  

    def mostrar_imagem_et():
        img = Image.open("et.jpg")  
        img.show()
        img = img.resize((300, 300), Image.LANCZOS)  
        img = ImageTk.PhotoImage(img)
        img_label = tk.Label(janela_nivel3, image=img, bg="black")
        img_label.image = img
        img_label.pack(pady=10)

    def executar_comando():
        comando = entrada_comando.get()
        entrada_comando.delete(0, tk.END)

        if comando == "help":
            resposta = "Comandos disponíveis:\n" \
                       "- revelar_segredo: Revela o segredo oculto \n" \
                       "- clear: Limpa o terminal"
        elif comando == "revelar_segredo":
            mostrar_imagem_et()
            resposta = "Revelando o segredo... Você encontrou o ET!"
        elif comando == "clear":
            terminal.config(state=tk.NORMAL)  
            terminal.delete(1.0, tk.END)  
            terminal.config(state=tk.DISABLED)  
            resposta = ""
        else:
            resposta = f"Comando '{comando}' desconhecido."

        adicionar_texto_terminal(f"\n> {comando}\n{resposta}\n")

    entrada_comando = tk.Entry(janela_nivel3, bg="black", fg="green", font=("Courier", 12), width=60)
    entrada_comando.pack(pady=5)
    entrada_comando.bind("<Return>", lambda event: executar_comando()) 
    mensagem_inicial = "Digite 'help' para ver os comandos disponíveis."
    adicionar_texto_terminal(mensagem_inicial)

    btn_voltar = tk.Button(janela_nivel3, text="Voltar", command=janela_nivel3.destroy, bg="gray", fg="white", font=("Courier", 12))
    btn_voltar.pack(pady=20)

    janela_nivel3.mainloop()
