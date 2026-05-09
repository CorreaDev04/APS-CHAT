import socket
import threading
import tkinter as tk
from tkinter import font as tkfont
from datetime import datetime
import random

# Paleta de cores MSN
MSN_BLUE = "#0078D4"
MSN_BLUE_DARK = "#005A9E"
MSN_BLUE_LIGHT = "#E6F2FB"
MSN_GREEN = "#00B050"
MSN_GRAY_BG = "#F0F0F0"
MSN_WHITE = "#FFFFFF"
MSN_BORDER = "#CCCCCC"
MSN_TEXT_DARK = "#1A1A1A"
MSN_TEXT_GRAY = "#666666"
MSN_HEADER_BG = "#0050A0"
MSN_BUBBLE_ME = "#DCF8C6"
MSN_BUBBLE_OTHER = "#FFFFFF"
MSN_TITLE_BAR = "#003C82"

# Cores dos avatares (estilo MSN)
AVATAR_COLORS = [
    "#E74C3C", "#3498DB", "#2ECC71", "#9B59B6",
    "#F39C12", "#1ABC9C", "#E67E22", "#34495E"
]

class MSNLoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MSN Messenger")
        self.root.resizable(False, False)
        self.root.configure(bg=MSN_WHITE)
        self.root.geometry("380x460")

        self.nome = None
        self.server_ip = None
        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.root.destroy)

    def _build_ui(self):
        # Topo azul com logo
        top = tk.Frame(self.root, bg=MSN_HEADER_BG, height=130)
        top.pack(fill=tk.X)
        top.pack_propagate(False)

        # Logo MSN simulado
        logo_frame = tk.Frame(top, bg=MSN_HEADER_BG)
        logo_frame.pack(expand=True)

        logo_canvas = tk.Canvas(logo_frame, width=60, height=60, bg=MSN_HEADER_BG, highlightthickness=0)
        logo_canvas.pack(pady=(25, 5))
        # Desenhar borboleta/logo MSN simplificado
        logo_canvas.create_oval(5, 5, 30, 30, fill="#FF6B35", outline="")
        logo_canvas.create_oval(30, 5, 55, 30, fill="#FFD700", outline="")
        logo_canvas.create_oval(5, 30, 30, 55, fill="#00B4D8", outline="")
        logo_canvas.create_oval(30, 30, 55, 55, fill="#4CAF50", outline="")

        tk.Label(logo_frame, text="MSN Messenger", font=("Tahoma", 13, "bold"),
                 bg=MSN_HEADER_BG, fg=MSN_WHITE).pack(pady=(0, 20))

        # Corpo branco
        body = tk.Frame(self.root, bg=MSN_WHITE, padx=30)
        body.pack(fill=tk.BOTH, expand=True)

        tk.Label(body, text="Entrar no Messenger", font=("Tahoma", 11, "bold"),
                 bg=MSN_WHITE, fg=MSN_TEXT_DARK).pack(anchor=tk.W, pady=(20, 4))

        tk.Label(body, text="Nome de exibição:", font=("Tahoma", 9),
                 bg=MSN_WHITE, fg=MSN_TEXT_GRAY).pack(anchor=tk.W, pady=(8, 2))

        self.nome_entry = tk.Entry(body, font=("Tahoma", 10), relief=tk.SOLID,
                                   bd=1, width=28)
        self.nome_entry.pack(fill=tk.X, pady=(0, 10), ipady=4)
        self.nome_entry.insert(0, "Seu nome aqui")
        self.nome_entry.bind("<FocusIn>", lambda e: self._clear_placeholder(self.nome_entry, "Seu nome aqui"))

        tk.Label(body, text="Endereço do servidor:", font=("Tahoma", 9),
                 bg=MSN_WHITE, fg=MSN_TEXT_GRAY).pack(anchor=tk.W, pady=(4, 2))

        self.ip_entry = tk.Entry(body, font=("Tahoma", 10), relief=tk.SOLID,
                                 bd=1, width=28)
        self.ip_entry.pack(fill=tk.X, pady=(0, 20), ipady=4)
        self.ip_entry.insert(0, "localhost")

        # Botão de login
        btn = tk.Button(body, text="Entrar", font=("Tahoma", 10, "bold"),
                        bg=MSN_BLUE, fg=MSN_WHITE, relief=tk.FLAT,
                        cursor="hand2", command=self._login,
                        activebackground=MSN_BLUE_DARK, activeforeground=MSN_WHITE)
        btn.pack(fill=tk.X, ipady=6)
        btn.bind("<Enter>", lambda e: btn.config(bg=MSN_BLUE_DARK))
        btn.bind("<Leave>", lambda e: btn.config(bg=MSN_BLUE))

        self.nome_entry.bind("<Return>", lambda e: self._login())
        self.ip_entry.bind("<Return>", lambda e: self._login())

        # Rodapé
        footer = tk.Frame(self.root, bg=MSN_GRAY_BG, height=40)
        footer.pack(fill=tk.X, side=tk.BOTTOM)
        tk.Label(footer, text="© Microsoft Corporation — Versão 7.0",
                 font=("Tahoma", 8), bg=MSN_GRAY_BG, fg=MSN_TEXT_GRAY).pack(pady=12)

    def _clear_placeholder(self, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)

    def _login(self):
        nome = self.nome_entry.get().strip()
        ip = self.ip_entry.get().strip()
        if nome and nome != "Seu nome aqui" and ip:
            self.nome = nome
            self.server_ip = ip
            self.root.destroy()

    def show(self):
        self.root.mainloop()
        return self.nome, self.server_ip


