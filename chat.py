import os
import tkinter as tk
from tkinter import scrolledtext

# Diretório base e arquivo de banco de dados
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, 'banco_de_dados.txt')

def get_chatbot_response(user_input):
    """
    Procura no arquivo de banco de dados por uma linha 'cliente: texto'.
    Verifica a linha seguinte se for 'chatbot: resposta' e a retorna.
    Caso não ache o texto exato, retorna mensagem padrão e False para ativar a aprendizagem.
    """
    user_input_lower = user_input.lower().strip()
    
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        for i in range(len(lines)):
            line = lines[i].strip()
            if line.lower().startswith("cliente:"):
                # Extrai a fala do cliente desconsiderando a tag
                client_text = line.split(":", 1)[1].strip().lower()
                
                # Se encontrou a pergunta exata (ignorando case)
                if client_text == user_input_lower:
                    # Verifica se existe a próxima linha com a resposta
                    if i + 1 < len(lines):
                        next_line = lines[i+1].strip()
                        if next_line.lower().startswith("chatbot:"):
                            return next_line.split(":", 1)[1].strip(), True
                            
    except FileNotFoundError:
        # Se o arquivo não existir, tratado igual não encontrado
        pass
    except Exception as e:
        return f"Erro ao ler banco de dados: {e}", True
        
    return "Desculpe, não entendi. Oque esperava de resposta?", False


class ChatBot:
    def __init__(self, root):
        self.root = root
        self.root.title("Seu Zé Chat")
        self.root.geometry("450x650")
        self.root.configure(bg="#ece5dd")
        
        # Variáveis de estado
        self.learning_mode = False
        self.last_user_input = ""
        
        # Área de histórico de chat principal
        self.chat_area = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, state=tk.DISABLED, 
            bg="#ece5dd", font=("Helvetica", 12), bd=0, padx=10, pady=10
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True)
        
        # Tags para alinhamento e cores
        self.chat_area.tag_configure("right", justify='right', foreground="#075e54", font=("Helvetica", 12, "bold"))
        self.chat_area.tag_configure("left", justify='left', foreground="black")
        
        # Frame inferior
        bottom_frame = tk.Frame(self.root, bg="#f0f0f0", bd=1, relief=tk.FLAT)
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=5, pady=5)
        
        # Campo de entrada
        self.entry_var = tk.StringVar()
        self.entry = tk.Entry(
            bottom_frame, textvariable=self.entry_var, font=("Helvetica", 14), 
            bd=1, relief=tk.RIDGE
        )
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=8, ipady=5)
        self.entry.bind("<Return>", self.send_message)
        
        # Botão Enviar
        self.send_button = tk.Button(
            bottom_frame, text="Enviar", font=("Helvetica", 12, "bold"), 
            bg="#128c7e", fg="white", bd=0, activebackground="#075e54", 
            activeforeground="white", command=self.send_message
        )
        self.send_button.pack(side=tk.RIGHT, padx=5, pady=8, ipadx=10, ipady=2)
        
        # Saudação inicial
        self.display_message("Seu Zé: Olá! Mande uma mensagem para começar.", align="left")
        
    def send_message(self, event=None):
        user_text = self.entry_var.get().strip()
        if not user_text:
            return
            
        # Adicionar mensagem do usuário
        self.display_message("Você: " + user_text, align="right")
        self.entry_var.set("")
        
        # Se estava em modo de aprendizado, salva a nova resposta do usuário
        if self.learning_mode:
            try:
                with open(DB_FILE, "a", encoding="utf-8") as f:
                    f.write(f"cliente: {self.last_user_input}\n")
                    f.write(f"chatbot: {user_text}\n")
                self.display_message("Seu Zé: Entendido! Aprendi essa resposta! Vou memorizar.", align="left")
            except Exception as e:
                self.display_message(f"Seu Zé: Erro ao tentar salvar no banco: {e}", align="left")
            
            # Reseta estado
            self.learning_mode = False
            self.last_user_input = ""
            return
            
        # Buscar resposta
        response, found = get_chatbot_response(user_text)
        
        # Mostra resposta na tela
        self.display_message("Seu Zé: " + response, align="left")
        
        # Ativa aprendizagem caso a palavra-chave não tenha sido achada no banco
        if not found:
            self.learning_mode = True
            self.last_user_input = user_text

    def display_message(self, message, align):
        self.chat_area.config(state=tk.NORMAL)
        # Inserimos a mensagem e garantimos a formatação
        self.chat_area.insert(tk.END, message + "\n\n", align)
        self.chat_area.config(state=tk.DISABLED)
        # Rola o scroll pro final
        self.chat_area.yview(tk.END)


if __name__ == "__main__":
    # Inicia a interface gráfica
    root = tk.Tk()
    app = ChatBot(root)
    root.mainloop()
