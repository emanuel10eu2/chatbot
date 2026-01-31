import tkinter as tk
from chatbot import Chatbot

class ChatBotGUI:
    def __init__(self):
        self.chatbot = Chatbot()
        self.windon =  tk.Tk()
        self.windon.title("chatbot123")

        self.user_name = None

        self.banned_words = ["Besta", "burro", "asno", "otário", "sujo", "viciado", "vagabundo", "ranzinza", "merda"]

        self.chat_area = tk.Text(self.windon, height=20, width=50, state='disabled')
        self.chat_area.pack()
        self.chat_area.tag_config("user", foreground="gray")
        self.chat_area.tag_config("bot", foreground="blue")
        self.chat_area.tag_config("system", foreground="red")

        self.entry = tk.Entry(self.windon, width=50)
        self.entry.pack()
        self.entry.bind("<Return>", self.send_menssage)

        self.send_button = tk.Button(self.windon, text="Enviar", command=self.send_menssage)
        self.send_button.pack()

        self.display_menssage("Sistema: Olá! Qual é seu nome?\n", "system" )
        
    def has_banned_word(self, text):
        text = text.lower()
        for word in self.banned_words:
            if word in text:
                return True
        return False


    def send_menssage(self, event =None):
        user_input = self.entry.get()

        if user_input:
            
            if self.has_banned_word(user_input):
                self.display_menssage("Bot: Por favor, evite usar palavras ofensivas. \n", "bot")
                self.entry.delete(0, tk.END)
                return
            

        if self.user_name is None:
            self.user_name = user_input
            self.display_menssage(f"{self.user_name}: {user_input}\n", "user")
            self.display_menssage(f"Bot: Prazer em te conhecer, {self.user_name}!\n", "bot")
            self.display_menssage(f"Bot: Qual pergunta deseja fazer?\n", "bot")
        else:
            self.display_menssage(f"{self.user_name}: {user_input}\n", "user")
            response = self.chatbot.get_response(user_input)
            self.display_menssage(f"Bot: {response}\n", "bot")

        self.entry.delete(0, tk.END)

    def display_menssage(self, menssage, tag):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, menssage, tag)
        self.chat_area.config(state='disabled')
        self.chat_area.see(tk.END)
    def run(self):
        self.windon.mainloop()