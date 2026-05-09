import socket
import threading
from datetime import datetime

clientes = {}
lock = threading.Lock()

def atender_cliente(conn, addr):
    try:
        nome = conn.recv(1024).decode()
        with lock:
            clientes[conn] = nome
        print(f"{nome} ({addr}) entrou no chat.")
        broadcast(f"{nome} entrou no chat.", conn)
        salvar_log(f"{nome} entrou no chat.")

        while True:
            msg = conn.recv(1024).decode()
            if not msg:
                break
            mensagem_formatada = f"[{nome}]: {msg}"
            broadcast(mensagem_formatada, conn)
            salvar_log(mensagem_formatada)
    except:
        pass
    finally:
        with lock:
            nome = clientes.pop(conn, "Um usuário")
        conn.close()
        broadcast(f"{nome} saiu do chat.", None)
        salvar_log(f"{nome} saiu do chat.")

# 🔹 Função de broadcast — envia para todos os clientes conectados
def broadcast(msg, remetente):
    with lock:
        for c in list(clientes.keys()):
            if c != remetente:
                try:
                    c.sendall(msg.encode())
                except Exception as e:
                    print("Erro ao enviar:", e)

# 🔹 Função para salvar log com timestamp
def salvar_log(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("chat_log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {msg}\n")

def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind(("0.0.0.0", 12345))
    servidor.listen()
    print("Servidor rodando na porta 12345...")

    while True:
        conn, addr = servidor.accept()
        thread = threading.Thread(target=atender_cliente, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    main()
