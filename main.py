"""
Sistema de Autenticação Biométrica para Acesso ao Cofre Digital
do Ministério do Meio Ambiente (MMA)

Contexto: 
Este sistema controla o acesso a um cofre digital que armazena
imagens e vídeos sigilosos coletados em operações de fiscalização
ambiental (ex: desmatamento ilegal, queimadas, invasão de terras indígenas).
O acesso é restrito a agentes autorizados e categorizado em três níveis
de segurança, conforme a sensibilidade das informações.

O código implementa as fases de:
1. Aquisição e Captura (cv2.VideoCapture)
2. Detecção e Pré-processamento (implícito no DeepFace.verify)
3. Extração de Características e Comparação (DeepFace.verify)
4. Decisão (limiar de similaridade)
"""

# ----------------------------------------------------------------------
# 1. Importação de Bibliotecas
# ----------------------------------------------------------------------
import cv2 # Biblioteca de Visão Computacional (OpenCV) para captura de imagem (Fase 1)
from deepface import DeepFace # Framework de Deep Learning para Reconhecimento Facial (Fases 2, 3 e 4)
import tkinter as tk # Biblioteca padrão para criação da Interface Gráfica (GUI)
from tkinter import filedialog, messagebox # Módulos para caixas de diálogo da GUI
import os # Módulo para interagir com o sistema operacional (criação de pastas, manipulação de arquivos)
import time # Módulo para controle de tempo (contagem regressiva)
import uuid # Módulo para gerar identificadores únicos (nomes de arquivo)


# Importações de módulos simulados para os terminais de acesso (simulação do Cofre Digital)
from nivel1 import abrir_terminal_nivel1
from nivel2 import abrir_painel_nivel2
from nivel3 import abrir_nivel3

# ----------------------------------------------------------------------
# 2. Configurações de Segurança e Diretórios
# ----------------------------------------------------------------------

# Dicionário que mapeia o nível de segurança ao diretório de armazenamento das imagens de referência.
# A política de tentativas e criticidade dos dados é definida aqui, conforme a regra do MMA.
PASTAS_NIVEIS = {
    1: "img/1/",  # Nível 1: até 5 tentativas, dados de baixa criticidade (maior tolerância)
    2: "img/2/",  # Nível 2: até 3 tentativas, dados operacionais (tolerância média)
    3: "img/3/"   # Nível 3: apenas 1 tentativa, dados ultra-sensíveis (tolerância zero)
}

# Limite de imagens de referência a serem mantidas por nível de segurança (Política de Retenção FIFO)
LIMITE_IMAGENS = 5


# Cria os diretórios de armazenamento se não existirem
for pasta in PASTAS_NIVEIS.values():
    os.makedirs(pasta, exist_ok=True)

# ----------------------------------------------------------------------
# 3. Funções de Gerenciamento de Imagens
# ----------------------------------------------------------------------

def salvar_imagem_capturada(frame, nivel_seguranca):
    """
    Salva a imagem capturada em um diretório específico para o nível de segurança.
    Implementa uma política de retenção FIFO (First In, First Out) para manter
    apenas as 5 imagens mais recentes (LIMITE_IMAGENS), garantindo que o modelo
    esteja sempre atualizado com as características faciais mais recentes do agente.
    """
    pasta_nivel = PASTAS_NIVEIS[nivel_seguranca]
    
    # Lista as imagens existentes e as ordena pela data de criação (mais antiga primeiro)
    imagens_existentes = sorted(os.listdir(pasta_nivel), key=lambda x: os.path.getctime(os.path.join(pasta_nivel, x)))
    
    # Verifica se o limite foi atingido e remove a imagem mais antiga
    if len(imagens_existentes) >= LIMITE_IMAGENS:
        imagem_mais_antiga = imagens_existentes[0]
        os.remove(os.path.join(pasta_nivel, imagem_mais_antiga))
        print(f"Imagem de referência removida (FIFO): {imagem_mais_antiga}")

    # Salva a nova imagem com um nome único (UUID)
    nome_imagem = f"{uuid.uuid4()}.jpg"
    caminho_completo = os.path.join(pasta_nivel, nome_imagem)

    # cv2.imwrite realiza a escrita do frame (matriz de pixels) no disco
    cv2.imwrite(caminho_completo, frame)
    print(f"Nova imagem de referência salva em: {caminho_completo}")

