import socket
import threading

from Ouvir_Serve import Ouvir_Serve
from Menu_cliente import Menu_cliente

def main():
    HOST = "127.0.0.1"
    PORT = 12345
    ativo = threading.Event()
    ativo.set()

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente_socket:
            cliente_socket.connect((HOST, PORT))
            print("CLIENTE CONECTADO!!!!!")

            with cliente_socket.makefile("r", encoding= "utf-8", newline="\n") as arquivo_socket:

                thread_ouvir = Ouvir_Serve(arquivo_socket, ativo)
                thread_ouvir.start()

                thread_menu = Menu_cliente(cliente_socket, ativo)
                thread_menu.Iniciar()

                ativo.clear()
    except OSError as e:
        print(f"Erro de Conexão: {e}")

if __name__ == "__main__":
    main()