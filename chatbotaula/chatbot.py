class Chatbot:
   def __init__(self):
      self.response = {
         "olá": "olá! Como posso ajudar você hoje?",
         "tchau": "Tchau! Tenha um otimo dia", 
         "oque é uma camera?": "dispositivo que captura luz e a converte em imagens, funcionando como um olho eletrônico ou mecânico",
         "oque é regras?": "generalizações que regulam ou regem certos fatos ou situações",
         "oque é um programador?": "é um profissional que escreve códigos usando linguagens de programação para criar, desenvolver, testar e manter softwares, sistemas e aplicativos, resolvendo problemas e automatizando tarefas, desde páginas web até sistemas complexos",
         "a musica era uma casa muita engraçada, existe a casa?": " sim, e o nome dela é Casapueblo",
         "qual o valor do salario minímo de 2026?": "R$ 1.621,00",
         "que dia é a proxima black friday?": "sexta-feira, 27 de novembro de 2026",
         "qual o melhor time do brasil?": "Palmeiras com certeza",
         "qual são os produtos mais vendidos da shoppe": "eletrônicos de baixo custo (fones Bluetooth, carregadores), moda básica (feminina/masculina), itens de casa/decoração (adesivos, organizadores), beleza (skincare, maquiagem) e acessórios pet"
     }

   def get_response(self, user_input):
      user_input = user_input.lower()
      return self.response.get(user_input, "desculpe, não entendi. Pode repetir?")