def calcular_media_similaridade(imagem_path, nivel_seguranca):
    """
    Compara a imagem de entrada (capturada ou carregada) com todas as imagens 
    de referência do nível de segurança e calcula a média de similaridade.
    
    Esta função executa as Fases 3 (Extração de Características) e 4 (Comparação)
    do processo de reconhecimento facial.
    """
    pasta_nivel = PASTAS_NIVEIS[nivel_seguranca]
    imagens_existentes = [os.path.join(pasta_nivel, img) for img in os.listdir(pasta_nivel)]

    similaridades = []

    for img_referencia in imagens_existentes:
        try:
            # DeepFace.verify: Compara duas faces. Retorna a distância (dissimilaridade) entre os embeddings.
            # enforce_detection=False: Permite que o DeepFace tente detectar a face mesmo que a qualidade seja baixa (Fase 2 - Detecção/Pré-processamento).
            result = DeepFace.verify(img1_path=imagem_path, img2_path=img_referencia, enforce_detection=False)
            
            # A similaridade é calculada como 1 - distância (quanto menor a distância, maior a similaridade)
            similaridade = 1 - result["distance"]  
            similaridades.append(similaridade)
        except Exception as e:
            # Trata erros de detecção (ex: face não encontrada na imagem de referência)
            print(f"Erro ao comparar com {img_referencia}: {str(e)}")

    if similaridades:
        # Retorna a média das similaridades encontradas
        media_similaridade = sum(similaridades) / len(similaridades)
        return media_similaridade
    else:
        # Retorna 0 se não houver imagens de referência para comparação
        return 0

# ----------------------------------------------------------------------
# 4. Fluxo Principal de Autenticação
# ----------------------------------------------------------------------

def reconhecer_com_camera_ou_imagens(nivel_seguranca, usar_camera=True):
    """
    Gerencia o fluxo de autenticação facial, aplicando a política de tentativas
    e o limiar de similaridade para conceder ou negar o acesso.
    """
    if usar_camera:
        # Define o número máximo de tentativas conforme a política de segurança do MMA
        max_tentativas = 5 if nivel_seguranca == 1 else (3 if nivel_seguranca == 2 else 1)
        
        # Inicializa a câmera (Fase 1 - Aquisição)
        video_capture = cv2.VideoCapture(0)

        if not video_capture.isOpened():
            messagebox.showerror("Erro de Hardware", "Câmera não detectada.\nPor favor, selecione uma imagem manualmente.")
            return False

        tentativas = 0
        reconhecido = False

        while tentativas < max_tentativas and not reconhecido:
            # Feedback visual para o usuário
            contagem_regressiva(3)
            
            # Captura um frame da câmera (Fase 1 - Captura)
            ret, frame = video_capture.read()
            if not ret:
                print(f"[ERRO] Falha na leitura da câmera. Tentativa {tentativas + 1}")
                tentativas += 1
                continue

            # Exibe a imagem capturada em uma janela (feedback visual)
            cv2.imshow('Câmera - Cofre Digital MMA', frame)

            # Salva temporariamente o frame para que o DeepFace possa processá-lo
            frame_path = "frame_temp_mma.jpg"
            cv2.imwrite(frame_path, frame)

            # Calcula similaridade (Fases 2, 3 e 4)
            media_similaridade = calcular_media_similaridade(frame_path, nivel_seguranca)

            # Limiar de Aceitação (Fase 5 - Decisão): 0.4 é o valor mínimo para aceitar a similaridade.
            # Este valor é um parâmetro de segurança crítico e deve ser ajustado/validado.
            LIMIAR_ACEITACAO = 0.4
            if media_similaridade >= LIMIAR_ACEITACAO:
                messagebox.showinfo(
                    "Acesso Autorizado",
                    f"Bem-vindo, agente!\nNível: {nivel_seguranca}\nSimilaridade: {media_similaridade:.2f}"
                )
                # Salva a imagem para atualizar o banco de referência (Política FIFO)
                salvar_imagem_capturada(frame, nivel_seguranca)
                reconhecido = True
            else:
                messagebox.showwarning(
                    "Falha na Autenticação",
                    f"Tentativa {tentativas + 1} de {max_tentativas} falhou.\nSimilaridade: {media_similaridade:.2f} (mínimo: {LIMIAR_ACEITACAO})"
                )

            tentativas += 1

        # Libera recursos da câmera e fecha janelas do OpenCV
        video_capture.release()
        cv2.destroyAllWindows()

        if not reconhecido:
            messagebox.showerror("Acesso Negado", f"Máximo de {max_tentativas} tentativas excedido.\nContate o administrador do sistema.")
            return False

        return True

    else:
        # Modo de upload de imagem (para testes ou ambientes sem câmera)
        label_timer.config(text="Selecionando imagem...", fg="yellow")
        root.update()

        # Abre a caixa de diálogo para seleção de arquivo
        caminho_imagem = filedialog.askopenfilename(
            title="Selecione uma imagem de autenticação",
            filetypes=[("Imagens", "*.jpg;*.jpeg;*.png")]
        )
        
        if not caminho_imagem:
            messagebox.showerror("Erro", "Nenhuma imagem selecionada.")
            label_timer.config(text="Operação cancelada.", fg="red")
            return False

        label_timer.config(text="Analisando imagem...", fg="yellow")
        root.update()

        # Calcula similaridade (Fases 2, 3 e 4)
        media_similaridade = calcular_media_similaridade(caminho_imagem, nivel_seguranca)

        LIMIAR_ACEITACAO = 0.4
        if media_similaridade >= LIMIAR_ACEITACAO:
            messagebox.showinfo("Acesso Autorizado", f"Similaridade: {media_similaridade:.2f}")
            label_timer.config(text="Acesso concedido ao cofre do MMA.", fg="green")
            return True
        else:
            messagebox.showwarning("Acesso Negado", f"Similaridade insuficiente: {media_similaridade:.2f} (mínimo: {LIMIAR_ACEITACAO})")
            label_timer.config(text="Acesso negado.", fg="red")
            return False

