 # #Características do Controle
    #     - Cor
    #     - Altura
    #     - Profundidade
    #     - Largura
                
    # #Métodos do controle remoto
    #     - Power (liga/desliga)
    #     - Mexer no volume
    #     - Mute
    #     - Menu

class ControleRemoto:
    def __init__(self, cor, altura, profundidade, largura):
        self.cor = cor
        self.altura = altura
        self.profundidade = profundidade
        self.largura = largura

    def mudar_volume(self, botao):
        if botao == "+":
            print("Aumentar o volume")
        elif botao == "-":
            print("Diminuir o volume")
   
controle1 = ControleRemoto("branco", "10cm", "2cm", "3cm")
controle1.mudar_volume("+")

controle2 = ControleRemoto("preto", "15cm", "5cm", "5cm")
print(controle2.cor)
controle2.mudar_volume("-") 

   