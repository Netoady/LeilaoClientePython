import threading

class Menu_cliente:

    def __init__(self, socket_cliente, ativo: threading.Event):
        self.socket_cliente = socket_cliente
        self.ativo = ativo

    def iniciar(self):
        while self.ativo.is_set():
            try:
                entrada = input(). strip()
            except (EOFError, KeyboardInterrupt):
                self.ativo.clear()
                break

            if not entrada:
                continue

            mensagem = f"{entrada}\n".encode("utf-8")
            self.socket_cliente.sendall(mensagem)

            if entrada.upper() == "Sair" or entrada == "0":
                self.ativo.clear()
                print("Saindo do Programa...")
                break