def contagem_regressiva(segundos):
    """
    Função auxiliar para exibir uma contagem regressiva na interface gráfica
    antes de capturar a imagem para autenticação.
    """
    for i in range(segundos, 0, -1):
        label_timer.config(text=f"Tirando foto em: {i}s")
        root.update()
        time.sleep(1)
    label_timer.config(text="Capturando imagem...")

def abrir_terminal_por_nivel(nivel_seguranca):
    """
    Simula a abertura do terminal de acesso ao Cofre Digital, 
    direcionando para o recurso correspondente ao nível de segurança.
    """
    if nivel_seguranca == 1:
        abrir_terminal_nivel1()
    elif nivel_seguranca == 2:
        abrir_painel_nivel2()
    elif nivel_seguranca == 3:
        abrir_nivel3()


def iniciar_reconhecimento(nivel_seguranca, usar_camera=True):
    """
    Função de controle chamada pelos botões da GUI.
    Inicia o processo de reconhecimento e, se bem-sucedido, abre o terminal.
    """
    reconhecido = reconhecer_com_camera_ou_imagens(nivel_seguranca, usar_camera)
    if reconhecido:  
        abrir_terminal_por_nivel(nivel_seguranca)


# ----------------------------------------------------------------------
# 5. Configuração da Interface Gráfica (Tkinter)
# ----------------------------------------------------------------------

root = tk.Tk()
root.title("COFRE DIGITAL - MINISTÉRIO DO MEIO AMBIENTE")
root.geometry("700x500")
root.config(bg="black")

# Estilo visual que simula um terminal de segurança
style_terminal = {
    "bg": "black",
    "fg": "green",
    "font": ("Courier", 12)
}

# Título e mensagem de contexto (reforça a criticidade do sistema)
titulo = tk.Label(root, text="COFRE DIGITAL - MINISTÉRIO DO MEIO AMBIENTE", **style_terminal)
titulo.pack(pady=10)

mensagem_alerta = tk.Label(root, text="Autenticação biométrica obrigatória para acesso a dados sigilosos de fiscalização ambiental.", **style_terminal)
mensagem_alerta.pack(pady=5)

label_referencia = tk.Label(root, text="Nenhuma imagem de referência selecionada", **style_terminal)
label_referencia.pack(pady=10)


# Botões para iniciar o reconhecimento com Câmera (uso real)
nivel1_btn = tk.Button(root, text="Nível de Segurança 1 (Câmera)", command=lambda: iniciar_reconhecimento(1, usar_camera=True), bg="gray", fg="white", font=("Courier", 12))
nivel1_btn.pack(pady=5)

nivel2_btn = tk.Button(root, text="Nível de Segurança 2 (Câmera)", command=lambda: iniciar_reconhecimento(2, usar_camera=True), bg="gray", fg="white", font=("Courier", 12))
nivel2_btn.pack(pady=5)

nivel3_btn = tk.Button(root, text="Nível de Segurança 3 (Câmera)", command=lambda: iniciar_reconhecimento(3, usar_camera=True), bg="gray", fg="white", font=("Courier", 12))
nivel3_btn.pack(pady=5)


# Botões para iniciar o reconhecimento com Imagem (uso para testes/demonstração)
nivel1_btn_foto = tk.Button(root, text="Nível de Segurança 1 (Imagem)", command=lambda: iniciar_reconhecimento(1, usar_camera=False), bg="gray", fg="white", font=("Courier", 12))
nivel1_btn_foto.pack(pady=5)

nivel2_btn_foto = tk.Button(root, text="Nível de Segurança 2 (Imagem)", command=lambda: iniciar_reconhecimento(2, usar_camera=False), bg="gray", fg="white", font=("Courier", 12))
nivel2_btn_foto.pack(pady=5)

nivel3_btn_foto = tk.Button(root, text="Nível de Segurança 3 (Imagem)", command=lambda: iniciar_reconhecimento(3, usar_camera=False), bg="gray", fg="white", font=("Courier", 12))
nivel3_btn_foto.pack(pady=5)

# Label para exibir mensagens de status e contagem regressiva
label_timer = tk.Label(root, text="", **style_terminal)
label_timer.pack(pady=10)

# Rodapé com menção à conformidade legal (LGPD)
rodape = tk.Label(root, text="Sistema em conformidade com a LGPD (Lei 13.709/2018) e Política de Segurança da Informação do MMA", **style_terminal)
rodape.pack(side=tk.BOTTOM, pady=20)

# Inicia o loop principal da interface gráfica
root.mainloop()
