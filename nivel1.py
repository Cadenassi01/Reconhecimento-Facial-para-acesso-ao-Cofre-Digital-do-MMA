import tkinter as tk
from tkinter import scrolledtext, simpledialog

def abrir_terminal_nivel1():
    janela_terminal = tk.Toplevel()
    janela_terminal.title("Terminal - Nível 1")
    janela_terminal.geometry("700x500")
    janela_terminal.config(bg="black")

    label_info = tk.Label(janela_terminal, text="Terminal - Nível 1", bg="black", fg="green", font=("Courier", 12))
    label_info.pack(pady=10)

    terminal = scrolledtext.ScrolledText(janela_terminal, bg="black", fg="green", font=("Courier", 10), width=80, height=20)
    terminal.pack(pady=10)
    terminal.config(state=tk.NORMAL)  
    terminal.config(state=tk.DISABLED)  

    
    arquivos = {
"documentos_secretos": (
        "Conteúdo confidencial sobre projetos de segurança do governo:\n"
        "O governo mantém uma vasta gama de informações e projetos classificados para garantir a segurança "
        "nacional e a integridade das operações. Este documento aborda três áreas principais:\n\n"
        "1. **Desenvolvimento de Tecnologias de Vigilância:**\n"
        "   O avanço das tecnologias de vigilância é vital para detectar e prevenir ameaças potenciais. "
        "   As novas câmeras de segurança equipadas com IA são capazes de identificar comportamentos suspeitos "
        "   em tempo real, aumentando a eficácia da segurança pública.\n\n"
        "2. **Programas de Treinamento para Agentes de Segurança:**\n"
        "   Treinamentos intensivos são realizados para capacitar agentes de segurança a lidar com situações "
        "   críticas. O programa inclui simulações de crises e avaliações de resposta a emergências. O objetivo "
        "   é preparar os agentes para responder de forma eficiente e rápida em cenários de risco elevado.\n\n"
        "3. **Colaboração Internacional em Segurança Cibernética:**\n"
        "   Com o aumento das ameaças cibernéticas, o governo está colaborando com países aliados para "
        "   fortalecer a segurança das informações. Projetos conjuntos estão sendo desenvolvidos para "                    
        "   compartilhar informações e criar um sistema de defesa cibernética mais robusto."
    ),
    
    "relatorios_seguranca": (
        "Relatório de Tentativas de Acesso:\n"
        "Este relatório detalha as tentativas de acesso ao sistema de segurança do governo nos últimos meses, "
        "com foco nas atividades mais recentes:\n\n"
        "- **14/10/2024:**\n"
        "   - 3 falhas de autenticação registradas. Investigação em andamento para identificar a origem "
        "   das tentativas de acesso não autorizadas. As medidas de segurança foram intensificadas para "
        "   prevenir futuras intrusões.\n\n"
        "- **15/10/2024:**\n"
        "   - 2 acessos bem-sucedidos por usuários autorizados, mas com alertas de atividades anômalas. "
        "   Foi solicitado um relatório adicional sobre essas atividades para garantir que não haja "
        "   compromissos de segurança.\n\n"
        "- **Ações Futuras:**\n"
        "   - Revisão de protocolos de segurança em resposta a tentativas de acesso. Reuniões com a equipe de "
        "   cibersegurança para discutir melhorias na infraestrutura de segurança.\n\n"
        "Este relatório é parte de um esforço contínuo para garantir a segurança das informações e a integridade "
        "do sistema governamental."
    ),
    
    "projetos_classificados": (
        "Projeto X-13 - Desenvolvimento de Novas Tecnologias Confidenciais:\n"
        "O Projeto X-13 é uma iniciativa do governo para desenvolver novas tecnologias que visam melhorar "
        "a segurança e a eficiência nas operações governamentais. As principais áreas de pesquisa incluem:\n\n"
        "1. **Inteligência Artificial em Vigilância:**\n"
        "   - A pesquisa foca no uso de IA para melhorar sistemas de vigilância, com algoritmos que podem "
        "   prever comportamentos com base em padrões de atividade anteriores. Isso permitirá a identificação "
        "   antecipada de ameaças e uma resposta mais rápida por parte das autoridades competentes.\n\n"
        "2. **Tecnologias de Criptografia Avançada:**\n"
        "   - O projeto investiga métodos de criptografia que garantam a segurança das comunicações governamentais, "
        "   visando proteger dados sensíveis contra espionagem e ataques cibernéticos. Isso inclui a "
        "   implementação de sistemas quânticos de criptografia que prometem um nível de segurança sem precedentes.\n\n"
        "3. **Desenvolvimento de Veículos Autônomos para Monitoramento:**\n"
        "   - A criação de veículos autônomos equipados com tecnologia de vigilância para monitorar áreas "
        "   estratégicas. Esses veículos podem operar em terrenos difíceis e em situações de risco, "
        "   coletando dados em tempo real para análise.\n\n"
        "O Projeto X-13 é um dos muitos esforços do governo para estar à frente de potenciais ameaças, "
        "assegurando que as tecnologias utilizadas em operações de segurança estejam sempre atualizadas e "
        "eficazes."
    )
    }

    def exibir_documento(titulo, conteudo):
        """Função para exibir uma nova janela com o conteúdo de um documento."""
        janela_documento = tk.Toplevel(janela_terminal)
        janela_documento.title(titulo)
        janela_documento.geometry("600x400")
        janela_documento.config(bg="black")
        
        label_titulo = tk.Label(janela_documento, text=titulo, bg="black", fg="green", font=("Courier", 12))
        label_titulo.pack(pady=10)

        texto_documento = scrolledtext.ScrolledText(janela_documento, bg="black", fg="green", font=("Courier", 10), width=70, height=20)
        texto_documento.pack(pady=10)
        texto_documento.insert(tk.END, conteudo)
        texto_documento.config(state=tk.DISABLED)  

    def adicionar_texto_terminal(texto):
        terminal.config(state=tk.NORMAL)  
        terminal.insert(tk.END, texto)  
        terminal.see(tk.END)  
        terminal.config(state=tk.DISABLED)  

    def executar_comando(comando):
        
        if not comando.strip():
            return  

        adicionar_texto_terminal(f"\n> {comando}\n")  
        resposta = ""

        
        if comando == "help":
            resposta = "Comandos disponíveis:\n" \
                       "- ls: Lista arquivos e diretórios\n" \
                       "- cat [arquivo]: Exibe o conteúdo de um arquivo\n" \
                       "- clear: Limpa o terminal\n" 
        elif comando == "ls":
            resposta = "documentos_secretos\nrelatorios_seguranca\nprojetos_classificados"
        elif comando.startswith("cat "):
            arquivo = comando[4:]  
            if arquivo in arquivos:
                exibir_documento(arquivo, arquivos[arquivo])
                resposta = f"Abrindo {arquivo}..."
            else:
                resposta = f"Arquivo '{arquivo}' não encontrado."
        elif comando == "clear":
            terminal.config(state=tk.NORMAL)  
            terminal.delete(1.0, tk.END)  
            terminal.config(state=tk.DISABLED)  
            resposta = ""
        else:
            resposta = f"Comando '{comando}' não encontrado."

        if resposta:  
            adicionar_texto_terminal(resposta)  

    def enviar_comando(event):
        comando = entrada_comando.get()  
        entrada_comando.delete(0, tk.END)  
        executar_comando(comando.strip())  

    
    entrada_comando = tk.Entry(janela_terminal, bg="black", fg="green", font=("Courier", 10), width=80)
    entrada_comando.pack(pady=10)
    entrada_comando.bind("<Return>", enviar_comando)  

    
    mensagem_inicial = "Digite 'help' para ver os comandos disponíveis."
    adicionar_texto_terminal(mensagem_inicial)  

    
    def abrir_arquivo():
        arquivo = simpledialog.askstring("Abrir Arquivo", "Digite o nome do arquivo para abrir:\n(documentos_secretos, relatorios_seguranca, projetos_classificados)")
        if arquivo in arquivos:
            adicionar_texto_terminal(f"\n{arquivos[arquivo]}\n")
        else:
            adicionar_texto_terminal(f"\nArquivo '{arquivo}' não encontrado.\n")


    btn_voltar = tk.Button(janela_terminal, text="Voltar", command=janela_terminal.destroy, bg="gray", fg="white", font=("Courier", 12))
    btn_voltar.pack(pady=20)

    entrada_comando.focus_set()  

    janela_terminal.mainloop()



