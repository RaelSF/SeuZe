# Seu Zé Chat 🤖💬

O **Seu Zé Chat** é um companheiro de estudos interativo feito em Python. Ele foi criado para ser um assistente de bolso para programadores iniciantes, com uma interface visual (GUI) limpa e amigável feita em tkinter. O foco aqui é simplicidade: uma conversa fluida para tirar dúvidas rápidas sem complicação.

## 🌟 Funcionalidades Principais

- **Interface Intuitiva e Acolhedora:** O visual foi pensado para ser relaxante e organizado. As mensagens são separadas por cores e alinhamentos para que você saiba exatamente quem está falando, em um ambiente que prioriza a leitura.
- **Memória em Texto:** Nada de bancos de dados complexos ou pesados. O Seu Zé guarda todo o seu conhecimento em um arquivo simples chamado `banco_de_dados.txt`. É leve, transparente e fácil de editar manualmente se você quiser.
- **O Toque de Mestre (Modo Aprendiz):** O Seu Zé é humilde! Se você fizer uma pergunta que ele ainda não conhece:
  1. O Seu Zé avisa que não entende a pergunta.
  2. Ele entra no Modo de Aprendizagem e pede a sua ajuda.
  3. A próxima mensagem digitada pelo usuário será gravada automaticamente no arquivo `banco_de_dados.txt` como a resposta oficial para a respectiva pergunta feita anteriormente. 
- **Persistência das Novas Respostas:** A partir daí, se a mesma pergunta for feita no futuro, o Seu Zé Chat saberá o que responder.
- **Sempre Atento:** Ele não se importa com letras maiúsculas ou minúsculas. Pode digitar "Oi", "oi" ou "OI" que o Seu Zé vai te entender do mesmo jeito.

## 🚀 Como Executar o Projeto

Como o Seu Zé Chat não utiliza dependências externas complexas para rodar (nenhuma necessidade de downloads pesados via `pip install`), a execução requer apenas o `Python` devidamente instalado na sua máquina!

### Passo a passo:

1. Baixe os arquivos do projeto para o seu computador.
2. CCertifique-se de ter o Python instalado (qualquer versão 3.x funciona bem). O `tkinter` costuma vir atrelado por padrão no interpretador Python do Windows.
3. Abra o terminal ou o prompt de comando na pasta do projeto.
4. Execute o arquivo principal:
  python chat.py
5. Pronto! A janelinha do Seu Zé vai aparecer na sua tela.

## 📁 Estrutura de Arquivos

```
SeuZe/
├── chat.py                # Código fonte primário (janela tkinter, interface e lógica Python).
├── banco_de_dados.txt     # A base de conhecimento (Perguntas e respostas em formato textual).
├── requirements.txt       # Aviso contendo informações de dependências zero do projeto.
└── README.md              # Documentação explicativa (este arquivo!).
```

## 🧠 Exemplo de Regra do `banco_de_dados.txt`

A estrura formatada no banco de dados deve seguir o modelo simples de chave/valor baseada nas tags do *cliente* e *chatbot*.

```text
cliente: oi
chatbot: Olá! Como posso ajudar você hoje?
cliente: qual seu filme favorito
chatbot: Interstellar
```

*Divirta-se conversando com o Seu Zé!*