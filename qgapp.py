'''Gerador de frases com base em categorias
-Projeto de portifólio:
    -tratamento de json.
    -manipulação de dict.
    -uso de multiplas funções.
    -interface intuitiva.
'''
import customtkinter as ctk
import json, random

root = ctk.CTk() # Criação da raiz - janela principal

class application(): # classe da aplicação principal
#Funções   
    def jsonGet(self):#abre o json com as frases
        try:
            with open('quotes.json', 'r', encoding="utf-8") as f:
                dados = json.load(f)["quotes"]
        except:
            dados = 'Houve um erro ao consultar o Json'
        #print(dados) # verificador de carregamento dos dados
        return dados
        
            
    def fraseAleatoria(self):#roda a dict e retorna a frase aleatoria
            dados = self.jsonGet()
            categoria = self.categoria.get()
            frases = []
            for anime in dados:
                for frase in anime["frases"]:
                    if categoria:
                        if frase["categoria"].lower() == categoria.lower():
                            frases.append(frase)
                    else:
                        frases.append(frase)
            resposta = random.choice(frases)
            return resposta

    def rodar(self): #chama a frase aleatoria e atualiza o texto da label exibindo pro usuario
            
            self.textF = self.fraseAleatoria() # chama a função que aleatoariza e retorna a frase
            print(self.textF)
            self.lab1.configure(text=str(self.textF["texto"]))
            self.lab2.configure(text=str(self.textF["autor"]))
            pass
  
#carregamento da interface    
    def __init__(self): # Função de inicialização
        self.root = root # atribuição da variavel raiz para self.root, para utilização dentro de toda a classe de aplicação
        self.tela() # chama a a tela inicial
        self.widgetsTela() # chama os widgets que iram aparecer na tela

        root.mainloop() # inicia o programa


#interface
    def tela(self): #configuração da tela principal
        self.root.title("Gerador de frases") # Nome da root 
        self.root.geometry("700x400") # Tamanho da root inicial
        self.root._set_appearance_mode("dark") # definie o tema da janela

    
    def widgetsTela(self): #configura as labels/buttons/frames e afins da tela principal
        self.labelTitulo = ctk.CTkLabel(self.root, text="Gerador de Frases", font=("arial", 20, "bold")).pack(pady=20,padx=5)
        self.labelMenuOpções =  ctk.CTkLabel(self.root, text="Escolha a Categoria: ", font=("arial", 14, "bold")).pack()
        self.catVar = ctk.StringVar(value="Categorias")
        
        def getVerificador(escolha):
            print(escolha) # veriticador de escolha

        self.categoria = ctk.CTkOptionMenu(self.root,  # Menu de opções das categorias
                            values=["Amor", "Engraçada", "Motivacional"], command=getVerificador, variable=self.catVar,
                            )
        self.categoria.pack(pady=10)
        

        self.lab1 = ctk.CTkLabel(self.root, text="Digite a categoria que deseja", # Texto de apresentação que carregara a frase gerada posteriormente
                        width=200, height=25, text_color="#a6bac4", font=("arial", 16, "bold"))
        self.lab1.pack(pady=10)

        self.lab2 = ctk.CTkLabel(self.root, text="",   # Texto oculto, que carregara o autor da frase gerada posteriormente
                        width=200, height=25, text_color="#a6bac4", font=("arial", 16, "bold"))
        self.lab2.pack(pady=1)


        self.btn = ctk.CTkButton(self.root,text="Gerar", width=200, command=self.rodar).pack(pady=10) # botão para gerar a frase




application() # chama a classe application