class MSNChatWindow:
    def __init__(self, nome, server_ip):
        self.nome = nome
        self.server_ip = server_ip
        self.avatar_colors = {}
        self.my_color = random.choice(AVATAR_COLORS)

        self.root = tk.Tk()
        self.root.title(f"MSN Messenger — {nome}")
        self.root.geometry("520x600")
        self.root.minsize(420, 500)
        self.root.configure(bg=MSN_GRAY_BG)

        self._build_ui()
        self._connect()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        # Barra de título MSN
        title_bar = tk.Frame(self.root, bg=MSN_TITLE_BAR, height=50)
        title_bar.pack(fill=tk.X)
        title_bar.pack_propagate(False)

        title_inner = tk.Frame(title_bar, bg=MSN_TITLE_BAR)
        title_inner.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)

        # Avatar do usuário
        self.my_avatar = tk.Canvas(title_inner, width=34, height=34,
                                   bg=self.my_color, highlightthickness=0)
        self.my_avatar.pack(side=tk.LEFT)
        self.my_avatar.create_text(17, 17, text=self.nome[0].upper(),
                                   font=("Tahoma", 14, "bold"), fill=MSN_WHITE)

        name_frame = tk.Frame(title_inner, bg=MSN_TITLE_BAR)
        name_frame.pack(side=tk.LEFT, padx=10)
        tk.Label(name_frame, text=self.nome, font=("Tahoma", 11, "bold"),
                 bg=MSN_TITLE_BAR, fg=MSN_WHITE).pack(anchor=tk.W)
        self.status_label = tk.Label(name_frame, text="● Online",
                                     font=("Tahoma", 8), bg=MSN_TITLE_BAR,
                                     fg="#90EE90")
        self.status_label.pack(anchor=tk.W)

        # Barra de participantes (online)
        self.contacts_bar = tk.Frame(self.root, bg=MSN_BLUE_LIGHT,
                                     relief=tk.FLAT, bd=0)
        self.contacts_bar.pack(fill=tk.X)
        self.contacts_label = tk.Label(self.contacts_bar,
                                       text="Sala: Inspetores Rio Tietê  |  Conectando...",
                                       font=("Tahoma", 8), bg=MSN_BLUE_LIGHT,
                                       fg=MSN_BLUE_DARK, padx=10, pady=4)
        self.contacts_label.pack(side=tk.LEFT)

        # Área principal de chat
        chat_frame = tk.Frame(self.root, bg=MSN_WHITE, bd=1, relief=tk.SOLID)
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=(6, 0))

        self.chat_canvas = tk.Canvas(chat_frame, bg=MSN_WHITE,
                                     highlightthickness=0)
        scrollbar = tk.Scrollbar(chat_frame, orient=tk.VERTICAL,
                                 command=self.chat_canvas.yview)
        self.chat_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.chat_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.messages_frame = tk.Frame(self.chat_canvas, bg=MSN_WHITE)
        self.canvas_window = self.chat_canvas.create_window(
            (0, 0), window=self.messages_frame, anchor=tk.NW
        )

        self.messages_frame.bind("<Configure>", self._on_frame_configure)
        self.chat_canvas.bind("<Configure>", self._on_canvas_configure)
        self.chat_canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Barra de ferramentas de formatação (estilo MSN)
        toolbar = tk.Frame(self.root, bg=MSN_GRAY_BG, height=32, bd=1,
                           relief=tk.FLAT)
        toolbar.pack(fill=tk.X, padx=8)
        toolbar.pack_propagate(False)

        for label, tip in [("N", "Negrito"), ("I", "Itálico"), (":)", "Emoticons"), ("🔗", "Link")]:
            b = tk.Button(toolbar, text=label, font=("Tahoma", 9, "bold"),
                          bg=MSN_GRAY_BG, relief=tk.FLAT, width=3,
                          cursor="hand2", fg=MSN_TEXT_GRAY)
            b.pack(side=tk.LEFT, padx=1, pady=3)

        # Separador
        tk.Frame(self.root, bg=MSN_BORDER, height=1).pack(fill=tk.X, padx=8)

        # Área de entrada de texto
        input_frame = tk.Frame(self.root, bg=MSN_WHITE, height=90,
                               bd=1, relief=tk.SOLID)
        input_frame.pack(fill=tk.X, padx=8, pady=(0, 4))
        input_frame.pack_propagate(False)

        self.text_input = tk.Text(input_frame, font=("Tahoma", 10),
                                  bg=MSN_WHITE, relief=tk.FLAT, wrap=tk.WORD,
                                  fg=MSN_TEXT_DARK, height=3, bd=0, padx=6, pady=6)
        self.text_input.pack(fill=tk.BOTH, expand=True)
        self.text_input.bind("<Return>", self._on_enter)
        self.text_input.bind("<Shift-Return>", lambda e: None)

        # Rodapé com botão enviar
        footer = tk.Frame(self.root, bg=MSN_GRAY_BG, height=38)
        footer.pack(fill=tk.X, padx=8, pady=(0, 8))
        footer.pack_propagate(False)

        self.send_btn = tk.Button(
            footer, text="Enviar  ➤", font=("Tahoma", 9, "bold"),
            bg=MSN_BLUE, fg=MSN_WHITE, relief=tk.FLAT,
            cursor="hand2", command=self._send_msg,
            activebackground=MSN_BLUE_DARK, activeforeground=MSN_WHITE,
            padx=14, pady=4
        )
        self.send_btn.pack(side=tk.RIGHT)
        self.send_btn.bind("<Enter>", lambda e: self.send_btn.config(bg=MSN_BLUE_DARK))
        self.send_btn.bind("<Leave>", lambda e: self.send_btn.config(bg=MSN_BLUE))

        self.char_hint = tk.Label(footer, text="Pressione Enter para enviar",
                                  font=("Tahoma", 8), bg=MSN_GRAY_BG,
                                  fg=MSN_TEXT_GRAY)
        self.char_hint.pack(side=tk.LEFT, padx=4, pady=8)

    def _on_frame_configure(self, event=None):
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.chat_canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        self.chat_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _get_avatar_color(self, nome):
        if nome not in self.avatar_colors:
            idx = len(self.avatar_colors) % len(AVATAR_COLORS)
            self.avatar_colors[nome] = AVATAR_COLORS[idx]
        return self.avatar_colors[nome]

    def _add_system_message(self, text):
        frame = tk.Frame(self.messages_frame, bg=MSN_WHITE, pady=4)
        frame.pack(fill=tk.X, padx=10)

        tk.Label(frame, text=text, font=("Tahoma", 8, "italic"),
                 bg=MSN_BLUE_LIGHT, fg=MSN_BLUE_DARK, padx=8, pady=3,
                 relief=tk.FLAT).pack()

        self._scroll_bottom()

    def _add_message_bubble(self, nome, text, is_me=False):
        timestamp = datetime.now().strftime("%H:%M")
        frame = tk.Frame(self.messages_frame, bg=MSN_WHITE, pady=3)
        frame.pack(fill=tk.X, padx=10)

        if is_me:
            # Mensagem própria (direita)
            outer = tk.Frame(frame, bg=MSN_WHITE)
            outer.pack(side=tk.RIGHT)

            time_lbl = tk.Label(outer, text=timestamp, font=("Tahoma", 7),
                                bg=MSN_WHITE, fg=MSN_TEXT_GRAY)
            time_lbl.pack(anchor=tk.E, padx=4)

            bubble_frame = tk.Frame(outer, bg=MSN_BUBBLE_ME,
                                    bd=1, relief=tk.SOLID)
            bubble_frame.pack(anchor=tk.E)

            tk.Label(bubble_frame, text=text, font=("Tahoma", 10),
                     bg=MSN_BUBBLE_ME, fg=MSN_TEXT_DARK,
                     wraplength=280, justify=tk.LEFT, padx=10, pady=6).pack()
        else:
            # Mensagem recebida (esquerda)
            color = self._get_avatar_color(nome)
            outer = tk.Frame(frame, bg=MSN_WHITE)
            outer.pack(side=tk.LEFT)

            header = tk.Frame(outer, bg=MSN_WHITE)
            header.pack(anchor=tk.W)

            # Mini avatar
            av = tk.Canvas(header, width=20, height=20, bg=color,
                           highlightthickness=0)
            av.pack(side=tk.LEFT)
            av.create_text(10, 10, text=nome[0].upper(),
                           font=("Tahoma", 8, "bold"), fill=MSN_WHITE)

            tk.Label(header, text=f" {nome}", font=("Tahoma", 8, "bold"),
                     bg=MSN_WHITE, fg=color).pack(side=tk.LEFT)

            tk.Label(header, text=f"  {timestamp}", font=("Tahoma", 7),
                     bg=MSN_WHITE, fg=MSN_TEXT_GRAY).pack(side=tk.LEFT)

            bubble_frame = tk.Frame(outer, bg=MSN_BUBBLE_OTHER,
                                    bd=1, relief=tk.SOLID)
            bubble_frame.pack(anchor=tk.W, padx=(24, 0))

            tk.Label(bubble_frame, text=text, font=("Tahoma", 10),
                     bg=MSN_BUBBLE_OTHER, fg=MSN_TEXT_DARK,
                     wraplength=280, justify=tk.LEFT, padx=10, pady=6).pack()

        self._scroll_bottom()

    def _scroll_bottom(self):
        self.root.after(50, lambda: self.chat_canvas.yview_moveto(1.0))

    def _connect(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.server_ip, 12345))
            self.sock.sendall(self.nome.encode())
            self.contacts_label.config(
                text=f"Sala: Inspetores Rio Tietê  |  Conectado como {self.nome}"
            )
            self._add_system_message(f"Você entrou na sala como {self.nome}")
            thread = threading.Thread(target=self._receive_msgs, daemon=True)
            thread.start()
        except Exception as e:
            self._add_system_message(f"Erro ao conectar: {e}")
            self.status_label.config(text="● Offline", fg="#FF6B6B")

    def _receive_msgs(self):
        while True:
            try:
                msg = self.sock.recv(1024).decode()
                if msg:
                    self.root.after(0, self._process_incoming, msg)
            except Exception as e:
                self.root.after(0, self._add_system_message,
                                "Conexão encerrada com o servidor.")
                break

    def _process_incoming(self, msg):
        if " entrou no chat." in msg or " saiu do chat." in msg:
            self._add_system_message(msg)
        elif msg.startswith("[") and "]: " in msg:
            # Formato [Nome]: mensagem
            bracket_end = msg.index("]")
            nome = msg[1:bracket_end]
            text = msg[bracket_end + 3:]
            self._add_message_bubble(nome, text, is_me=False)
        else:
            self._add_system_message(msg)

    def _on_enter(self, event):
        if not event.state & 0x1:  # Shift não pressionado
            self._send_msg()
            return "break"

    def _send_msg(self):
        msg = self.text_input.get("1.0", tk.END).strip()
        if msg:
            try:
                self.sock.sendall(msg.encode())
                self._add_message_bubble(self.nome, msg, is_me=True)
                self.text_input.delete("1.0", tk.END)
            except Exception as e:
                self._add_system_message(f"Erro ao enviar: {e}")

    def _on_close(self):
        try:
            self.sock.close()
        except:
            pass
        self.root.destroy()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    # Tela de login
    login = MSNLoginWindow()
    nome, server_ip = login.show()

    if nome and server_ip:
        # Janela de chat
        chat = MSNChatWindow(nome, server_ip)
        chat.run()
